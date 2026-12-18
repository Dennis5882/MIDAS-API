# 505. Design Code – PSC AASHTO-LRFD24（橋梁預力混凝土設計）

> **非官方參考譯文**，原文為 [505_Design_PSC_AASHTO_LRFD24.md](../505_Design_PSC_AASHTO_LRFD24.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **範例 Base URL (MIDAS Civil NX)** `https://moa-engineers.midasit.com:443/civil`  
> **認證請求頭** `MAPI-Key: <발급된 키>`  
> **官方子目錄** [AASHTO-LRFD24 PSC](https://support.midasuser.com/hc/en-us/articles/64738410396953)

涵蓋橋梁預力混凝土（PSC）設計設置、設計執行、結果表及 Excel 報告。通用 URI 前綴為 `{base url}/DESIGN/PSC/AASHTO-LRFD24/<CODE>`。規範選擇使用 `{base url}/DESIGN/PSC/DSPSC`（與[第 508 章](.././508_Design_PSC_KDS241421.md)相同的 URI，通過 `DGNCODE` 值區分規範）。涵蓋唯一 URI **19 個**。結果表按 `TABLE_TYPE` 區分，完整列表共 **29 節**。按出處提供英文端點文章 30 篇和舊版韓文文章 10 篇的表和 Schema。另外兩篇材料附屬文章已包含在 `MATD` 節中。

---

## Endpoint 列表（29 節）<a id="endpoints"></a>

| No. | Endpoint | 功能 | Active Methods |
| --- | --- | --- | --- |
| 0 | [`DSPSC`](#dspsc) | 選擇項目使用的 PSC 設計規範。 | GET · PUT · DELETE |
| 1 | [`DPSC`](#dpsc) | 設置 PSC 設計規範及預力筋、裂縫檢核、受彎·受剪設計選項。 | GET · PUT · DELETE |
| 2 | [`MEMB`](#memb) | 將單元分配到 PSC 設計用構件。 | POST · GET · PUT · DELETE |
| 3 | [`SLCT`](#slct) | 設置 PSC 設計的正常使用載重組合類型。 | GET · PUT · DELETE |
| 4 | [`INFS`](#infs) | 輸入結合面抗剪檢核使用的條件。 | POST · GET · PUT · DELETE |
| 5 | [`MATD`](#matd) | 修改 PSC 設計用主梁·板的混凝土及鋼筋材料。 | GET · PUT · DELETE |
| 6 | [`RPSC`](#rpsc) | 輸入縱向鋼筋加強資訊。 | POST · GET · PUT · DELETE |
| 7 | [`SECF`](#secf) | 輸入縱向鋼筋的勁度計算資訊。 | POST · GET · PUT · DELETE |
| 8 | [`STRPSSM`](#strpssm) | 輸入縱向鋼筋的應力計算位置。 | POST · GET · DELETE · PUT |
| 9 | [`DIDP`](#didp) | 指定執行 PSC 設計的位置。 | POST · GET · PUT · DELETE |
| 10 | [`DIOP`](#diop) | 指定 PSC 設計結果的輸出位置。 | POST · GET · PUT · DELETE |
| 11 | [`PSC-ANAL`](#psc-anal) | 執行 PSC 設計。 | POST |
| 12 | [`TABLE` · `PSC_DGN_FORCE`](#table-psc_dgn_force) | 查詢 PSC 設計使用的構件內力。 | POST |
| 13 | [`TABLE` · `PSC_STRESS_CS`, `PSC_STRESS_CS_VBEAM`](#table-psc_stress_cs) | 查詢各施工階段斷面的應力檢核結果。 | POST · GET · DELETE · PUT |
| 14 | [`TABLE` · `PSC_STRESS_TENDON`](#table-psc_stress_tendon) | 查詢預力鋼束的拉應力檢核結果。 | POST |
| 15 | [`TABLE` · `PSC_STRESS_SERVICE`, `PSC_STRESS_SERVICE_VBEAM`](#table-psc_stress_service) | 查詢使用載重作用下的斷面應力檢核結果。 | POST |
| 16 | [`TABLE` · `PSC_PRINCIPAL_CS`, `PSC_PRINCIPAL_CS_VBEAM`](#table-psc_principal_cs) | 查詢各施工階段斷面的主應力結果。 | POST |
| 17 | [`TABLE` · `PSC_PRINCIPAL_SVC_E`, `PSC_PRINCIPAL_SVC_E_VBEAM`](#table-psc_principal_svc_e) | 查詢不含扭轉剪應力的使用載重主應力結果。 | POST |
| 18 | [`TABLE` · `PSC_PRINCIPAL_SVC`, `PSC_PRINCIPAL_SVC_VBEAM`](#table-psc_principal_svc) | 查詢使用載重作用下的主應力結果。 | POST |
| 19 | [`TABLE` · `PSC_CRACK_WIDTH`, `PSC_CRACK_WIDTH_VBEAM`](#table-psc_crack_width) | 查詢使用載重作用下的裂縫寬度檢核結果。 | POST |
| 20 | [`TABLE` · `PSC_FLEXURE`, `PSC_FLEXURE_VBEAM`](#table-psc_flexure) | 查詢抗彎強度檢核結果。 | POST |
| 21 | [`TABLE` · `PSC_SHEAR`, `PSC_SHEAR_VBEAM`](#table-psc_shear) | 查詢抗剪強度檢核結果。 | POST |
| 22 | [`TABLE` · `PSC_SHEAR_TORSION`, `PSC_SHEAR_TORSION_VBEAM`](#table-psc_shear_torsion) | 查詢剪扭組合強度檢核結果。 | POST |
| 23 | [`REPORT`](#report) | 將 PSC 設計結果導出為 Excel 報告。 | POST |
| 24 | [`MEMB-VBEAM`](#memb-vbeam) | 將 PSC 設計用虛擬梁分配為構件。 | POST · GET · PUT · DELETE |
| 25 | [`INFS-VBEAM`](#infs-vbeam) | 輸入虛擬梁的結合面抗剪檢核條件。 | POST · GET · PUT · DELETE |
| 26 | [`RPSC-VBEAM`](#rpsc-vbeam) | 輸入虛擬梁的縱向鋼筋加強資訊。 | POST · GET · PUT · DELETE |
| 27 | [`DIDP-VBEAM`](#didp-vbeam) | 指定虛擬梁的 PSC 設計位置。 | POST · GET · PUT · DELETE |
| 28 | [`DIOP-VBEAM`](#diop-vbeam) | 指定虛擬梁的 PSC 設計結果輸出位置。 | POST · GET · PUT · DELETE |

---

## 0. `DSPSC` — Design Code（設計規範）<a id="dspsc"></a>

> **功能** 選擇項目使用的 PSC 設計規範。

### Input URI

```
{base url}/DESIGN/PSC/DSPSC
```

> ⚠️ 由于 2026-11-30 官方修訂，Input URI 和文章標題中去掉了 `AASHTO-LRFD24` 前綴，改為 `DESIGN/PSC/DSPSC`。官方子目錄的 Design Code 行也指向同一 URI。

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 57945465173145](https://support.midasuser.com/hc/en-us/articles/57945465173145)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] PSC 設計規範 · AASHTO-LRFD24: "AASHTO-LRFD24" | `"DGNCODE"` | string | - | **Required** |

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
        "^1$": {
          "type": "object",
          "required": [
            "DGNCODE"
          ],
          "additionalProperties": false,
          "properties": {
            "DGNCODE": {
              "type": "string",
              "description": "PSC Design Code",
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

- `DSPSC`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "AASHTO-LRFD24"
    }
  }
}
```

**回應**

```json
{
  "DSPSC": {
    "1": {
      "DGNCODE": "AASHTO-LRFD24"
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
URI = f"{BASE_URL}/DESIGN/PSC/DSPSC"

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

### 舊版韓文原文<a id="dspsc-previous-ko"></a>

**原文** [韓文 57945478412697](https://support.midasuser.com/hc/ko/articles/57945478412697)

**原文 Active Methods** `POST` · `GET` · `PUT` · `DELETE`

> ⚠️ 方法在英文文章中為 GET · PUT · DELETE，在本文中為 POST · GET · PUT · DELETE。英文 Schema 的 Assign 使用 ID "1"，本文給出允許數字 ID 的模式。
>
> ⚠️ 這篇舊版韓文文章在 2026-12-02 確認時，Input URI 仍寫為修訂前的路徑（帶 `AASHTO-LRFD24` 前綴的 DSPSC）。英文文章自 2026-11-30 起為 `DESIGN/PSC/DSPSC`。

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] PSC 設計規範 · AASHTO-LRFD24: "AASHTO-LRFD24" | `"DGNCODE"` | string | - | **Required** |

**JSON Schema**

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
              "description": "PSC Design Code",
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


---

## 1. `DPSC` — Design Code Option（設計規範選項）<a id="dpsc"></a>

> **功能** 設置 PSC 設計規範及預力筋、裂縫檢核、受彎·受剪設計選項。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/DPSC
```

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 57945497373465](https://support.midasuser.com/hc/en-us/articles/57945497373465)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] PSC 設計規範 · AASHTO-LRFD24 | `"DGNCODE"` | string | - | **Required** |
| 2 | [General] 預力筋類型 · 低鬆弛鋼束: 0 · 消除應力鋼束: 1 · 預力鋼筋: 2 | `"TENDON_TYPE"` | integer | 0 | Optional |
| 3 | [General] 裂縫寬度暴露係數 · 1 類 (1.0): 0 · 2 類 (2.0): 1 · USER: 2 | `"EXPOSURE_FACTOR"` | integer | 0 | Optional |
| 4 | [General] 使用者自訂暴露係數 · 最小值: 0 | `"USER_FACTOR"` | number | 1 | Optional |
| 5 | [General] 腐蝕條件 · 嚴重: 0 · 中等/輕微: 1 | `"CORROSIVE_CONDITION"` | integer | 0 | Optional |
| 6 | [General] 抗彎強度 · 規範: 0 · 應變協調: 1 | `"FLEXURAL_STRENGTH"` | integer | 0 | Optional |
| 7 | [General] 施工類型 · 節段施工: 0 · 非節段施工: 1 | `"CONSTRUCTION_TYPE"` | integer | 1 | Optional |
| 8 | [General] 施工階段應力 | `"STRESS_CS"` | boolean | false | Optional |
| 9 | [General] 使用載重組合應力 | `"STRESS_SLC"` | boolean | false | Optional |
| 10 | [General] 預力鋼束應力 | `"STRESS_PT"` | boolean | false | Optional |
| 11 | [General] 施工階段主應力 | `"PRINCIPAL_STRESS_CS"` | boolean | false | Optional |
| 12 | [General] 使用載重組合主應力（最大剪力） | `"PRINCIPAL_STRESS_SLC_MAX_SHEAR"` | boolean | false | Optional |
| 13 | [General] 使用載重組合主應力（最大扭矩） | `"PRINCIPAL_STRESS_SLC_MAX_TORSION"` | boolean | false | Optional |
| 14 | [General] 裂縫檢核選項（僅組合斷面模型） | `"CRACK_CHECK"` | boolean | false | Optional |
| 15 | [General] 抗彎強度檢核 | `"FLEXURAL_CHECK"` | boolean | false | Optional |
| 16 | [General] 抗剪強度檢核 | `"SHEAR_CHECK"` | boolean | false | Optional |
| 17 | [General] 剪扭組合檢核 | `"SHEAR_TORSION_COMBINED"` | boolean | false | Optional |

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
        "^1$": {
          "title": "PSC Design Code",
          "type": "object",
          "required": [
            "DGNCODE"
          ],
          "additionalProperties": false,
          "properties": {
            "DGNCODE": {
              "type": "string",
              "description": "PSC Design Code",
              "enum": [
                "AASHTO-LRFD24"
              ]
            },
            "TENDON_TYPE": {
              "type": "integer",
              "description": "Tendon Type",
              "enum": [
                0,
                1,
                2
              ],
              "default": 0
            },
            "EXPOSURE_FACTOR": {
              "type": "integer",
              "description": "Exposure Factor for Crack Width",
              "enum": [
                0,
                1,
                2
              ],
              "default": 0
            },
            "USER_FACTOR": {
              "type": "number",
              "exclusiveMinimum": 0,
              "default": 1,
              "description": "User Defined Exposure Factor"
            },
            "CORROSIVE_CONDITION": {
              "type": "integer",
              "description": "Corrosive Condition",
              "enum": [
                0,
                1
              ],
              "default": 0
            },
            "FLEXURAL_STRENGTH": {
              "type": "integer",
              "description": "Flexural Strength",
              "enum": [
                0,
                1
              ],
              "default": 0
            },
            "CONSTRUCTION_TYPE": {
              "type": "integer",
              "description": "Construction Type",
              "enum": [
                0,
                1
              ],
              "default": 1
            },
            "STRESS_CS": {
              "type": "boolean",
              "description": "Stress by Construction Stage",
              "default": false
            },
            "STRESS_SLC": {
              "type": "boolean",
              "description": "Stress by Service Load Combinations",
              "default": false
            },
            "STRESS_PT": {
              "type": "boolean",
              "description": "Stress in Prestressing Tendons",
              "default": false
            },
            "PRINCIPAL_STRESS_CS": {
              "type": "boolean",
              "description": "Principal Stress by Construction Stage",
              "default": false
            },
            "PRINCIPAL_STRESS_SLC_MAX_SHEAR": {
              "type": "boolean",
              "description": "Principal Stress by Service Load Combination (Max Shear)",
              "default": false
            },
            "PRINCIPAL_STRESS_SLC_MAX_TORSION": {
              "type": "boolean",
              "description": "Principal Stress by Service Load Combination (Max Torsion)",
              "default": false
            },
            "CRACK_CHECK": {
              "type": "boolean",
              "description": "Crack Check Option",
              "default": false
            },
            "FLEXURAL_CHECK": {
              "type": "boolean",
              "description": "Flexural Strength Check",
              "default": false
            },
            "SHEAR_CHECK": {
              "type": "boolean",
              "description": "Shear Strength Check",
              "default": false
            },
            "SHEAR_TORSION_COMBINED": {
              "type": "boolean",
              "description": "Combined Shear and Torsion Check",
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

- `DPSC`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "AASHTO-LRFD24",
      "TENDON_TYPE": 1,
      "EXPOSURE_FACTOR": 2,
      "USER_FACTOR": 0.85,
      "CORROSIVE_CONDITION": 1,
      "FLEXURAL_STRENGTH": 1,
      "CONSTRUCTION_TYPE": 1,
      "STRESS_CS": true,
      "STRESS_SLC": true,
      "STRESS_PT": true,
      "PRINCIPAL_STRESS_CS": true,
      "PRINCIPAL_STRESS_SLC_MAX_SHEAR": true,
      "PRINCIPAL_STRESS_SLC_MAX_TORSION": true,
      "CRACK_CHECK": true,
      "FLEXURAL_CHECK": true,
      "SHEAR_CHECK": true,
      "SHEAR_TORSION_COMBINED": true
    }
  }
}
```

**回應**

```json
{
  "DPSC": {
    "1": {
      "DGNCODE": "AASHTO-LRFD24",
      "TENDON_TYPE": 1,
      "EXPOSURE_FACTOR": 2,
      "USER_FACTOR": 0.85,
      "CORROSIVE_CONDITION": 1,
      "FLEXURAL_STRENGTH": 1,
      "CONSTRUCTION_TYPE": 1,
      "STRESS_CS": true,
      "STRESS_SLC": true,
      "STRESS_PT": true,
      "PRINCIPAL_STRESS_CS": true,
      "PRINCIPAL_STRESS_SLC_MAX_SHEAR": true,
      "PRINCIPAL_STRESS_SLC_MAX_TORSION": true,
      "CRACK_CHECK": true,
      "FLEXURAL_CHECK": true,
      "SHEAR_CHECK": true,
      "SHEAR_TORSION_COMBINED": true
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/DPSC"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "DGNCODE": "AASHTO-LRFD24",
      "TENDON_TYPE": 1,
      "EXPOSURE_FACTOR": 2,
      "USER_FACTOR": 0.85,
      "CORROSIVE_CONDITION": 1,
      "FLEXURAL_STRENGTH": 1,
      "CONSTRUCTION_TYPE": 1,
      "STRESS_CS": true,
      "STRESS_SLC": true,
      "STRESS_PT": true,
      "PRINCIPAL_STRESS_CS": true,
      "PRINCIPAL_STRESS_SLC_MAX_SHEAR": true,
      "PRINCIPAL_STRESS_SLC_MAX_TORSION": true,
      "CRACK_CHECK": true,
      "FLEXURAL_CHECK": true,
      "SHEAR_CHECK": true,
      "SHEAR_TORSION_COMBINED": true
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```

### 舊版韓文原文<a id="dpsc-previous-ko"></a>

**原文** [韓文 57945475575321](https://support.midasuser.com/hc/ko/articles/57945475575321)

**原文 Active Methods** `POST` · `GET` · `PUT` · `DELETE`

> ⚠️ 方法在英文文章中為 GET · PUT · DELETE，在本文中為 POST · GET · PUT · DELETE。請求 Schema 的 Key 差異在于只有英文文章為 `CRACK_CHECK`。英文 Schema 的 Assign 使用 ID "1"，本文給出數字 ID 模式。英文 Schema 將 DGNCODE 指定為必填，本文還將預力筋及設計相關設置指定為必填。

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] PSC 設計規範 · AASHTO-LRFD24: "AASHTO-LRFD24" | `"DGNCODE"` | string | - | **Required** |
| 2 | [General] 預力筋類型 · 低鬆弛鋼束: "0" · 消除應力鋼束: "1" · 預力鋼筋: "2" | `"TENDON_TYPE"` | integer | 0 | **Required** |
| 3 | [General] 裂縫寬度暴露係數 · 1 類 (1.0): "0" · 2 類 (2.0): "1" · USER: "2" | `"EXPOSURE_FACTOR"` | integer | 0 | **Required** |
| 4 | [General] 腐蝕條件 · 嚴重: "0" · 中等/輕微: "1" | `"CORROSIVE_CONDITION"` | integer | 0 | **Required** |
| 5 | [General] 抗彎強度 · 規範: "0" · 應變協調: "1" | `"FLEXURAL_STRENGTH"` | integer | 0 | **Required** |
| 6 | [General] 施工類型 · 節段施工: "0" · 非節段施工: "1" | `"CONSTRUCTION_TYPE"` | integer | 1 | **Required** |
| 7 | [General] 施工階段應力 | `"STRESS_CS"` | boolean | false | Optional |
| 8 | [General] 使用載重組合應力 | `"STRESS_SLC"` | boolean | false | Optional |
| 9 | [General] 預力鋼束應力 | `"STRESS_PT"` | boolean | false | Optional |
| 10 | [General] 施工階段主應力 | `"PRINCIPAL_STRESS_CS"` | boolean | false | Optional |
| 11 | [General] 使用載重組合主應力（最大剪力） | `"PRINCIPAL_STRESS_SLC_MAX_SHEAR"` | boolean | false | Optional |
| 12 | [General] 使用載重組合主應力（最大扭矩） | `"PRINCIPAL_STRESS_SLC_MAX_TORSION"` | boolean | false | Optional |
| 13 | [General] 抗彎強度檢核 | `"FLEXURAL_CHECK"` | boolean | false | Optional |
| 14 | [General] 抗剪強度檢核 | `"SHEAR_CHECK"` | boolean | false | Optional |
| 15 | [General] 剪扭組合檢核 | `"SHEAR_TORSION_COMBINED"` | boolean | false | Optional |
| 16 | [當 "EXPOSURE_FACTOR" 為 2 時] 使用者自訂暴露係數 約束: · 取值範圍: >= 0 | `"USER_FACTOR"` | number | 1 | **Required** |

**JSON Schema**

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
          "title": "PSC Design Code",
          "type": "object",
          "required": [
            "DGNCODE",
            "TENDON_TYPE",
            "EXPOSURE_FACTOR",
            "CORROSIVE_CONDITION",
            "FLEXURAL_STRENGTH",
            "CONSTRUCTION_TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "DGNCODE": {
              "type": "string",
              "description": "PSC Design Code",
              "enum": [
                "AASHTO-LRFD24"
              ]
            },
            "TENDON_TYPE": {
              "type": "integer",
              "description": "Tendon Type",
              "enum": [
                0,
                1,
                2
              ],
              "default": 0
            },
            "EXPOSURE_FACTOR": {
              "type": "integer",
              "description": "Exposure Factor for Crack Width",
              "enum": [
                0,
                1,
                2
              ],
              "default": 0
            },
            "USER_FACTOR": {
              "type": "number",
              "minimum": 0,
              "default": 1,
              "description": "User Defined Exposure Factor"
            },
            "CORROSIVE_CONDITION": {
              "type": "integer",
              "description": "Corrosive Condition",
              "enum": [
                0,
                1
              ],
              "default": 0
            },
            "FLEXURAL_STRENGTH": {
              "type": "integer",
              "description": "Flexural Strength",
              "enum": [
                0,
                1
              ],
              "default": 0
            },
            "CONSTRUCTION_TYPE": {
              "type": "integer",
              "description": "Construction Type",
              "enum": [
                0,
                1
              ],
              "default": 1
            },
            "STRESS_CS": {
              "type": "boolean",
              "description": "Stress by Construction Stage",
              "default": false
            },
            "STRESS_SLC": {
              "type": "boolean",
              "description": "Stress by Service Load Combinations",
              "default": false
            },
            "STRESS_PT": {
              "type": "boolean",
              "description": "Stress in Prestressing Tendons",
              "default": false
            },
            "PRINCIPAL_STRESS_CS": {
              "type": "boolean",
              "description": "Principal Stress by Construction Stage",
              "default": false
            },
            "PRINCIPAL_STRESS_SLC_MAX_SHEAR": {
              "type": "boolean",
              "description": "Principal Stress by Service Load Combination (Max Shear)",
              "default": false
            },
            "PRINCIPAL_STRESS_SLC_MAX_TORSION": {
              "type": "boolean",
              "description": "Principal Stress by Service Load Combination (Max Torsion)",
              "default": false
            },
            "FLEXURAL_CHECK": {
              "type": "boolean",
              "description": "Flexural Strength Check",
              "default": false
            },
            "SHEAR_CHECK": {
              "type": "boolean",
              "description": "Shear Strength Check",
              "default": false
            },
            "SHEAR_TORSION_COMBINED": {
              "type": "boolean",
              "description": "Combined Shear and Torsion Check",
              "default": false
            }
          },
          "allOf": [
            {
              "if": {
                "properties": {
                  "EXPOSURE_FACTOR": {
                    "const": 2
                  }
                },
                "required": [
                  "EXPOSURE_FACTOR"
                ]
              },
              "then": {
                "required": [
                  "USER_FACTOR"
                ]
              }
            }
          ]
        }
      }
    }
  }
}
```


---

## 2. `MEMB` — PSC Segment Assignment（PSC 節段分配）<a id="memb"></a>

> **功能** 將單元分配到 PSC 設計用構件。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/MEMB
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 57945530824345](https://support.midasuser.com/hc/en-us/articles/57945530824345)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 單元列表 | `"AELEM"` | array | - | **Required** |
| 2 | [General] 允許單個單元構成構件 | `"ELEM_MEMBER"` | boolean | false | Optional |
| 3 | [General] 接縫類型 · 樹脂: 0 · 水泥: 1 | `"JOINT_TYPE"` | integer | 0 | Optional |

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
            "ELEM_MEMBER": {
              "type": "boolean",
              "description": "Allow Single Element Member",
              "default": false
            },
            "JOINT_TYPE": {
              "type": "integer",
              "description": "Joint Type",
              "enum": [
                0,
                1
              ],
              "default": 0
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

- `PSCMEMB`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "AELEM": [
        1,
        2,
        3
      ],
      "ELEM_MEMBER": false,
      "JOINT_TYPE": 0
    },
    "2": {
      "AELEM": [
        4,
        5,
        6
      ],
      "ELEM_MEMBER": true,
      "JOINT_TYPE": 1
    }
  }
}
```

**回應**

```json
{
  "PSCMEMB": {
    "1": {
      "AELEM": [
        1,
        2,
        3
      ],
      "ELEM_MEMBER": false,
      "JOINT_TYPE": 0
    },
    "2": {
      "AELEM": [
        4,
        5,
        6
      ],
      "ELEM_MEMBER": true,
      "JOINT_TYPE": 1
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/MEMB"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "AELEM": [
        1,
        2,
        3
      ],
      "ELEM_MEMBER": false,
      "JOINT_TYPE": 0
    },
    "2": {
      "AELEM": [
        4,
        5,
        6
      ],
      "ELEM_MEMBER": true,
      "JOINT_TYPE": 1
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```

### 舊版韓文原文<a id="memb-previous-ko"></a>

**原文** [韓文 57945514821529](https://support.midasuser.com/hc/ko/articles/57945514821529)

**原文 Active Methods** `POST` · `GET` · `PUT` · `DELETE`

> ⚠️ 舊版表中有 ELEM_TYPE 行。最新的表和請求範例使用一般單元的 URI。兩個 JSON Schema 相同。

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 單元列表 | `"AELEM"` | Array [integer] | - | **Required** |
| 2 | [General] 單元類型 · 單元: "0" · 虛擬梁: "1" | `"ELEM_TYPE"` | integer | 0 | **Required** |
| 3 | [General] 允許單個單元構成構件 | `"ELEM_MEMBER"` | boolean | false | Optional |
| 4 | [General] 接縫類型 · 樹脂: "0" · 水泥: "1" | `"JOINT_TYPE"` | integer | 0 | **Required** |

**JSON Schema**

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
            "ELEM_MEMBER": {
              "type": "boolean",
              "description": "Allow Single Element Member",
              "default": false
            },
            "JOINT_TYPE": {
              "type": "integer",
              "description": "Joint Type",
              "enum": [
                0,
                1
              ],
              "default": 0
            }
          }
        }
      }
    }
  }
}
```


---

## 3. `SLCT` — Serviceability Load Combination Type（正常使用載重組合類型）<a id="slct"></a>

> **功能** 設置 PSC 設計的正常使用載重組合類型。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/SLCT
```

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 57945572333849](https://support.midasuser.com/hc/en-us/articles/57945572333849)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 正常使用載重組合名稱 | `"LC_NAME"` | string | - | Optional |
| 2 | [General] 正常使用載重類型 · Service Limit(SL): 0 · Service Limit1: 1 · Service Limit3: 2 | `"SL_TYPE"` | integer | - | Optional |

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
          "additionalProperties": false,
          "properties": {
            "LC_NAME": {
              "type": "string",
              "description": "Serviceability Load Combination Name"
            },
            "SL_TYPE": {
              "type": "integer",
              "description": "Serviceability Load Type",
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

- `SLCT`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "2": {
      "LC_NAME": "cLCB2",
      "SL_TYPE": 0
    },
    "3": {
      "LC_NAME": "cLCB3",
      "SL_TYPE": 1
    },
    "4": {
      "LC_NAME": "cLCB4",
      "SL_TYPE": 2
    },
    "5": {
      "LC_NAME": "cLCB5",
      "SL_TYPE": 0
    }
  }
}
```

**回應**

```json
{
  "SLCT": {
    "2": {
      "LC_NAME": "cLCB2",
      "SL_TYPE": 0
    },
    "3": {
      "LC_NAME": "cLCB3",
      "SL_TYPE": 1
    },
    "4": {
      "LC_NAME": "cLCB4",
      "SL_TYPE": 2
    },
    "5": {
      "LC_NAME": "cLCB5",
      "SL_TYPE": 0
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/SLCT"

payload = json.loads(r'''
{
  "Assign": {
    "2": {
      "LC_NAME": "cLCB2",
      "SL_TYPE": 0
    },
    "3": {
      "LC_NAME": "cLCB3",
      "SL_TYPE": 1
    },
    "4": {
      "LC_NAME": "cLCB4",
      "SL_TYPE": 2
    },
    "5": {
      "LC_NAME": "cLCB5",
      "SL_TYPE": 0
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```

### 舊版韓文原文<a id="slct-previous-ko"></a>

**原文** [韓文 57945593541657](https://support.midasuser.com/hc/ko/articles/57945593541657)

**原文 Active Methods** `POST` · `GET` · `PUT` · `DELETE`

> ⚠️ 方法在英文文章中為 GET · PUT · DELETE，在本文中為 POST · GET · PUT · DELETE。舊版 Schema 將 LC_NAME 和 SL_TYPE 指定為必填，並明確 SL_TYPE 的預設值為 0。英文 Schema 中沒有該必填列表和預設值。

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 正常使用載重組合名稱 | `"LC_NAME"` | string | - | **Required** |
| 2 | [General] 正常使用載重類型 · Service Limit(SL): "0" · Strength Limit1: "1" · Strength Limit3: "2" | `"SL_TYPE"` | integer | 0 | **Required** |

**JSON Schema**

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
            "LC_NAME",
            "SL_TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "LC_NAME": {
              "type": "string",
              "description": "Serviceability Load Combination Name"
            },
            "SL_TYPE": {
              "type": "integer",
              "description": "Serviceability Load Type",
              "enum": [
                0,
                1,
                2
              ],
              "default": 0
            }
          }
        }
      }
    }
  }
}
```


---

## 4. `INFS` — Interface shear（結合面抗剪）<a id="infs"></a>

> **功能** 輸入結合面抗剪檢核使用的條件。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/INFS
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 57945615379609](https://support.midasuser.com/hc/en-us/articles/57945615379609)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 以 ID 字符串為鍵的物件，每個條目代表一個單元（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] SURFACE_CLASSIFICATION_I | `"SURFACE_CLASSIFICATION_I"` | object | - | Optional |
| 1.1 | └ [General] 表面類别 · 粗糙化（現澆板）: 0 · 整體澆築: 1 · 人工粗糙化（輕骨料混凝土）: 2 · 人工粗糙化（普通混凝土）: 3 · 未人工粗糙化: 4 · 錨固: 5 | `"SURFACE_CLASSIFICATION"` | integer | 0 | Optional |
| 1.2 | └ [General] 參與剪力傳遞的結合面斷面寬度 Bvi · 最小值: 0 | `"BVI"` | number | 0 | Optional |
| 1.3 | └ [General] 穿過結合面剪切面的鋼筋斷面面積 Avf · 最小值: 0 | `"AVF"` | number | 0 | Optional |
| 1.4 | └ [General] 穿過結合面剪切面的鋼筋降伏強度 Fy · 最小值: 0 | `"FY"` | number | 0 | Optional |
| 2 | [General] SURFACE_CLASSIFICATION_J | `"SURFACE_CLASSIFICATION_J"` | object | - | Optional |
| 2.1 | └ [General] 表面類别 · 粗糙化（現澆板）: 0 · 整體澆築: 1 · 人工粗糙化（輕骨料混凝土）: 2 · 人工粗糙化（普通混凝土）: 3 · 未人工粗糙化: 4 · 錨固: 5 | `"SURFACE_CLASSIFICATION"` | integer | 0 | Optional |
| 2.2 | └ [General] 參與剪力傳遞的結合面斷面寬度 Bvi · 最小值: 0 | `"BVI"` | number | 0 | Optional |
| 2.3 | └ [General] 穿過結合面剪切面的鋼筋斷面面積 Avf · 最小值: 0 | `"AVF"` | number | 0 | Optional |
| 2.4 | └ [General] 穿過結合面剪切面的鋼筋降伏強度 Fy · 最小值: 0 | `"FY"` | number | 0 | Optional |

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
      "description": "Object keyed by ID strings, where each entry represents an element (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "SURFACE_CLASSIFICATION_I": {
              "type": "object",
              "description": "SURFACE_CLASSIFICATION_I",
              "additionalProperties": false,
              "properties": {
                "SURFACE_CLASSIFICATION": {
                  "type": "integer",
                  "description": "Surface Classification",
                  "enum": [
                    0,
                    1,
                    2,
                    3,
                    4,
                    5
                  ],
                  "default": 0
                },
                "BVI": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Width of the interfacial cross-section engaged in shear transfer",
                  "default": 0
                },
                "AVF": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Cross-sectional area of reinforcement crossing the interfacial shear plane",
                  "default": 0
                },
                "FY": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Yield strength of reinforcement crossing the interfacial shear plane",
                  "default": 0
                }
              }
            },
            "SURFACE_CLASSIFICATION_J": {
              "type": "object",
              "description": "SURFACE_CLASSIFICATION_J",
              "additionalProperties": false,
              "properties": {
                "SURFACE_CLASSIFICATION": {
                  "type": "integer",
                  "description": "Surface Classification",
                  "enum": [
                    0,
                    1,
                    2,
                    3,
                    4,
                    5
                  ],
                  "default": 0
                },
                "BVI": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Width of the interfacial cross-section engaged in shear transfer",
                  "default": 0
                },
                "AVF": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Cross-sectional area of reinforcement crossing the interfacial shear plane",
                  "default": 0
                },
                "FY": {
                  "type": "number",
                  "minimum": 0,
                  "default": 0,
                  "description": "Yield strength of reinforcement crossing the interfacial shear plane"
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

- `INFS`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 1,
        "BVI": 0.6,
        "AVF": 0.000258,
        "FY": 413685
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 2,
        "BVI": 0.6,
        "AVF": 0.000258,
        "FY": 413685
      }
    },
    "2": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 2,
        "BVI": 0.6,
        "AVF": 0.000516,
        "FY": 413685
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 3,
        "BVI": 0.6,
        "AVF": 0.000516,
        "FY": 413685
      }
    },
    "3": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 3,
        "BVI": 0.6,
        "AVF": 0.000774,
        "FY": 413685
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 4,
        "BVI": 0.6,
        "AVF": 0.000774,
        "FY": 413685
      }
    },
    "4": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 4,
        "BVI": 0.6,
        "AVF": 0.001032,
        "FY": 413685
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 5,
        "BVI": 0.6,
        "AVF": 0.001032,
        "FY": 413685
      }
    },
    "5": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 5,
        "BVI": 0.6,
        "AVF": 0.00129,
        "FY": 413685
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 0,
        "BVI": 0.6,
        "AVF": 0.00129,
        "FY": 413685
      }
    },
    "6": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 0,
        "BVI": 0.6,
        "AVF": 0.001548,
        "FY": 413685
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 1,
        "BVI": 0.6,
        "AVF": 0.001548,
        "FY": 413685
      }
    }
  }
}
```

**回應**

```json
{
  "INFS": {
    "1": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 1,
        "BVI": 0.6,
        "AVF": 0.000258,
        "FY": 413685.0
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 2,
        "BVI": 0.6,
        "AVF": 0.000258,
        "FY": 413685.0
      }
    },
    "2": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 2,
        "BVI": 0.6,
        "AVF": 0.000516,
        "FY": 413685.0
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 3,
        "BVI": 0.6,
        "AVF": 0.000516,
        "FY": 413685.0
      }
    },
    "3": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 3,
        "BVI": 0.6,
        "AVF": 0.000774,
        "FY": 413685.0
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 4,
        "BVI": 0.6,
        "AVF": 0.000774,
        "FY": 413685.0
      }
    },
    "4": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 4,
        "BVI": 0.6,
        "AVF": 0.001032,
        "FY": 413685.0
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 5,
        "BVI": 0.6,
        "AVF": 0.001032,
        "FY": 413685.0
      }
    },
    "5": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 5,
        "BVI": 0.6,
        "AVF": 0.00129,
        "FY": 413685.0
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 0,
        "BVI": 0.6,
        "AVF": 0.00129,
        "FY": 413685.0
      }
    },
    "6": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 0,
        "BVI": 0.6,
        "AVF": 0.001548,
        "FY": 413685.0
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 1,
        "BVI": 0.6,
        "AVF": 0.001548,
        "FY": 413685.0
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/INFS"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 1,
        "BVI": 0.6,
        "AVF": 0.000258,
        "FY": 413685
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 2,
        "BVI": 0.6,
        "AVF": 0.000258,
        "FY": 413685
      }
    },
    "2": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 2,
        "BVI": 0.6,
        "AVF": 0.000516,
        "FY": 413685
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 3,
        "BVI": 0.6,
        "AVF": 0.000516,
        "FY": 413685
      }
    },
    "3": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 3,
        "BVI": 0.6,
        "AVF": 0.000774,
        "FY": 413685
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 4,
        "BVI": 0.6,
        "AVF": 0.000774,
        "FY": 413685
      }
    },
    "4": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 4,
        "BVI": 0.6,
        "AVF": 0.001032,
        "FY": 413685
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 5,
        "BVI": 0.6,
        "AVF": 0.001032,
        "FY": 413685
      }
    },
    "5": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 5,
        "BVI": 0.6,
        "AVF": 0.00129,
        "FY": 413685
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 0,
        "BVI": 0.6,
        "AVF": 0.00129,
        "FY": 413685
      }
    },
    "6": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 0,
        "BVI": 0.6,
        "AVF": 0.001548,
        "FY": 413685
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 1,
        "BVI": 0.6,
        "AVF": 0.001548,
        "FY": 413685
      }
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```

### 舊版韓文原文<a id="infs-previous-ko"></a>

**原文** [韓文 57945592046233](https://support.midasuser.com/hc/ko/articles/57945592046233)

**原文 Active Methods** `POST` · `GET` · `PUT` · `DELETE`

> ⚠️ 舊版 Schema 將 INTERFACE_SHEAR 和 SURFACE_CLASSIFICATION 指定為必填。英文 Schema 不設該必填列表，並明確兩端 AVF·BVI·FY 的預設值為 0。

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 以 ID 字符串為鍵的物件，每個條目代表一個單元（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] SURFACE_CLASSIFICATION_I | `"SURFACE_CLASSIFICATION_I"` | object | - | Optional |
| 1.1 | └ [General] 表面類别 · 粗糙化（現澆板）: "0" · 整體澆築: "1" · 人工粗糙化（輕骨料混凝土）: "2" · 人工粗糙化（普通混凝土）: "3" · 未人工粗糙化: "4" · 錨固: "5" | `"SURFACE_CLASSIFICATION"` | integer | 0 | Optional |
| 1.2 | └ [General] Bvi 約束: · 取值範圍: >= 0 | `"BVI"` | number | - | Optional |
| 1.3 | └ [General] Avf 約束: · 取值範圍: >= 0 | `"AVF"` | number | - | Optional |
| 1.4 | └ [General] Fy 約束: · 取值範圍: >= 0 | `"FY"` | number | - | Optional |
| 2 | [General] SURFACE_CLASSIFICATION_J | `"SURFACE_CLASSIFICATION_J"` | object | - | Optional |
| 2.1 | └ [General] 表面類别 · 粗糙化（現澆板）: "0" · 整體澆築: "1" · 人工粗糙化（輕骨料混凝土）: "2" · 人工粗糙化（普通混凝土）: "3" · 未人工粗糙化: "4" · 錨固: "5" | `"SURFACE_CLASSIFICATION"` | integer | 0 | Optional |
| 2.2 | └ [General] Bvi 約束: · 取值範圍: >= 0 | `"BVI"` | number | - | Optional |
| 2.3 | └ [General] Avf 約束: · 取值範圍: >= 0 | `"AVF"` | number | - | Optional |
| 2.4 | └ [General] Fy 約束: · 取值範圍: >= 0 | `"FY"` | number | - | Optional |

**JSON Schema**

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
      "description": "Object keyed by ID strings, where each entry represents an element (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "INTERFACE_SHEAR",
            "SURFACE_CLASSIFICATION"
          ],
          "additionalProperties": false,
          "properties": {
            "SURFACE_CLASSIFICATION_I": {
              "type": "object",
              "description": "SURFACE_CLASSIFICATION_I",
              "additionalProperties": false,
              "x-ui": {
                "label": "SURFACE_CLASSIFICATION_I",
                "order": 3
              },
              "properties": {
                "SURFACE_CLASSIFICATION": {
                  "type": "integer",
                  "description": "Surface Classification",
                  "enum": [
                    0,
                    1,
                    2,
                    3,
                    4,
                    5
                  ],
                  "default": 0,
                  "x-ui": {
                    "component": "RadioGroup",
                    "label": "Surface Classification",
                    "order": 1
                  },
                  "x-enum-labels": {
                    "0": "Roughened (CIP slab)",
                    "1": "Monolithically",
                    "2": "Intentionally roughened (LWC)",
                    "3": "Intentionally roughened (NWC)",
                    "4": "Not intentionally roughened",
                    "5": "Anchored"
                  }
                },
                "BVI": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Width of the interfacial cross-section engaged in shear transfer",
                  "x-ui": {
                    "label": "Bvi",
                    "order": 1
                  }
                },
                "AVF": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Cross-sectional area of reinforcement crossing the interfacial shear plane",
                  "x-ui": {
                    "label": "Avf",
                    "order": 2
                  }
                },
                "FY": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Yield strength of reinforcement crossing the interfacial shear plane",
                  "x-ui": {
                    "label": "Fy",
                    "order": 3
                  }
                }
              }
            },
            "SURFACE_CLASSIFICATION_J": {
              "type": "object",
              "description": "SURFACE_CLASSIFICATION_J",
              "additionalProperties": false,
              "x-ui": {
                "label": "SURFACE_CLASSIFICATION_J",
                "order": 3
              },
              "properties": {
                "SURFACE_CLASSIFICATION": {
                  "type": "integer",
                  "description": "Surface Classification",
                  "enum": [
                    0,
                    1,
                    2,
                    3,
                    4,
                    5
                  ],
                  "default": 0,
                  "x-ui": {
                    "component": "RadioGroup",
                    "label": "Surface Classification",
                    "order": 1
                  },
                  "x-enum-labels": {
                    "0": "Roughened (CIP slab)",
                    "1": "Monolithically",
                    "2": "Intentionally roughened (LWC)",
                    "3": "Intentionally roughened (NWC)",
                    "4": "Not intentionally roughened",
                    "5": "Anchored"
                  }
                },
                "BVI": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Width of the interfacial cross-section engaged in shear transfer",
                  "x-ui": {
                    "label": "Bvi",
                    "order": 1
                  }
                },
                "AVF": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Cross-sectional area of reinforcement crossing the interfacial shear plane",
                  "x-ui": {
                    "label": "Avf",
                    "order": 2
                  }
                },
                "FY": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Yield strength of reinforcement crossing the interfacial shear plane",
                  "x-ui": {
                    "label": "Fy",
                    "order": 3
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


---

## 5. `MATD` — Modify Material（修改材料）<a id="matd"></a>

> **功能** 修改 PSC 設計用主梁·板的混凝土及鋼筋材料。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/MATD
```

### Active Methods

`GET` · `PUT` · `DELETE`

> ⚠️ 與最新英文文章同 ID 的韓文版列出 GET·PUT·DELETE。舊版英文正文中還顯示了 POST。

### Specifications

**原文** [英文 58043488354969](https://support.midasuser.com/hc/en-us/articles/58043488354969)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是材料 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 主梁材料類型 | `"GIRDER_MATL_PROP"` | object | - | Optional |
| 1.1 | └ [General] CODE · None: "None" · ASTM19(RC): "ASTM19(RC)" · ASTM(RC): "ASTM(RC)" · U.S.C(US)(RC): "U.S.C(US)(RC)" · U.S.C(SI)(RC): "U.S.C(SI)(RC)" · NMX2023(RC): "NMX2023(RC)" · NMX2023(MKS)(RC): "NMX2023(MKS)(RC)" · NMX NTC-2017(RC): "NMX NTC-2017(RC)" · CSA(RC): "CSA(RC)" · BS(RC): "BS(RC)" · EN04(RC): "EN04(RC)" · EN(RC): "EN(RC)" · NTC08(RC): "NTC08(RC)" · NTC12(RC): "NTC12(RC)" · NTC18(RC): "NTC18(RC)" · UNI(RC): "UNI(RC)" · SS(RC): "SS(RC)" · GOST-SP(RC): "GOST-SP(RC)" · GOST-SNIP(RC): "GOST-SNIP(RC)" · JIS(RC): "JIS(RC)" · JIS-Civil(RC): "JIS-Civil(RC)" · JTJ023-85(RC): "JTJ023-85(RC)" · Q/CR 9300-18(RC): "Q/CR 9300-18(RC)" · GB 50917-13(RC): "GB 50917-13(RC)" · GB/T10(RC): "GB/T10(RC)" · GB(RC): "GB(RC)" · GB-Civil(RC): "GB-Civil(RC)" · TB10092-17(RC): "TB10092-17(RC)" · JTG3362-18(RC): "JTG3362-18(RC)" · JTG04(RC): "JTG04(RC)" · TB05(RC): "TB05(RC)" · KS19(RC): "KS19(RC)" · KS01(RC): "KS01(RC)" · KS(RC): "KS(RC)" · KSCE-LSD15(RC): "KSCE-LSD15(RC)" · KS01-Civil(RC): "KS01-Civil(RC)" · KS-Civil(RC): "KS-Civil(RC)" · PNS49(RC): "PNS49(RC)" · SNI(RC): "SNI(RC)" · TIS(RC): "TIS(RC)" · TIS(MKS)(RC): "TIS(MKS)(RC)" · IRC(RC): "IRC(RC)" · IRS(RC): "IRS(RC)" · IS(RC): "IS(RC)" · CNS560-18(RC): "CNS560-18(RC)" · CNS560(RC): "CNS560(RC)" · CNS(RC): "CNS(RC)" · AS17(RC): "AS17(RC)" · TMH7(RC): "TMH7(RC)" · SP63.2018(RC): "SP63.2018(RC)" · TS(RC): "TS(RC)" · NBR 6118(RC): "NBR 6118(RC)" · TCVN2018(RC): "TCVN2018(RC)" · CSA-S6-25(RC): "CSA-S6-25(RC)" | `"CODE"` | string | - | **Required** |
| 1.2 | └ [當 CODE = "None" 時] NAME | `"NAME"` | string | - | **Required** |
| 1.3 | └ [當 CODE in ["ASTM19(RC)", "ASTM(RC)", "U.S.C(US)(RC)"] 時] GRADE · Grade C2500 · Grade C3000 · Grade C3500 · Grade C4000 · Grade C4500 · Grade C5000 · Grade C6000 · Grade C7000 · Grade C8000 · Grade C9000 · Grade C10000 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE in ["U.S.C(SI)(RC)", "PNS49(RC)"] 時] GRADE · Grade C18 · Grade C21 · Grade C25 · Grade C28 · Grade C32 · Grade C35 · Grade C42 · Grade C49 · Grade C56 · Grade C63 · Grade C69 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE in ["NMX2023(RC)", "NMX2023(MKS)(RC)"] 時] GRADE · 250-C1A(C) · 250-C1A(B) · 300-C1A(C) · 300-C1A(B) · 350-C1A(C) · 350-C1A(B) · 400-C1B(C) · 400-C1B(B) · 450-C1B(C) · 450-C1B(B) · 500-C1B(C) · 500-C1B(B) · 550-C1B(C) · 550-C1B(B) · 600-C1B(C) · 600-C1B(B) · 650-C1B(C) · 650-C1B(B) · 700-C1B(C) · 700-C1B(B) · 200-C2 · 250-C2 · 300-C2 · 350-C2 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "NMX NTC-2017(RC)" 時] GRADE · 200-C1C · 250-C1C · 300-C1C · 350-C1C · 400-C1C · 450-C1C · 500-C1C · 550-C1C · 600-C1C · 650-C1C · 700-C1C · 750-C1C · 800-C1C · 200-C1B · 250-C1B · 300-C1B · 350-C1B · 400-C1B · 450-C1B · 500-C1B · 550-C1B · 600-C1B · 650-C1B · 700-C1B · 750-C1B · 800-C1B · 150-C2 · 200-C2 · 250-C2 · 300-C2 · 400-C2 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "CSA(RC)" 時] GRADE · C25 · C30 · C35 · C40 · C45 · C50 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "BS(RC)" 時] GRADE · C15 · C20 · C25 · C30 · C35 · C40 · C45 · C50 · C55 · C60 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE in ["EN04(RC)", "SS(RC)"] 時] GRADE · C12/15 · C16/20 · C20/25 · C25/30 · C30/37 · C32/40 · C35/45 · C40/50 · C45/55 · C50/60 · C55/67 · C60/75 · C70/85 · C80/95 · C90/105 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "EN(RC)" 時] GRADE · C12/15 · C16/20 · C20/25 · C25/30 · C30/37 · C35/45 · C40/50 · C45/55 · C50/60 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE in ["NTC08(RC)", "NTC12(RC)", "NTC18(RC)"] 時] GRADE · C8/10 · C12/15 · C16/20 · C20/25 · C25/30 · C28/35 · C30/37 · C32/40 · C35/45 · C40/50 · C45/55 · C50/60 · C55/67 · C60/75 · C70/85 · C80/95 · C90/105 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "UNI(RC)" 時] GRADE · Rck10 · Rck15 · Rck20 · Rck25 · Rck30 · Rck35 · Rck40 · Rck45 · Rck50 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE in ["GOST-SP(RC)", "GOST-SNIP(RC)"] 時] GRADE · B20 · B22.5 · B25 · B27.5 · B30 · B35 · B40 · B45 · B50 · B55 · B60 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "JIS(RC)" 時] GRADE · Fc18 · Fc21 · Fc24 · Fc27 · Fc30 · Fc33 · Fc36 · Fc39 · Fc42 · Fc45 · Fc48 · Fc51 · Fc54 · Fc57 · Fc60 · Fc18(LT1) · Fc21(LT1) · Fc24(LT1) · Fc27(LT1) · Fc30(LT1) · Fc33(LT1) · Fc36(LT1) · Fc18(LT2) · Fc21(LT2) · Fc24(LT2) · Fc27(LT2) | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "JIS-Civil(RC)" 時] GRADE · Fc21 · Fc24 · Fc27 · Fc30 · Fc36 · Fc40 · Fc50 · Fc60 · Fc70 · Fc80 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "JTJ023-85(RC)" 時] GRADE · C15 · C20 · C25 · C30 · C40 · C50 · C60 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE in ["Q/CR 9300-18(RC)", "TB10092-17(RC)"] 時] GRADE · C25 · C30 · C35 · C40 · C45 · C50 · C55 · C60 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "GB 50917-13(RC)" 時] GRADE · C30 · C35 · C40 · C45 · C50 · C55 · C60 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE in ["GB/T10(RC)", "GB(RC)", "JTG04(RC)"] 時] GRADE · C15 · C20 · C25 · C30 · C35 · C40 · C45 · C50 · C55 · C60 · C65 · C70 · C75 · C80 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "GB-Civil(RC)" 時] GRADE · 15 · 20 · 25 · 30 · 40 · 50 · 60 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "JTG3362-18(RC)" 時] GRADE · C25 · C30 · C35 · C40 · C45 · C50 · C55 · C60 · C65 · C70 · C75 · C80 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "TB05(RC)" 時] GRADE · C20 · C25 · C30 · C35 · C40 · C45 · C50 · C55 · C60 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE in ["KS19(RC)", "KS01(RC)", "KS01-Civil(RC)"] 時] GRADE · C15 · C18 · C21 · C24 · C27 · C30 · C35 · C40 · C45 · C49 · C50 · C55 · C60 · C65 · C70 · C75 · C80 · C85 · C90 · C95 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE in ["KS(RC)", "KS-Civil(RC)"] 時] GRADE · C150 · C180 · C210 · C240 · C270 · C300 · C350 · C400 · C450 · C500 · C550 · C600 · C650 · C700 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "KSCE-LSD15(RC)" 時] GRADE · C15 · C18 · C21 · C24 · C27 · C30 · C35 · C40 · C45 · C50 · C55 · C60 · C65 · C70 · C75 · C80 · C85 · C90 · C95 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "SNI(RC)" 時] GRADE · fc17 · fc21 · fc25 · fc30 · fc35 · fc40 · fc45 · fc50 · fc55 · fc60 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE in ["TIS(RC)", "TIS(MKS)(RC)"] 時] GRADE · C150 · C180 · C210 · C240 · C250 · C280 · C300 · C320 · C350 · C380 · C400 · C450 · C500 · C550 · C600 · C650 · C700 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [當 CODE = "IRC(RC)" 時] GRADE · M15 · M20 · M25 · M30 · M35 · M40 · M45 · M50 · M55 · M60 · M65 · M70 · M75 · M80 · M85 · M90 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [CODE = "IRS(RC)" 時] GRADE · M20 · M25 · M30 · M35 · M40 · M45 · M50 · M55 · M60 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [CODE = "IS(RC)" 時] GRADE · M10 · M15 · M20 · M25 · M30 · M35 · M40 · M45 · M50 · M55 · M60 · M65 · M70 · M75 · M80 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [CODE = "CNS560-18(RC)" 時] GRADE · C210 · C245 · C280 · C315 · C350 · C420 · C490 · C560 · C700 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [CODE 為 ["CNS560(RC)", "CNS(RC)"] 之一時] GRADE · C210 · C245 · C280 · C315 · C350 · C420 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [CODE = "AS17(RC)" 時] GRADE · C20 · C25 · C32 · C40 · C50 · C65 · C80 · C100 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [CODE = "TMH7(RC)" 時] GRADE · Grade 20 · Grade 25 · Grade 30 · Grade 40 · Grade 50 · Grade 60 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [CODE = "SP63.2018(RC)" 時] GRADE · B3.5 · B5 · B7.5 · B10 · B12.5 · B15 · B20 · B25 · B30 · B35 · B40 · B45 · B50 · B55 · B60 · B70 · B80 · B90 · B100 · B3.5A · B5A · B7.5A · B10A · B12.5A · B15A · B20A · B25A · B30A · B35A · B40A · B15B · B20B · B25B · B30B · B35B · B40B · B45B · B50B · B55B · B60B · LB2.5D800 · LB3.5D800 · LB5D800 · LB7.5D800 · LB2.5D1000 · LB3.5D1000 · LB5D1000 · LB7.5D1000 · LB10D1000 · LB12.5D1000 · LB2.5D1200 · LB3.5D1200 · LB5D1200 · LB7.5D1200 · LB10D1200 · LB12.5D1200 · LB15D1200 · LB2.5D1400 · LB3.5D1400 · LB5D1400 · LB7.5D1400 · LB10D1400 · LB12.5D1400 · LB15D1400 · LB20D1400 · LB25D1400 · LB30D1400 · LB3.5D1600 · LB5D1600 · LB7.5D1600 · LB10D1600 · LB12.5D1600 · LB15D1600 · LB20D1600 · LB25D1600 · LB30D1600 · LB35D1600 · LB5D1800 · LB7.5D1800 · LB10D1800 · LB12.5D1800 · LB15D1800 · LB20D1800 · LB25D1800 · LB30D1800 · LB35D1800 · LB40D1800 · LB7.5D2000 · LB10D2000 · LB12.5D2000 · LB15D2000 · LB20D2000 · LB25D2000 · LB30D2000 · LB35D2000 · LB40D2000 · CB1.5D500 · CB1.5D600 · CB2D600 · CB2.5D600 · CB1.5D700 · CB2D700 · CB2.5D700 · CB3.5D700 · CB2.5D800 · CB3.5D800 · CB5D800 · CB3.5D900 · CB5D900 · CB7.5D900 · CB5D1000 · CB7.5D1000 · CB10D1000 · CB7.5D1100 · CB10D1100 · CB12.5D1100 · CB15D1100 · CB10D1200 · CB12.5D1200 · CB15D1200 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [CODE = "TS(RC)" 時] GRADE · C16 · C18 · C20 · C25 · C30 · C35 · C40 · C45 · C50 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [CODE = "NBR 6118(RC)" 時] GRADE · C20BD · C20GG · C20LS · C20SS · C25BD · C25GG · C25LS · C25SS · C30BD · C30GG · C30LS · C30SS · C35BD · C35GG · C35LS · C35SS · C40BD · C40GG · C40LS · C40SS · C45BD · C45GG · C45LS · C45SS · C50BD · C50GG · C50LS · C50SS · C55BD · C55GG · C55LS · C55SS · C60BD · C60GG · C60LS · C60SS · C65BD · C65GG · C65LS · C65SS · C70BD · C70GG · C70LS · C70SS · C75BD · C75GG · C75LS · C75SS · C80BD · C80GG · C80LS · C80SS · C85BD · C85GG · C85LS · C85SS · C90BD · C90GG · C90LS · C90SS | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [CODE = "TCVN2018(RC)" 時] GRADE · B3.5 · B5 · B7.5 · B10 · B12.5 · B15 · B20 · B25 · B30 · B35 · B40 · B45 · B50 · B55 · B60 · B70 · B80 · B90 · B100 | `"GRADE"` | string | - | **Required** |
| 1.3 | └ [CODE = "CSA-S6-25(RC)" 時] GRADE · C30 · C35 · C40 · C45 · C50 · C55 · C60 · C65 · C70 · C75 · C80 · C85 | `"GRADE"` | string | - | **Required** |
| 1.4 | └ [CODE = "None" 時] COMP_STRENGTH | `"COMP_STRENGTH"` | number | - | **Required** |
| 1.5 | └ [CODE = "None" 時] 輕質混凝土係數選項。 | `"LIGHT_WEIGHT_FACTOR"` | boolean | - | Optional |
| 1.6 | └ [LIGHT_WEIGHT_FACTOR = true 時] 輕質混凝土係數值。LIGHT_WEIGHT_FACTOR 為 true 時必填。 · 範圍: 0.75~1 | `"FACTOR_VALUE"` | number | - | **Required** |
| 2 | [一般] 主梁鋼筋選擇 | `"GIRDER_REBAR_PROP"` | object | - | Optional |
| 2.1 | └ [一般] 鋼筋設計規範。CODE 為 'None' 時，不選擇 GRADE_MAIN_REBAR 和 GRADE_SUB_REBAR，而是直接輸入自定義鋼筋名稱、Fy 和 Fys。 · None: "None" · ASTM19(RC): "ASTM19(RC)" · ASTM(RC): "ASTM(RC)" · U.S.C(US)(RC): "U.S.C(US)(RC)" · U.S.C(SI)(RC): "U.S.C(SI)(RC)" · NMX2023(RC): "NMX2023(RC)" · NMX2023(MKS)(RC): "NMX2023(MKS)(RC)" · NMX NTC-2017(RC): "NMX NTC-2017(RC)" · CSA(RC): "CSA(RC)" · BS(RC): "BS(RC)" · EN04(RC): "EN04(RC)" · EN(RC): "EN(RC)" · NTC08(RC): "NTC08(RC)" · NTC12(RC): "NTC12(RC)" · NTC18(RC): "NTC18(RC)" · UNI(RC): "UNI(RC)" · SS(RC): "SS(RC)" · GOST-SP(RC): "GOST-SP(RC)" · GOST-SNIP(RC): "GOST-SNIP(RC)" · JIS(RC): "JIS(RC)" · JIS-Civil(RC): "JIS-Civil(RC)" · JTJ023-85(RC): "JTJ023-85(RC)" · Q/CR 9300-18(RC): "Q/CR 9300-18(RC)" · GB 50917-13(RC): "GB 50917-13(RC)" · GB/T10(RC): "GB/T10(RC)" · GB(RC): "GB(RC)" · GB-Civil(RC): "GB-Civil(RC)" · TB10092-17(RC): "TB10092-17(RC)" · JTG3362-18(RC): "JTG3362-18(RC)" · JTG04(RC): "JTG04(RC)" · TB05(RC): "TB05(RC)" · KS19(RC): "KS19(RC)" · KS01(RC): "KS01(RC)" · KS(RC): "KS(RC)" · KSCE-LSD15(RC): "KSCE-LSD15(RC)" · KS01-Civil(RC): "KS01-Civil(RC)" · KS-Civil(RC): "KS-Civil(RC)" · PNS49(RC): "PNS49(RC)" · SNI(RC): "SNI(RC)" · TIS(RC): "TIS(RC)" · TIS(MKS)(RC): "TIS(MKS)(RC)" · IRC(RC): "IRC(RC)" · IRS(RC): "IRS(RC)" · IS(RC): "IS(RC)" · CNS560-18(RC): "CNS560-18(RC)" · CNS560(RC): "CNS560(RC)" · CNS(RC): "CNS(RC)" · AS17(RC): "AS17(RC)" · TMH7(RC): "TMH7(RC)" · SP63.2018(RC): "SP63.2018(RC)" · TS(RC): "TS(RC)" · NBR 6118(RC): "NBR 6118(RC)" · TCVN2018(RC): "TCVN2018(RC)" · CSA-S6-25(RC): "CSA-S6-25(RC)" | `"CODE"` | string | - | **Required** |
| 2.2 | └ [CODE = "ASTM19(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · Grade 40 · Grade 60 · Grade 80 · Grade 100 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "ASTM19(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Grade 40 · Grade 60 · Grade 80 · Grade 100 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "ASTM(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · Grade 40 · Grade 50 · Grade 60 · Grade 75 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "ASTM(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Grade 40 · Grade 50 · Grade 60 · Grade 75 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "U.S.C(US)(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · Grade 40 · Grade 60 · Grade 75 · Grade 80 · Grade 100 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "U.S.C(US)(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Grade 40 · Grade 60 · Grade 75 · Grade 80 · Grade 100 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "U.S.C(SI)(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · Grade 280 · Grade 420 · Grade 520 · Grade 550 · Grade 690 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "U.S.C(SI)(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Grade 280 · Grade 420 · Grade 520 · Grade 550 · Grade 690 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE 為 ["NMX2023(RC)", "NMX2023(MKS)(RC)", "NMX NTC-2017(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · Grade 42 · Grade 56 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE 為 ["NMX2023(RC)", "NMX2023(MKS)(RC)", "NMX NTC-2017(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Grade 42 · Grade 56 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "CSA(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · 300R · 400R · 500R · 400W · 500W | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "CSA(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · 300R · 400R · 500R · 400W · 500W | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "BS(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · S250 · S460 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "BS(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · S250 · S460 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE 為 ["EN04(RC)", "SS(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · Class A · Class B · Class C | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE 為 ["EN04(RC)", "SS(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Class A · Class B · Class C | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "EN(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · S220 · S250 · S300 · S400 · S460 · S500 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "EN(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · S220 · S250 · S300 · S400 · S460 · S500 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE 為 ["NTC08(RC)", "NTC12(RC)", "NTC18(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · B450C | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE 為 ["NTC08(RC)", "NTC12(RC)", "NTC18(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · B450C | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "UNI(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · FeB22k · FeB32k · FeB38k · FeB44k · B450C | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "UNI(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · FeB22k · FeB32k · FeB38k · FeB44k · B450C | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "GOST-SP(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · A240 · A300 · A400 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "GOST-SP(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · A240 · A300 · A400 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "GOST-SNIP(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · A-I · A-II · A-III | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "GOST-SNIP(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · A-I · A-II · A-III | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "JIS(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · SR235 · SR295 · SD295A · SD295B · SD345 · SD390 · SD490 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "JIS(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SR235 · SR295 · SD295A · SD295B · SD345 · SD390 · SD490 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "JIS-Civil(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · SR235 · SD295A · SD295B · SD345 · SD390 · SD490 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "JIS-Civil(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SR235 · SD295A · SD295B · SD345 · SD390 · SD490 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE 為 ["JTJ023-85(RC)", "GB-Civil(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · Grade 1 · Grade 2 · Grade 3 · 5 Hao | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE 為 ["JTJ023-85(RC)", "GB-Civil(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Grade 1 · Grade 2 · Grade 3 · 5 Hao | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE 為 ["Q/CR 9300-18(RC)", "TB10092-17(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRB500 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE 為 ["Q/CR 9300-18(RC)", "TB10092-17(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRB500 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "GB 50917-13(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRBF400 · RRB400 · HRB500 · HRBF500 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "GB 50917-13(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRBF400 · RRB400 · HRB500 · HRBF500 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "GB/T10(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRBF400 · RRB400 · HRB500 · HRBF500 · RRB500 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "GB/T10(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRBF400 · RRB400 · HRB500 · HRBF500 · RRB500 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "GB(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · HPB235 · HRB335 · HRB400 · RRB400 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "GB(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · HPB235 · HRB335 · HRB400 · RRB400 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "JTG3362-18(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRBF400 · RRB400 · HRB500 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "JTG3362-18(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRBF400 · RRB400 · HRB500 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "JTG04(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · R235 · HRB335 · HRB400 · KL400 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "JTG04(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · R235 · HRB335 · HRB400 · KL400 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "TB05(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · Q235 · HRB335 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "TB05(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Q235 · HRB335 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "KS19(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · SD300 · SD400 · SD500 · SD600 · SD700 · SD400S · SD500S · SD600S | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "KS19(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SD300 · SD400 · SD500 · SD600 · SD700 · SD400S · SD500S · SD600S | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE 為 ["KS01(RC)", "KSCE-LSD15(RC)", "KS01-Civil(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · SD240 · SD300 · SD350 · SD400 · SD500 · SD600 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE 為 ["KS01(RC)", "KSCE-LSD15(RC)", "KS01-Civil(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SD240 · SD300 · SD350 · SD400 · SD500 · SD600 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE 為 ["KS(RC)", "KS-Civil(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · SD24 · SD30 · SD35 · SD40 · SD50 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE 為 ["KS(RC)", "KS-Civil(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SD24 · SD30 · SD35 · SD40 · SD50 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "PNS49(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · 230R · 280R · 420R · 520R · 550R | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "PNS49(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · 230R · 280R · 420R · 520R · 550R | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "SNI(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · BjTP 280 · BjTS 280 · BjTS 420A · BjTS 420B · BjTS 520 · BjTS 550 · BjTS 700 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "SNI(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · BjTP 280 · BjTS 280 · BjTS 420A · BjTS 420B · BjTS 520 · BjTS 550 · BjTS 700 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE 為 ["TIS(RC)", "TIS(MKS)(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · SR24 · SD30 · SD40 · SD50 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE 為 ["TIS(RC)", "TIS(MKS)(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SR24 · SD30 · SD40 · SD50 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE 為 ["IRC(RC)", "IRS(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · Fe415 · Fe500 · Fe550 · Fe600 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE 為 ["IRC(RC)", "IRS(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Fe415 · Fe500 · Fe550 · Fe600 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "IS(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · Fe240 · Fe250 · Fe415 · Fe500 · Fe550 · Fe600 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "IS(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Fe240 · Fe250 · Fe415 · Fe500 · Fe550 · Fe600 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "CNS560-18(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · SD280 · SD280W · SD420 · SD420W · SD490W · SD550W · SD690 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "CNS560-18(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SD280 · SD280W · SD420 · SD420W · SD490W · SD550W · SD690 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "CNS560(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · SR240 · SR300 · SD280 · SD280W · SD420 · SD420W · SD490 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "CNS560(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SR240 · SR300 · SD280 · SD280W · SD420 · SD420W · SD490 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "CNS(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · SD24 · SD28 · SD30 · SD35 · SD42 · SD42W · SD50 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "CNS(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SD24 · SD28 · SD30 · SD35 · SD42 · SD42W · SD50 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "AS17(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · D500L · D500N · D500E · D500LP · D600N | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "AS17(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · D500L · D500N · D500E · D500LP · D600N | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "TMH7(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · Type A · Type B · Type C | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "TMH7(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Type A · Type B · Type C | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "SP63.2018(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · A240 · A240_sw · A400 · A400_sw · A500 · A500_sw · A600 · A800 · A1000 · B500 · B500_sw · BP500 · BP1200 · BP1300 · BP1400 · BP1500 · BP1600 · K1400 · K1450 · K1500 · K1550 · K1650 · K1750 · K1850 · K1900 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "SP63.2018(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · A240 · A240_sw · A400 · A400_sw · A500 · A500_sw · A600 · A800 · A1000 · B500 · B500_sw · BP500 · BP1200 · BP1300 · BP1400 · BP1500 · BP1600 · K1400 · K1450 · K1500 · K1550 · K1650 · K1750 · K1850 · K1900 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "TS(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · B420C · B520C | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "TS(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · B420C · B520C | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "NBR 6118(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · CA25 · CA50 · CA60 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "NBR 6118(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · CA25 · CA50 · CA60 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "TCVN2018(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · CB300-V · CB400-V · CB500-V · CB600-V | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "TCVN2018(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · CB300-V · CB400-V · CB500-V · CB600-V | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.2 | └ [CODE = "CSA-S6-25(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · 400W · 500W · 600W | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 2.3 | └ [CODE = "CSA-S6-25(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · 400W · 500W · 600W | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 2.4 | └ [CODE = "None" 時] 使用者自訂的主筋名稱。CODE 為 'None' 時必填。 | `"NAME_MAIN_REBAR"` | string | - | **Required** |
| 2.5 | └ [CODE = "None" 時] 使用者自訂的次要鋼筋名稱。CODE 為 'None' 時必填。 | `"NAME_SUB_REBAR"` | string | - | **Required** |
| 2.6 | └ [CODE = "None" 時] 主筋降伏強度。CODE 為 'None' 時可由使用者輸入。 · 最小值: 0 | `"Fy"` | number | - | **Required** |
| 2.7 | └ [CODE = "None" 時] 次要鋼筋降伏強度。CODE 為 'None' 時可由使用者輸入。 · 最小值: 0 | `"Fys"` | number | - | **Required** |
| 3 | [一般] 寫入橋面板材料（SLAB_MATL_PROP 和 SLAB_REBAR_PROP）。僅在模型含有 PSC 組合斷面時使用，此時兩個橋面板物件均為必填。為 false 或省略時，保留已存儲的橋面板資料 | `"SLAB_PROP"` | boolean | false | Optional |
| 4 | [SLAB_PROP = true 時] 橋面板材料類型 | `"SLAB_MATL_PROP"` | object | - | **Required** |
| 4.1 | └ [SLAB_PROP = true 時] 混凝土設計規範。CODE 為 'None' 時，不選擇 GRADE，而是輸入自定義材料 NAME。 · None: "None" · ASTM19(RC): "ASTM19(RC)" · ASTM(RC): "ASTM(RC)" · U.S.C(US)(RC): "U.S.C(US)(RC)" · U.S.C(SI)(RC): "U.S.C(SI)(RC)" · NMX2023(RC): "NMX2023(RC)" · NMX2023(MKS)(RC): "NMX2023(MKS)(RC)" · NMX NTC-2017(RC): "NMX NTC-2017(RC)" · CSA(RC): "CSA(RC)" · BS(RC): "BS(RC)" · EN04(RC): "EN04(RC)" · EN(RC): "EN(RC)" · NTC08(RC): "NTC08(RC)" · NTC12(RC): "NTC12(RC)" · NTC18(RC): "NTC18(RC)" · UNI(RC): "UNI(RC)" · SS(RC): "SS(RC)" · GOST-SP(RC): "GOST-SP(RC)" · GOST-SNIP(RC): "GOST-SNIP(RC)" · JIS(RC): "JIS(RC)" · JIS-Civil(RC): "JIS-Civil(RC)" · JTJ023-85(RC): "JTJ023-85(RC)" · Q/CR 9300-18(RC): "Q/CR 9300-18(RC)" · GB 50917-13(RC): "GB 50917-13(RC)" · GB/T10(RC): "GB/T10(RC)" · GB(RC): "GB(RC)" · GB-Civil(RC): "GB-Civil(RC)" · TB10092-17(RC): "TB10092-17(RC)" · JTG3362-18(RC): "JTG3362-18(RC)" · JTG04(RC): "JTG04(RC)" · TB05(RC): "TB05(RC)" · KS19(RC): "KS19(RC)" · KS01(RC): "KS01(RC)" · KS(RC): "KS(RC)" · KSCE-LSD15(RC): "KSCE-LSD15(RC)" · KS01-Civil(RC): "KS01-Civil(RC)" · KS-Civil(RC): "KS-Civil(RC)" · PNS49(RC): "PNS49(RC)" · SNI(RC): "SNI(RC)" · TIS(RC): "TIS(RC)" · TIS(MKS)(RC): "TIS(MKS)(RC)" · IRC(RC): "IRC(RC)" · IRS(RC): "IRS(RC)" · IS(RC): "IS(RC)" · CNS560-18(RC): "CNS560-18(RC)" · CNS560(RC): "CNS560(RC)" · CNS(RC): "CNS(RC)" · AS17(RC): "AS17(RC)" · TMH7(RC): "TMH7(RC)" · SP63.2018(RC): "SP63.2018(RC)" · TS(RC): "TS(RC)" · NBR 6118(RC): "NBR 6118(RC)" · TCVN2018(RC): "TCVN2018(RC)" · CSA-S6-25(RC): "CSA-S6-25(RC)" | `"CODE"` | string | - | **Required** |
| 4.2 | └ [CODE = "None" 時] 使用者自訂的混凝土材料名稱。僅在 CODE 為 'None' 時使用。 | `"NAME"` | string | - | **Required** |
| 4.3 | └ [CODE 為 ["ASTM19(RC)", "ASTM(RC)", "U.S.C(US)(RC)"] 之一時] 混凝土材料等級。CODE 不為 'None' 時必填。 · Grade C2500 · Grade C3000 · Grade C3500 · Grade C4000 · Grade C4500 · Grade C5000 · Grade C6000 · Grade C7000 · Grade C8000 · Grade C9000 · Grade C10000 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE 為 ["U.S.C(SI)(RC)", "PNS49(RC)"] 之一時] 混凝土材料等級。CODE 不為 'None' 時必填。 · Grade C18 · Grade C21 · Grade C25 · Grade C28 · Grade C32 · Grade C35 · Grade C42 · Grade C49 · Grade C56 · Grade C63 · Grade C69 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE 為 ["NMX2023(RC)", "NMX2023(MKS)(RC)"] 之一時] 混凝土材料等級。CODE 不為 'None' 時必填。 · 250-C1A(C) · 250-C1A(B) · 300-C1A(C) · 300-C1A(B) · 350-C1A(C) · 350-C1A(B) · 400-C1B(C) · 400-C1B(B) · 450-C1B(C) · 450-C1B(B) · 500-C1B(C) · 500-C1B(B) · 550-C1B(C) · 550-C1B(B) · 600-C1B(C) · 600-C1B(B) · 650-C1B(C) · 650-C1B(B) · 700-C1B(C) · 700-C1B(B) · 200-C2 · 250-C2 · 300-C2 · 350-C2 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "NMX NTC-2017(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · 200-C1C · 250-C1C · 300-C1C · 350-C1C · 400-C1C · 450-C1C · 500-C1C · 550-C1C · 600-C1C · 650-C1C · 700-C1C · 750-C1C · 800-C1C · 200-C1B · 250-C1B · 300-C1B · 350-C1B · 400-C1B · 450-C1B · 500-C1B · 550-C1B · 600-C1B · 650-C1B · 700-C1B · 750-C1B · 800-C1B · 150-C2 · 200-C2 · 250-C2 · 300-C2 · 400-C2 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "CSA(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C25 · C30 · C35 · C40 · C45 · C50 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "BS(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C15 · C20 · C25 · C30 · C35 · C40 · C45 · C50 · C55 · C60 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE 為 ["EN04(RC)", "SS(RC)"] 之一時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C12/15 · C16/20 · C20/25 · C25/30 · C30/37 · C32/40 · C35/45 · C40/50 · C45/55 · C50/60 · C55/67 · C60/75 · C70/85 · C80/95 · C90/105 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "EN(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C12/15 · C16/20 · C20/25 · C25/30 · C30/37 · C35/45 · C40/50 · C45/55 · C50/60 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE 為 ["NTC08(RC)", "NTC12(RC)", "NTC18(RC)"] 之一時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C8/10 · C12/15 · C16/20 · C20/25 · C25/30 · C28/35 · C30/37 · C32/40 · C35/45 · C40/50 · C45/55 · C50/60 · C55/67 · C60/75 · C70/85 · C80/95 · C90/105 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "UNI(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · Rck10 · Rck15 · Rck20 · Rck25 · Rck30 · Rck35 · Rck40 · Rck45 · Rck50 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE 為 ["GOST-SP(RC)", "GOST-SNIP(RC)"] 之一時] 混凝土材料等級。CODE 不為 'None' 時必填。 · B20 · B22.5 · B25 · B27.5 · B30 · B35 · B40 · B45 · B50 · B55 · B60 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "JIS(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · Fc18 · Fc21 · Fc24 · Fc27 · Fc30 · Fc33 · Fc36 · Fc39 · Fc42 · Fc45 · Fc48 · Fc51 · Fc54 · Fc57 · Fc60 · Fc18(LT1) · Fc21(LT1) · Fc24(LT1) · Fc27(LT1) · Fc30(LT1) · Fc33(LT1) · Fc36(LT1) · Fc18(LT2) · Fc21(LT2) · Fc24(LT2) · Fc27(LT2) | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "JIS-Civil(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · Fc21 · Fc24 · Fc27 · Fc30 · Fc36 · Fc40 · Fc50 · Fc60 · Fc70 · Fc80 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "JTJ023-85(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C15 · C20 · C25 · C30 · C40 · C50 · C60 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE 為 ["Q/CR 9300-18(RC)", "TB10092-17(RC)"] 之一時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C25 · C30 · C35 · C40 · C45 · C50 · C55 · C60 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "GB 50917-13(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C30 · C35 · C40 · C45 · C50 · C55 · C60 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE 為 ["GB/T10(RC)", "GB(RC)", "JTG04(RC)"] 之一時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C15 · C20 · C25 · C30 · C35 · C40 · C45 · C50 · C55 · C60 · C65 · C70 · C75 · C80 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "GB-Civil(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · 15 · 20 · 25 · 30 · 40 · 50 · 60 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "JTG3362-18(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C25 · C30 · C35 · C40 · C45 · C50 · C55 · C60 · C65 · C70 · C75 · C80 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "TB05(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C20 · C25 · C30 · C35 · C40 · C45 · C50 · C55 · C60 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE 為 ["KS19(RC)", "KS01(RC)", "KS01-Civil(RC)"] 之一時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C15 · C18 · C21 · C24 · C27 · C30 · C35 · C40 · C45 · C49 · C50 · C55 · C60 · C65 · C70 · C75 · C80 · C85 · C90 · C95 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE 為 ["KS(RC)", "KS-Civil(RC)"] 之一時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C150 · C180 · C210 · C240 · C270 · C300 · C350 · C400 · C450 · C500 · C550 · C600 · C650 · C700 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "KSCE-LSD15(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C15 · C18 · C21 · C24 · C27 · C30 · C35 · C40 · C45 · C50 · C55 · C60 · C65 · C70 · C75 · C80 · C85 · C90 · C95 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "SNI(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · fc17 · fc21 · fc25 · fc30 · fc35 · fc40 · fc45 · fc50 · fc55 · fc60 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE 為 ["TIS(RC)", "TIS(MKS)(RC)"] 之一時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C150 · C180 · C210 · C240 · C250 · C280 · C300 · C320 · C350 · C380 · C400 · C450 · C500 · C550 · C600 · C650 · C700 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "IRC(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · M15 · M20 · M25 · M30 · M35 · M40 · M45 · M50 · M55 · M60 · M65 · M70 · M75 · M80 · M85 · M90 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "IRS(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · M20 · M25 · M30 · M35 · M40 · M45 · M50 · M55 · M60 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "IS(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · M10 · M15 · M20 · M25 · M30 · M35 · M40 · M45 · M50 · M55 · M60 · M65 · M70 · M75 · M80 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "CNS560-18(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C210 · C245 · C280 · C315 · C350 · C420 · C490 · C560 · C700 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE 為 ["CNS560(RC)", "CNS(RC)"] 之一時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C210 · C245 · C280 · C315 · C350 · C420 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "AS17(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C20 · C25 · C32 · C40 · C50 · C65 · C80 · C100 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "TMH7(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · Grade 20 · Grade 25 · Grade 30 · Grade 40 · Grade 50 · Grade 60 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "SP63.2018(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · B3.5 · B5 · B7.5 · B10 · B12.5 · B15 · B20 · B25 · B30 · B35 · B40 · B45 · B50 · B55 · B60 · B70 · B80 · B90 · B100 · B3.5A · B5A · B7.5A · B10A · B12.5A · B15A · B20A · B25A · B30A · B35A · B40A · B15B · B20B · B25B · B30B · B35B · B40B · B45B · B50B · B55B · B60B · LB2.5D800 · LB3.5D800 · LB5D800 · LB7.5D800 · LB2.5D1000 · LB3.5D1000 · LB5D1000 · LB7.5D1000 · LB10D1000 · LB12.5D1000 · LB2.5D1200 · LB3.5D1200 · LB5D1200 · LB7.5D1200 · LB10D1200 · LB12.5D1200 · LB15D1200 · LB2.5D1400 · LB3.5D1400 · LB5D1400 · LB7.5D1400 · LB10D1400 · LB12.5D1400 · LB15D1400 · LB20D1400 · LB25D1400 · LB30D1400 · LB3.5D1600 · LB5D1600 · LB7.5D1600 · LB10D1600 · LB12.5D1600 · LB15D1600 · LB20D1600 · LB25D1600 · LB30D1600 · LB35D1600 · LB5D1800 · LB7.5D1800 · LB10D1800 · LB12.5D1800 · LB15D1800 · LB20D1800 · LB25D1800 · LB30D1800 · LB35D1800 · LB40D1800 · LB7.5D2000 · LB10D2000 · LB12.5D2000 · LB15D2000 · LB20D2000 · LB25D2000 · LB30D2000 · LB35D2000 · LB40D2000 · CB1.5D500 · CB1.5D600 · CB2D600 · CB2.5D600 · CB1.5D700 · CB2D700 · CB2.5D700 · CB3.5D700 · CB2.5D800 · CB3.5D800 · CB5D800 · CB3.5D900 · CB5D900 · CB7.5D900 · CB5D1000 · CB7.5D1000 · CB10D1000 · CB7.5D1100 · CB10D1100 · CB12.5D1100 · CB15D1100 · CB10D1200 · CB12.5D1200 · CB15D1200 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "TS(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C16 · C18 · C20 · C25 · C30 · C35 · C40 · C45 · C50 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "NBR 6118(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C20BD · C20GG · C20LS · C20SS · C25BD · C25GG · C25LS · C25SS · C30BD · C30GG · C30LS · C30SS · C35BD · C35GG · C35LS · C35SS · C40BD · C40GG · C40LS · C40SS · C45BD · C45GG · C45LS · C45SS · C50BD · C50GG · C50LS · C50SS · C55BD · C55GG · C55LS · C55SS · C60BD · C60GG · C60LS · C60SS · C65BD · C65GG · C65LS · C65SS · C70BD · C70GG · C70LS · C70SS · C75BD · C75GG · C75LS · C75SS · C80BD · C80GG · C80LS · C80SS · C85BD · C85GG · C85LS · C85SS · C90BD · C90GG · C90LS · C90SS | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "TCVN2018(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · B3.5 · B5 · B7.5 · B10 · B12.5 · B15 · B20 · B25 · B30 · B35 · B40 · B45 · B50 · B55 · B60 · B70 · B80 · B90 · B100 | `"GRADE"` | string | - | **Required** |
| 4.3 | └ [CODE = "CSA-S6-25(RC)" 時] 混凝土材料等級。CODE 不為 'None' 時必填。 · C30 · C35 · C40 · C45 · C50 · C55 · C60 · C65 · C70 · C75 · C80 · C85 | `"GRADE"` | string | - | **Required** |
| 4.4 | └ [CODE = "None" 時] 規定抗壓強度 (f'c)。CODE 為 'None' 時需由使用者輸入。CODE 為設計規範時，可根據所選 CODE 和 GRADE 自動填入該值。 | `"COMP_STRENGTH"` | number | - | **Required** |
| 4.5 | └ [CODE = "None" 時] 輕質混凝土係數選項。 | `"LIGHT_WEIGHT_FACTOR"` | boolean | - | Optional |
| 4.6 | └ [LIGHT_WEIGHT_FACTOR = true 時] 輕質混凝土係數值。LIGHT_WEIGHT_FACTOR 為 true 時必填。 · 範圍: 0.75~1 | `"FACTOR_VALUE"` | number | 1 | **Required** |
| 5 | 橋面板鋼筋選擇 | `"SLAB_REBAR_PROP"` | object | - | **Required** |
| 5.1 | └ 鋼筋設計規範。CODE 為 'None' 時，不選擇 GRADE_MAIN_REBAR 和 GRADE_SUB_REBAR，而是直接輸入自定義鋼筋名稱、Fy 和 Fys。 · None: "None" · ASTM19(RC): "ASTM19(RC)" · ASTM(RC): "ASTM(RC)" · U.S.C(US)(RC): "U.S.C(US)(RC)" · U.S.C(SI)(RC): "U.S.C(SI)(RC)" · NMX2023(RC): "NMX2023(RC)" · NMX2023(MKS)(RC): "NMX2023(MKS)(RC)" · NMX NTC-2017(RC): "NMX NTC-2017(RC)" · CSA(RC): "CSA(RC)" · BS(RC): "BS(RC)" · EN04(RC): "EN04(RC)" · EN(RC): "EN(RC)" · NTC08(RC): "NTC08(RC)" · NTC12(RC): "NTC12(RC)" · NTC18(RC): "NTC18(RC)" · UNI(RC): "UNI(RC)" · SS(RC): "SS(RC)" · GOST-SP(RC): "GOST-SP(RC)" · GOST-SNIP(RC): "GOST-SNIP(RC)" · JIS(RC): "JIS(RC)" · JIS-Civil(RC): "JIS-Civil(RC)" · JTJ023-85(RC): "JTJ023-85(RC)" · Q/CR 9300-18(RC): "Q/CR 9300-18(RC)" · GB 50917-13(RC): "GB 50917-13(RC)" · GB/T10(RC): "GB/T10(RC)" · GB(RC): "GB(RC)" · GB-Civil(RC): "GB-Civil(RC)" · TB10092-17(RC): "TB10092-17(RC)" · JTG3362-18(RC): "JTG3362-18(RC)" · JTG04(RC): "JTG04(RC)" · TB05(RC): "TB05(RC)" · KS19(RC): "KS19(RC)" · KS01(RC): "KS01(RC)" · KS(RC): "KS(RC)" · KSCE-LSD15(RC): "KSCE-LSD15(RC)" · KS01-Civil(RC): "KS01-Civil(RC)" · KS-Civil(RC): "KS-Civil(RC)" · PNS49(RC): "PNS49(RC)" · SNI(RC): "SNI(RC)" · TIS(RC): "TIS(RC)" · TIS(MKS)(RC): "TIS(MKS)(RC)" · IRC(RC): "IRC(RC)" · IRS(RC): "IRS(RC)" · IS(RC): "IS(RC)" · CNS560-18(RC): "CNS560-18(RC)" · CNS560(RC): "CNS560(RC)" · CNS(RC): "CNS(RC)" · AS17(RC): "AS17(RC)" · TMH7(RC): "TMH7(RC)" · SP63.2018(RC): "SP63.2018(RC)" · TS(RC): "TS(RC)" · NBR 6118(RC): "NBR 6118(RC)" · TCVN2018(RC): "TCVN2018(RC)" · CSA-S6-25(RC): "CSA-S6-25(RC)" | `"CODE"` | string | - | **Required** |
| 5.2 | └ [CODE = "ASTM19(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · Grade 40 · Grade 60 · Grade 80 · Grade 100 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "ASTM19(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Grade 40 · Grade 60 · Grade 80 · Grade 100 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "ASTM(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · Grade 40 · Grade 50 · Grade 60 · Grade 75 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "ASTM(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Grade 40 · Grade 50 · Grade 60 · Grade 75 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "U.S.C(US)(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · Grade 40 · Grade 60 · Grade 75 · Grade 80 · Grade 100 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "U.S.C(US)(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Grade 40 · Grade 60 · Grade 75 · Grade 80 · Grade 100 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "U.S.C(SI)(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · Grade 280 · Grade 420 · Grade 520 · Grade 550 · Grade 690 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "U.S.C(SI)(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Grade 280 · Grade 420 · Grade 520 · Grade 550 · Grade 690 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE 為 ["NMX2023(RC)", "NMX2023(MKS)(RC)", "NMX NTC-2017(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · Grade 42 · Grade 56 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE 為 ["NMX2023(RC)", "NMX2023(MKS)(RC)", "NMX NTC-2017(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Grade 42 · Grade 56 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "CSA(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · 300R · 400R · 500R · 400W · 500W | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "CSA(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · 300R · 400R · 500R · 400W · 500W | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "BS(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · S250 · S460 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "BS(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · S250 · S460 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE 為 ["EN04(RC)", "SS(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · Class A · Class B · Class C | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE 為 ["EN04(RC)", "SS(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Class A · Class B · Class C | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "EN(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · S220 · S250 · S300 · S400 · S460 · S500 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "EN(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · S220 · S250 · S300 · S400 · S460 · S500 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE 為 ["NTC08(RC)", "NTC12(RC)", "NTC18(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · B450C | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE 為 ["NTC08(RC)", "NTC12(RC)", "NTC18(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · B450C | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "UNI(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · FeB22k · FeB32k · FeB38k · FeB44k · B450C | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "UNI(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · FeB22k · FeB32k · FeB38k · FeB44k · B450C | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "GOST-SP(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · A240 · A300 · A400 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "GOST-SP(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · A240 · A300 · A400 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "GOST-SNIP(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · A-I · A-II · A-III | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "GOST-SNIP(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · A-I · A-II · A-III | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "JIS(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · SR235 · SR295 · SD295A · SD295B · SD345 · SD390 · SD490 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "JIS(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SR235 · SR295 · SD295A · SD295B · SD345 · SD390 · SD490 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "JIS-Civil(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · SR235 · SD295A · SD295B · SD345 · SD390 · SD490 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "JIS-Civil(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SR235 · SD295A · SD295B · SD345 · SD390 · SD490 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE 為 ["JTJ023-85(RC)", "GB-Civil(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · Grade 1 · Grade 2 · Grade 3 · 5 Hao | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE 為 ["JTJ023-85(RC)", "GB-Civil(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Grade 1 · Grade 2 · Grade 3 · 5 Hao | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE 為 ["Q/CR 9300-18(RC)", "TB10092-17(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRB500 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE 為 ["Q/CR 9300-18(RC)", "TB10092-17(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRB500 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "GB 50917-13(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRBF400 · RRB400 · HRB500 · HRBF500 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "GB 50917-13(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRBF400 · RRB400 · HRB500 · HRBF500 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "GB/T10(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRBF400 · RRB400 · HRB500 · HRBF500 · RRB500 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "GB/T10(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRBF400 · RRB400 · HRB500 · HRBF500 · RRB500 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "GB(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · HPB235 · HRB335 · HRB400 · RRB400 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "GB(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · HPB235 · HRB335 · HRB400 · RRB400 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "JTG3362-18(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRBF400 · RRB400 · HRB500 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "JTG3362-18(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · HPB300 · HRB400 · HRBF400 · RRB400 · HRB500 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "JTG04(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · R235 · HRB335 · HRB400 · KL400 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "JTG04(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · R235 · HRB335 · HRB400 · KL400 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "TB05(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · Q235 · HRB335 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "TB05(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Q235 · HRB335 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "KS19(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · SD300 · SD400 · SD500 · SD600 · SD700 · SD400S · SD500S · SD600S | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "KS19(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SD300 · SD400 · SD500 · SD600 · SD700 · SD400S · SD500S · SD600S | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE 為 ["KS01(RC)", "KSCE-LSD15(RC)", "KS01-Civil(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · SD240 · SD300 · SD350 · SD400 · SD500 · SD600 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE 為 ["KS01(RC)", "KSCE-LSD15(RC)", "KS01-Civil(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SD240 · SD300 · SD350 · SD400 · SD500 · SD600 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE 為 ["KS(RC)", "KS-Civil(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · SD24 · SD30 · SD35 · SD40 · SD50 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE 為 ["KS(RC)", "KS-Civil(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SD24 · SD30 · SD35 · SD40 · SD50 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "PNS49(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · 230R · 280R · 420R · 520R · 550R | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "PNS49(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · 230R · 280R · 420R · 520R · 550R | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "SNI(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · BjTP 280 · BjTS 280 · BjTS 420A · BjTS 420B · BjTS 520 · BjTS 550 · BjTS 700 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "SNI(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · BjTP 280 · BjTS 280 · BjTS 420A · BjTS 420B · BjTS 520 · BjTS 550 · BjTS 700 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE 為 ["TIS(RC)", "TIS(MKS)(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · SR24 · SD30 · SD40 · SD50 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE 為 ["TIS(RC)", "TIS(MKS)(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SR24 · SD30 · SD40 · SD50 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE 為 ["IRC(RC)", "IRS(RC)"] 之一時] 主筋等級。CODE 不為 'None' 時必填。 · Fe415 · Fe500 · Fe550 · Fe600 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE 為 ["IRC(RC)", "IRS(RC)"] 之一時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Fe415 · Fe500 · Fe550 · Fe600 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "IS(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · Fe240 · Fe250 · Fe415 · Fe500 · Fe550 · Fe600 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "IS(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Fe240 · Fe250 · Fe415 · Fe500 · Fe550 · Fe600 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "CNS560-18(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · SD280 · SD280W · SD420 · SD420W · SD490W · SD550W · SD690 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "CNS560-18(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SD280 · SD280W · SD420 · SD420W · SD490W · SD550W · SD690 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "CNS560(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · SR240 · SR300 · SD280 · SD280W · SD420 · SD420W · SD490 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "CNS560(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SR240 · SR300 · SD280 · SD280W · SD420 · SD420W · SD490 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "CNS(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · SD24 · SD28 · SD30 · SD35 · SD42 · SD42W · SD50 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "CNS(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · SD24 · SD28 · SD30 · SD35 · SD42 · SD42W · SD50 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "AS17(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · D500L · D500N · D500E · D500LP · D600N | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "AS17(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · D500L · D500N · D500E · D500LP · D600N | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "TMH7(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · Type A · Type B · Type C | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "TMH7(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · Type A · Type B · Type C | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "SP63.2018(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · A240 · A240_sw · A400 · A400_sw · A500 · A500_sw · A600 · A800 · A1000 · B500 · B500_sw · BP500 · BP1200 · BP1300 · BP1400 · BP1500 · BP1600 · K1400 · K1450 · K1500 · K1550 · K1650 · K1750 · K1850 · K1900 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "SP63.2018(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · A240 · A240_sw · A400 · A400_sw · A500 · A500_sw · A600 · A800 · A1000 · B500 · B500_sw · BP500 · BP1200 · BP1300 · BP1400 · BP1500 · BP1600 · K1400 · K1450 · K1500 · K1550 · K1650 · K1750 · K1850 · K1900 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "TS(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · B420C · B520C | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "TS(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · B420C · B520C | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "NBR 6118(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · CA25 · CA50 · CA60 | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "NBR 6118(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · CA25 · CA50 · CA60 | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "TCVN2018(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · CB300-V · CB400-V · CB500-V · CB600-V | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "TCVN2018(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · CB300-V · CB400-V · CB500-V · CB600-V | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.2 | └ [CODE = "CSA-S6-25(RC)" 時] 主筋等級。CODE 不為 'None' 時必填。 · 400W · 500W · 600W | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 5.3 | └ [CODE = "CSA-S6-25(RC)" 時] 次要鋼筋等級。CODE 不為 'None' 時必填。 · 400W · 500W · 600W | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 5.4 | └ [CODE = "None" 時] 使用者自訂的主筋名稱。CODE 為 'None' 時必填。 | `"NAME_MAIN_REBAR"` | string | - | **Required** |
| 5.5 | └ [CODE = "None" 時] 使用者自訂的次要鋼筋名稱。CODE 為 'None' 時必填。 | `"NAME_SUB_REBAR"` | string | - | **Required** |
| 5.6 | └ [CODE = "None" 時] 主筋降伏強度。CODE 為 'None' 時可由使用者輸入。 · 最小值: 0 | `"Fy"` | number | - | **Required** |
| 5.7 | └ [CODE = "None" 時] 次要鋼筋降伏強度。CODE 為 'None' 時可由使用者輸入。 · 最小值: 0 | `"Fys"` | number | - | **Required** |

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
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "GIRDER_MATL_PROP": {
              "type": "object",
              "description": "Girder Material Type",
              "required": [
                "CODE"
              ],
              "additionalProperties": false,
              "properties": {
                "CODE": {
                  "type": "string",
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
                  "minLength": 1
                },
                "GRADE": {
                  "type": "string"
                },
                "COMP_STRENGTH": {
                  "type": "number"
                },
                "LIGHT_WEIGHT_FACTOR": {
                  "type": "boolean",
                  "description": "Light Weight Concrete Factor option."
                },
                "FACTOR_VALUE": {
                  "type": "number",
                  "description": "Light Weight Factor value. Required when LIGHT_WEIGHT_FACTOR is true.",
                  "minimum": 0.75,
                  "maximum": 1,
                  "visibleWhen": {
                    "LIGHT_WEIGHT_FACTOR": true
                  }
                }
              }
            },
            "GIRDER_REBAR_PROP": {
              "type": "object",
              "description": "Girder Rebar Selection",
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
              "default": false,
              "description": "Write the slab material (SLAB_MATL_PROP and SLAB_REBAR_PROP). Used only when the model has a composite PSC section; then both slab objects are required. If false or omitted, the stored slab data is kept"
            },
            "SLAB_MATL_PROP": {
              "type": "object",
              "description": "Slab Material Type",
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
                  "description": "Light Weight Factor value. Required when LIGHT_WEIGHT_FACTOR is true.",
                  "minimum": 0.75,
                  "maximum": 1,
                  "default": 1,
                  "visibleWhen": {
                    "LIGHT_WEIGHT_FACTOR": true
                  }
                }
              }
            },
            "SLAB_REBAR_PROP": {
              "type": "object",
              "description": "Slab Rebar Selection",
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

### 附屬 Schema — Concrete Material（混凝土材料）

**原文** [英文 58043328695705](https://support.midasuser.com/hc/en-us/articles/58043328695705)

用于 `GIRDER_MATL_PROP` 和 `SLAB_MATL_PROP` 的官方材料設置附屬 Schema。

> ⚠️ 附屬文章的 Input URI 僅顯示 `{base url} +`。

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件映射，每個鍵是字符串標識符。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 規範 · None: "None" · ASTM19(RC): "ASTM19(RC)" · ASTM(RC): "ASTM(RC)" · U.S.C(US)(RC): "U.S.C(US)(RC)" · U.S.C(SI)(RC): "U.S.C(SI)(RC)" · NMX2023(RC): "NMX2023(RC)" · NMX2023(MKS)(RC): "NMX2023(MKS)(RC)" · NMX NTC-2017(RC): "NMX NTC-2017(RC)" · CSA(RC): "CSA(RC)" · BS(RC): "BS(RC)" · EN04(RC): "EN04(RC)" · EN(RC): "EN(RC)" · NTC08(RC): "NTC08(RC)" · NTC12(RC): "NTC12(RC)" · NTC18(RC): "NTC18(RC)" · UNI(RC): "UNI(RC)" · SS(RC): "SS(RC)" · GOST-SP(RC): "GOST-SP(RC)" · GOST-SNIP(RC): "GOST-SNIP(RC)" · JIS(RC): "JIS(RC)" · JIS-Civil(RC): "JIS-Civil(RC)" · JTJ023-85(RC): "JTJ023-85(RC)" · Q/CR 9300-18(RC): "Q/CR 9300-18(RC)" · GB 50917-13(RC): "GB 50917-13(RC)" · GB/T10(RC): "GB/T10(RC)" · GB(RC): "GB(RC)" · GB-Civil(RC): "GB-Civil(RC)" · TB10092-17(RC): "TB10092-17(RC)" · JTG3362-18(RC): "JTG3362-18(RC)" · JTG04(RC): "JTG04(RC)" · TB05(RC): "TB05(RC)" · KS19(RC): "KS19(RC)" · KS01(RC): "KS01(RC)" · KS(RC): "KS(RC)" · KSCE-LSD15(RC): "KSCE-LSD15(RC)" · KS01-Civil(RC): "KS01-Civil(RC)" · KS-Civil(RC): "KS-Civil(RC)" · PNS49(RC): "PNS49(RC)" · SNI(RC): "SNI(RC)" · TIS(RC): "TIS(RC)" · TIS(MKS)(RC): "TIS(MKS)(RC)" · IRC(RC): "IRC(RC)" · IRS(RC): "IRS(RC)" · IS(RC): "IS(RC)" · CNS560-18(RC): "CNS560-18(RC)" · CNS560(RC): "CNS560(RC)" · CNS(RC): "CNS(RC)" · AS17(RC): "AS17(RC)" · TMH7(RC): "TMH7(RC)" · SP63.2018(RC): "SP63.2018(RC)" · TS(RC): "TS(RC)" · NBR 6118(RC): "NBR 6118(RC)" | `"CODE"` | string | - | **Required** |
| 2 | [一般] 輕質混凝土係數 | `"LIGHT_WEIGHT_FACTOR"` | boolean | - | Optional |
| 3 | ["LIGHT_WEIGHT_FACTOR" 為 true 時] 輕質混凝土係數值 約束: · 取值範圍: >= 0.75, <= 1 | `"FACTOR_VALUE"` | number | 1 | **Required** |
| 4 | ["CODE" 為 None 時] 名稱 約束: · 長度: 最小 1 | `"NAME"` | string | - | **Required** |
| 5 | ["CODE" 為 None 時] 規定抗壓強度 (fc\|fck) | `"COMP_STRENGTH"` | number | - | **Required** |
| 6 | ["CODE" 為 ASTM19(RC) 時] 等級 · Grade C2500: "Grade C2500" · Grade C3000: "Grade C3000" · Grade C3500: "Grade C3500" · Grade C4000: "Grade C4000" · Grade C4500: "Grade C4500" · Grade C5000: "Grade C5000" · Grade C6000: "Grade C6000" · Grade C7000: "Grade C7000" · Grade C8000: "Grade C8000" · Grade C9000: "Grade C9000" · Grade C10000: "Grade C10000" | `"GRADE"` | string | - | **Required** |
| 7 | ["CODE" 為 ASTM(RC) 時] 等級 · Grade C2500: "Grade C2500" · Grade C3000: "Grade C3000" · Grade C3500: "Grade C3500" · Grade C4000: "Grade C4000" · Grade C4500: "Grade C4500" · Grade C5000: "Grade C5000" · Grade C6000: "Grade C6000" · Grade C7000: "Grade C7000" · Grade C8000: "Grade C8000" · Grade C9000: "Grade C9000" · Grade C10000: "Grade C10000" | `"GRADE"` | string | - | **Required** |
| 8 | ["CODE" 為 U.S.C(US)(RC) 時] 等級 · Grade C2500: "Grade C2500" · Grade C3000: "Grade C3000" · Grade C3500: "Grade C3500" · Grade C4000: "Grade C4000" · Grade C4500: "Grade C4500" · Grade C5000: "Grade C5000" · Grade C6000: "Grade C6000" · Grade C7000: "Grade C7000" · Grade C8000: "Grade C8000" · Grade C9000: "Grade C9000" · Grade C10000: "Grade C10000" | `"GRADE"` | string | - | **Required** |
| 9 | ["CODE" 為 U.S.C(SI)(RC) 時] 等級 · Grade C18: "Grade C18" · Grade C21: "Grade C21" · Grade C25: "Grade C25" · Grade C28: "Grade C28" · Grade C32: "Grade C32" · Grade C35: "Grade C35" · Grade C42: "Grade C42" · Grade C49: "Grade C49" · Grade C56: "Grade C56" · Grade C63: "Grade C63" · Grade C69: "Grade C69" | `"GRADE"` | string | - | **Required** |
| 10 | ["CODE" 為 NMX2023(RC) 時] 等級 · 250-C1A(C): "250-C1A(C)" · 250-C1A(B): "250-C1A(B)" · 300-C1A(C): "300-C1A(C)" · 300-C1A(B): "300-C1A(B)" · 350-C1A(C): "350-C1A(C)" · 350-C1A(B): "350-C1A(B)" · 400-C1B(C): "400-C1B(C)" · 400-C1B(B): "400-C1B(B)" · 450-C1B(C): "450-C1B(C)" · 450-C1B(B): "450-C1B(B)" · 500-C1B(C): "500-C1B(C)" · 500-C1B(B): "500-C1B(B)" · 550-C1B(C): "550-C1B(C)" · 550-C1B(B): "550-C1B(B)" · 600-C1B(C): "600-C1B(C)" · 600-C1B(B): "600-C1B(B)" · 650-C1B(C): "650-C1B(C)" · 650-C1B(B): "650-C1B(B)" · 700-C1B(C): "700-C1B(C)" · 700-C1B(B): "700-C1B(B)" · 200-C2: "200-C2" · 250-C2: "250-C2" · 300-C2: "300-C2" · 350-C2: "350-C2" | `"GRADE"` | string | - | **Required** |
| 11 | ["CODE" 為 NMX2023(MKS)(RC) 時] 等級 · 250-C1A(C): "250-C1A(C)" · 250-C1A(B): "250-C1A(B)" · 300-C1A(C): "300-C1A(C)" · 300-C1A(B): "300-C1A(B)" · 350-C1A(C): "350-C1A(C)" · 350-C1A(B): "350-C1A(B)" · 400-C1B(C): "400-C1B(C)" · 400-C1B(B): "400-C1B(B)" · 450-C1B(C): "450-C1B(C)" · 450-C1B(B): "450-C1B(B)" · 500-C1B(C): "500-C1B(C)" · 500-C1B(B): "500-C1B(B)" · 550-C1B(C): "550-C1B(C)" · 550-C1B(B): "550-C1B(B)" · 600-C1B(C): "600-C1B(C)" · 600-C1B(B): "600-C1B(B)" · 650-C1B(C): "650-C1B(C)" · 650-C1B(B): "650-C1B(B)" · 700-C1B(C): "700-C1B(C)" · 700-C1B(B): "700-C1B(B)" · 200-C2: "200-C2" · 250-C2: "250-C2" · 300-C2: "300-C2" · 350-C2: "350-C2" | `"GRADE"` | string | - | **Required** |
| 12 | ["CODE" 為 NMX NTC-2017(RC) 時] 等級 · 200-C1C: "200-C1C" · 250-C1C: "250-C1C" · 300-C1C: "300-C1C" · 350-C1C: "350-C1C" · 400-C1C: "400-C1C" · 450-C1C: "450-C1C" · 500-C1C: "500-C1C" · 550-C1C: "550-C1C" · 600-C1C: "600-C1C" · 650-C1C: "650-C1C" · 700-C1C: "700-C1C" · 750-C1C: "750-C1C" · 800-C1C: "800-C1C" · 200-C1B: "200-C1B" · 250-C1B: "250-C1B" · 300-C1B: "300-C1B" · 350-C1B: "350-C1B" · 400-C1B: "400-C1B" · 450-C1B: "450-C1B" · 500-C1B: "500-C1B" · 550-C1B: "550-C1B" · 600-C1B: "600-C1B" · 650-C1B: "650-C1B" · 700-C1B: "700-C1B" · 750-C1B: "750-C1B" · 800-C1B: "800-C1B" · 150-C2: "150-C2" · 200-C2: "200-C2" · 250-C2: "250-C2" · 300-C2: "300-C2" · 400-C2: "400-C2" | `"GRADE"` | string | - | **Required** |
| 13 | ["CODE" 為 CSA(RC) 時] 等級 · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" | `"GRADE"` | string | - | **Required** |
| 14 | ["CODE" 為 BS(RC) 時] 等級 · C15: "C15" · C20: "C20" · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 15 | ["CODE" 為 EN04(RC) 時] 等級 · C12/15: "C12/15" · C16/20: "C16/20" · C20/25: "C20/25" · C25/30: "C25/30" · C30/37: "C30/37" · C32/40: "C32/40" · C35/45: "C35/45" · C40/50: "C40/50" · C45/55: "C45/55" · C50/60: "C50/60" · C55/67: "C55/67" · C60/75: "C60/75" · C70/85: "C70/85" · C80/95: "C80/95" · C90/105: "C90/105" | `"GRADE"` | string | - | **Required** |
| 16 | ["CODE" 為 EN(RC) 時] 等級 · C12/15: "C12/15" · C16/20: "C16/20" · C20/25: "C20/25" · C25/30: "C25/30" · C30/37: "C30/37" · C35/45: "C35/45" · C40/50: "C40/50" · C45/55: "C45/55" · C50/60: "C50/60" | `"GRADE"` | string | - | **Required** |
| 17 | ["CODE" 為 NTC08(RC) 時] 等級 · C8/10: "C8/10" · C12/15: "C12/15" · C16/20: "C16/20" · C20/25: "C20/25" · C25/30: "C25/30" · C28/35: "C28/35" · C30/37: "C30/37" · C32/40: "C32/40" · C35/45: "C35/45" · C40/50: "C40/50" · C45/55: "C45/55" · C50/60: "C50/60" · C55/67: "C55/67" · C60/75: "C60/75" · C70/85: "C70/85" · C80/95: "C80/95" · C90/105: "C90/105" | `"GRADE"` | string | - | **Required** |
| 18 | ["CODE" 為 NTC12(RC) 時] 等級 · C8/10: "C8/10" · C12/15: "C12/15" · C16/20: "C16/20" · C20/25: "C20/25" · C25/30: "C25/30" · C28/35: "C28/35" · C30/37: "C30/37" · C32/40: "C32/40" · C35/45: "C35/45" · C40/50: "C40/50" · C45/55: "C45/55" · C50/60: "C50/60" · C55/67: "C55/67" · C60/75: "C60/75" · C70/85: "C70/85" · C80/95: "C80/95" · C90/105: "C90/105" | `"GRADE"` | string | - | **Required** |
| 19 | ["CODE" 為 NTC18(RC) 時] 等級 · C8/10: "C8/10" · C12/15: "C12/15" · C16/20: "C16/20" · C20/25: "C20/25" · C25/30: "C25/30" · C28/35: "C28/35" · C30/37: "C30/37" · C32/40: "C32/40" · C35/45: "C35/45" · C40/50: "C40/50" · C45/55: "C45/55" · C50/60: "C50/60" · C55/67: "C55/67" · C60/75: "C60/75" · C70/85: "C70/85" · C80/95: "C80/95" · C90/105: "C90/105" | `"GRADE"` | string | - | **Required** |
| 20 | ["CODE" 為 UNI(RC) 時] 等級 · Rck10: "Rck10" · Rck15: "Rck15" · Rck20: "Rck20" · Rck25: "Rck25" · Rck30: "Rck30" · Rck35: "Rck35" · Rck40: "Rck40" · Rck45: "Rck45" · Rck50: "Rck50" | `"GRADE"` | string | - | **Required** |
| 21 | ["CODE" 為 SS(RC) 時] 等級 · C12/15: "C12/15" · C16/20: "C16/20" · C20/25: "C20/25" · C25/30: "C25/30" · C30/37: "C30/37" · C32/40: "C32/40" · C35/45: "C35/45" · C40/50: "C40/50" · C45/55: "C45/55" · C50/60: "C50/60" · C55/67: "C55/67" · C60/75: "C60/75" · C70/85: "C70/85" · C80/95: "C80/95" · C90/105: "C90/105" | `"GRADE"` | string | - | **Required** |
| 22 | ["CODE" 為 GOST-SP(RC) 時] 等級 · B20: "B20" · B22.5: "B22.5" · B25: "B25" · B27.5: "B27.5" · B30: "B30" · B35: "B35" · B40: "B40" · B45: "B45" · B50: "B50" · B55: "B55" · B60: "B60" | `"GRADE"` | string | - | **Required** |
| 23 | ["CODE" 為 GOST-SNIP(RC) 時] 等級 · B20: "B20" · B22.5: "B22.5" · B25: "B25" · B27.5: "B27.5" · B30: "B30" · B35: "B35" · B40: "B40" · B45: "B45" · B50: "B50" · B55: "B55" · B60: "B60" | `"GRADE"` | string | - | **Required** |
| 24 | ["CODE" 為 JIS(RC) 時] 等級 · Fc18: "Fc18" · Fc21: "Fc21" · Fc24: "Fc24" · Fc27: "Fc27" · Fc30: "Fc30" · Fc33: "Fc33" · Fc36: "Fc36" · Fc39: "Fc39" · Fc42: "Fc42" · Fc45: "Fc45" · Fc48: "Fc48" · Fc51: "Fc51" · Fc54: "Fc54" · Fc57: "Fc57" · Fc60: "Fc60" · Fc18(LT1): "Fc18(LT1)" · Fc21(LT1): "Fc21(LT1)" · Fc24(LT1): "Fc24(LT1)" · Fc27(LT1): "Fc27(LT1)" · Fc30(LT1): "Fc30(LT1)" · Fc33(LT1): "Fc33(LT1)" · Fc36(LT1): "Fc36(LT1)" · Fc18(LT2): "Fc18(LT2)" · Fc21(LT2): "Fc21(LT2)" · Fc24(LT2): "Fc24(LT2)" · Fc27(LT2): "Fc27(LT2)" | `"GRADE"` | string | - | **Required** |
| 25 | ["CODE" 為 JIS-Civil(RC) 時] 等級 · Fc21: "Fc21" · Fc24: "Fc24" · Fc27: "Fc27" · Fc30: "Fc30" · Fc36: "Fc36" · Fc40: "Fc40" · Fc50: "Fc50" · Fc60: "Fc60" · Fc70: "Fc70" · Fc80: "Fc80" | `"GRADE"` | string | - | **Required** |
| 26 | ["CODE" 為 JTJ023-85(RC) 時] 等級 · C15: "C15" · C20: "C20" · C25: "C25" · C30: "C30" · C40: "C40" · C50: "C50" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 27 | ["CODE" 為 Q/CR 9300-18(RC) 時] 等級 · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 28 | ["CODE" 為 GB 50917-13(RC) 時] 等級 · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 29 | ["CODE" 為 GB/T10(RC) 時] 等級 · C15: "C15" · C20: "C20" · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" | `"GRADE"` | string | - | **Required** |
| 30 | ["CODE" 為 GB(RC) 時] 等級 · C15: "C15" · C20: "C20" · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" | `"GRADE"` | string | - | **Required** |
| 31 | ["CODE" 為 GB-Civil(RC) 時] 等級 · 15: "15" · 20: "20" · 25: "25" · 30: "30" · 40: "40" · 50: "50" · 60: "60" | `"GRADE"` | string | - | **Required** |
| 32 | ["CODE" 為 TB10092-17(RC) 時] 等級 · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 33 | ["CODE" 為 JTG3362-18(RC) 時] 等級 · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" | `"GRADE"` | string | - | **Required** |
| 34 | ["CODE" 為 JTG04(RC) 時] 等級 · C15: "C15" · C20: "C20" · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" | `"GRADE"` | string | - | **Required** |
| 35 | ["CODE" 為 TB05(RC) 時] 等級 · C20: "C20" · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" | `"GRADE"` | string | - | **Required** |
| 36 | ["CODE" 為 KS19(RC) 時] 等級 · C15: "C15" · C18: "C18" · C21: "C21" · C24: "C24" · C27: "C27" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C49: "C49" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" · C85: "C85" · C90: "C90" · C95: "C95" | `"GRADE"` | string | - | **Required** |
| 37 | ["CODE" 為 KS01(RC) 時] 等級 · C15: "C15" · C18: "C18" · C21: "C21" · C24: "C24" · C27: "C27" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C49: "C49" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" · C85: "C85" · C90: "C90" · C95: "C95" | `"GRADE"` | string | - | **Required** |
| 38 | ["CODE" 為 KS(RC) 時] 等級 · C150: "C150" · C180: "C180" · C210: "C210" · C240: "C240" · C270: "C270" · C300: "C300" · C350: "C350" · C400: "C400" · C450: "C450" · C500: "C500" · C550: "C550" · C600: "C600" · C650: "C650" · C700: "C700" | `"GRADE"` | string | - | **Required** |
| 39 | ["CODE" 為 KSCE-LSD15(RC) 時] 等級 · C15: "C15" · C18: "C18" · C21: "C21" · C24: "C24" · C27: "C27" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" · C85: "C85" · C90: "C90" · C95: "C95" | `"GRADE"` | string | - | **Required** |
| 40 | ["CODE" 為 KS01-Civil(RC) 時] 等級 · C15: "C15" · C18: "C18" · C21: "C21" · C24: "C24" · C27: "C27" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C49: "C49" · C50: "C50" · C55: "C55" · C60: "C60" · C65: "C65" · C70: "C70" · C75: "C75" · C80: "C80" · C85: "C85" · C90: "C90" · C95: "C95" | `"GRADE"` | string | - | **Required** |
| 41 | ["CODE" 為 KS-Civil(RC) 時] 等級 · C150: "C150" · C180: "C180" · C210: "C210" · C240: "C240" · C270: "C270" · C300: "C300" · C350: "C350" · C400: "C400" · C450: "C450" · C500: "C500" · C550: "C550" · C600: "C600" · C650: "C650" · C700: "C700" | `"GRADE"` | string | - | **Required** |
| 42 | ["CODE" 為 PNS49(RC) 時] 等級 · Grade C18: "Grade C18" · Grade C21: "Grade C21" · Grade C25: "Grade C25" · Grade C28: "Grade C28" · Grade C32: "Grade C32" · Grade C35: "Grade C35" · Grade C42: "Grade C42" · Grade C49: "Grade C49" · Grade C56: "Grade C56" · Grade C63: "Grade C63" · Grade C69: "Grade C69" | `"GRADE"` | string | - | **Required** |
| 43 | ["CODE" 為 SNI(RC) 時] 等級 · fc17: "fc17" · fc21: "fc21" · fc25: "fc25" · fc30: "fc30" · fc35: "fc35" · fc40: "fc40" · fc45: "fc45" · fc50: "fc50" · fc55: "fc55" · fc60: "fc60" | `"GRADE"` | string | - | **Required** |
| 44 | ["CODE" 為 TIS(RC) 時] 等級 · C150: "C150" · C180: "C180" · C210: "C210" · C240: "C240" · C250: "C250" · C280: "C280" · C300: "C300" · C320: "C320" · C350: "C350" · C380: "C380" · C400: "C400" · C450: "C450" · C500: "C500" · C550: "C550" · C600: "C600" · C650: "C650" · C700: "C700" | `"GRADE"` | string | - | **Required** |
| 45 | ["CODE" 為 TIS(MKS)(RC) 時] 等級 · C150: "C150" · C180: "C180" · C210: "C210" · C240: "C240" · C250: "C250" · C280: "C280" · C300: "C300" · C320: "C320" · C350: "C350" · C380: "C380" · C400: "C400" · C450: "C450" · C500: "C500" · C550: "C550" · C600: "C600" · C650: "C650" · C700: "C700" | `"GRADE"` | string | - | **Required** |
| 46 | ["CODE" 為 IRC(RC) 時] 等級 · M15: "M15" · M20: "M20" · M25: "M25" · M30: "M30" · M35: "M35" · M40: "M40" · M45: "M45" · M50: "M50" · M55: "M55" · M60: "M60" · M65: "M65" · M70: "M70" · M75: "M75" · M80: "M80" · M85: "M85" · M90: "M90" | `"GRADE"` | string | - | **Required** |
| 47 | ["CODE" 為 IRS(RC) 時] 等級 · M20: "M20" · M25: "M25" · M30: "M30" · M35: "M35" · M40: "M40" · M45: "M45" · M50: "M50" · M55: "M55" · M60: "M60" | `"GRADE"` | string | - | **Required** |
| 48 | ["CODE" 為 IS(RC) 時] 等級 · M10: "M10" · M15: "M15" · M20: "M20" · M25: "M25" · M30: "M30" · M35: "M35" · M40: "M40" · M45: "M45" · M50: "M50" · M55: "M55" · M60: "M60" · M65: "M65" · M70: "M70" · M75: "M75" · M80: "M80" | `"GRADE"` | string | - | **Required** |
| 49 | ["CODE" 為 CNS560-18(RC) 時] 等級 · C210: "C210" · C245: "C245" · C280: "C280" · C315: "C315" · C350: "C350" · C420: "C420" · C490: "C490" · C560: "C560" · C700: "C700" | `"GRADE"` | string | - | **Required** |
| 50 | ["CODE" 為 CNS560(RC) 時] 等級 · C210: "C210" · C245: "C245" · C280: "C280" · C315: "C315" · C350: "C350" · C420: "C420" | `"GRADE"` | string | - | **Required** |
| 51 | ["CODE" 為 CNS(RC) 時] 等級 · C210: "C210" · C245: "C245" · C280: "C280" · C315: "C315" · C350: "C350" · C420: "C420" | `"GRADE"` | string | - | **Required** |
| 52 | ["CODE" 為 AS17(RC) 時] 等級 · C20: "C20" · C25: "C25" · C32: "C32" · C40: "C40" · C50: "C50" · C65: "C65" · C80: "C80" · C100: "C100" | `"GRADE"` | string | - | **Required** |
| 53 | ["CODE" 為 TMH7(RC) 時] 等級 · Grade 20: "Grade 20" · Grade 25: "Grade 25" · Grade 30: "Grade 30" · Grade 40: "Grade 40" · Grade 50: "Grade 50" · Grade 60: "Grade 60" | `"GRADE"` | string | - | **Required** |
| 54 | ["CODE" 為 SP63.2018(RC) 時] 等級 · B3.5: "B3.5" · B5: "B5" · B7.5: "B7.5" · B10: "B10" · B12.5: "B12.5" · B15: "B15" · B20: "B20" · B25: "B25" · B30: "B30" · B35: "B35" · B40: "B40" · B45: "B45" · B50: "B50" · B55: "B55" · B60: "B60" · B70: "B70" · B80: "B80" · B90: "B90" · B100: "B100" · B3.5A: "B3.5A" · B5A: "B5A" · B7.5A: "B7.5A" · B10A: "B10A" · B12.5A: "B12.5A" · B15A: "B15A" · B20A: "B20A" · B25A: "B25A" · B30A: "B30A" · B35A: "B35A" · B40A: "B40A" · B15B: "B15B" · B20B: "B20B" · B25B: "B25B" · B30B: "B30B" · B35B: "B35B" · B40B: "B40B" · B45B: "B45B" · B50B: "B50B" · B55B: "B55B" · B60B: "B60B" · LB2.5D800: "LB2.5D800" · LB3.5D800: "LB3.5D800" · LB5D800: "LB5D800" · LB7.5D800: "LB7.5D800" · LB2.5D1000: "LB2.5D1000" · LB3.5D1000: "LB3.5D1000" · LB5D1000: "LB5D1000" · LB7.5D1000: "LB7.5D1000" · LB10D1000: "LB10D1000" · LB12.5D1000: "LB12.5D1000" · LB2.5D1200: "LB2.5D1200" · LB3.5D1200: "LB3.5D1200" · LB5D1200: "LB5D1200" · LB7.5D1200: "LB7.5D1200" · LB10D1200: "LB10D1200" · LB12.5D1200: "LB12.5D1200" · LB15D1200: "LB15D1200" · LB2.5D1400: "LB2.5D1400" · LB3.5D1400: "LB3.5D1400" · LB5D1400: "LB5D1400" · LB7.5D1400: "LB7.5D1400" · LB10D1400: "LB10D1400" · LB12.5D1400: "LB12.5D1400" · LB15D1400: "LB15D1400" · LB20D1400: "LB20D1400" · LB25D1400: "LB25D1400" · LB30D1400: "LB30D1400" · LB3.5D1600: "LB3.5D1600" · LB5D1600: "LB5D1600" · LB7.5D1600: "LB7.5D1600" · LB10D1600: "LB10D1600" · LB12.5D1600: "LB12.5D1600" · LB15D1600: "LB15D1600" · LB20D1600: "LB20D1600" · LB25D1600: "LB25D1600" · LB30D1600: "LB30D1600" · LB35D1600: "LB35D1600" · LB5D1800: "LB5D1800" · LB7.5D1800: "LB7.5D1800" · LB10D1800: "LB10D1800" · LB12.5D1800: "LB12.5D1800" · LB15D1800: "LB15D1800" · LB20D1800: "LB20D1800" · LB25D1800: "LB25D1800" · LB30D1800: "LB30D1800" · LB35D1800: "LB35D1800" · LB40D1800: "LB40D1800" · LB7.5D2000: "LB7.5D2000" · LB10D2000: "LB10D2000" · LB12.5D2000: "LB12.5D2000" · LB15D2000: "LB15D2000" · LB20D2000: "LB20D2000" · LB25D2000: "LB25D2000" · LB30D2000: "LB30D2000" · LB35D2000: "LB35D2000" · LB40D2000: "LB40D2000" · CB1.5D500: "CB1.5D500" · CB1.5D600: "CB1.5D600" · CB2D600: "CB2D600" · CB2.5D600: "CB2.5D600" · CB1.5D700: "CB1.5D700" · CB2D700: "CB2D700" · CB2.5D700: "CB2.5D700" · CB3.5D700: "CB3.5D700" · CB2.5D800: "CB2.5D800" · CB3.5D800: "CB3.5D800" · CB5D800: "CB5D800" · CB3.5D900: "CB3.5D900" · CB5D900: "CB5D900" · CB7.5D900: "CB7.5D900" · CB5D1000: "CB5D1000" · CB7.5D1000: "CB7.5D1000" · CB10D1000: "CB10D1000" · CB7.5D1100: "CB7.5D1100" · CB10D1100: "CB10D1100" · CB12.5D1100: "CB12.5D1100" · CB15D1100: "CB15D1100" · CB10D1200: "CB10D1200" · CB12.5D1200: "CB12.5D1200" · CB15D1200: "CB15D1200" | `"GRADE"` | string | - | **Required** |
| 55 | ["CODE" 為 TS(RC) 時] 等級 · C16: "C16" · C18: "C18" · C20: "C20" · C25: "C25" · C30: "C30" · C35: "C35" · C40: "C40" · C45: "C45" · C50: "C50" | `"GRADE"` | string | - | **Required** |
| 56 | ["CODE" 為 NBR 6118(RC) 時] 等級 · C20BD: "C20BD" · C20GG: "C20GG" · C20LS: "C20LS" · C20SS: "C20SS" · C25BD: "C25BD" · C25GG: "C25GG" · C25LS: "C25LS" · C25SS: "C25SS" · C30BD: "C30BD" · C30GG: "C30GG" · C30LS: "C30LS" · C30SS: "C30SS" · C35BD: "C35BD" · C35GG: "C35GG" · C35LS: "C35LS" · C35SS: "C35SS" · C40BD: "C40BD" · C40GG: "C40GG" · C40LS: "C40LS" · C40SS: "C40SS" · C45BD: "C45BD" · C45GG: "C45GG" · C45LS: "C45LS" · C45SS: "C45SS" · C50BD: "C50BD" · C50GG: "C50GG" · C50LS: "C50LS" · C50SS: "C50SS" · C55BD: "C55BD" · C55GG: "C55GG" · C55LS: "C55LS" · C55SS: "C55SS" · C60BD: "C60BD" · C60GG: "C60GG" · C60LS: "C60LS" · C60SS: "C60SS" · C65BD: "C65BD" · C65GG: "C65GG" · C65LS: "C65LS" · C65SS: "C65SS" · C70BD: "C70BD" · C70GG: "C70GG" · C70LS: "C70LS" · C70SS: "C70SS" · C75BD: "C75BD" · C75GG: "C75GG" · C75LS: "C75LS" · C75SS: "C75SS" · C80BD: "C80BD" · C80GG: "C80GG" · C80LS: "C80LS" · C80SS: "C80SS" · C85BD: "C85BD" · C85GG: "C85GG" · C85LS: "C85LS" · C85SS: "C85SS" · C90BD: "C90BD" · C90GG: "C90GG" · C90LS: "C90LS" · C90SS: "C90SS" | `"GRADE"` | string | - | **Required** |

**JSON Schema**

```json
{
  "title": "Concrete Material",
  "description": "Detailed schema for concrete material settings used by GIRDER_MATL_PROP and SLAB_MATL_PROP in Modify Material.",
  "type": "object",
  "required": [
    "CODE"
  ],
  "additionalProperties": false,
  "properties": {
    "CODE": {
      "type": "string",
      "description": "Concrete design code. If CODE is 'None', enter a custom material NAME instead of selecting GRADE.",
      "oneOf": [
        {
          "const": "None",
          "title": "None"
        },
        {
          "const": "ASTM19(RC)",
          "title": "ASTM19(RC)"
        },
        {
          "const": "ASTM(RC)",
          "title": "ASTM(RC)"
        },
        {
          "const": "U.S.C(US)(RC)",
          "title": "U.S.C(US)(RC)"
        },
        {
          "const": "U.S.C(SI)(RC)",
          "title": "U.S.C(SI)(RC)"
        },
        {
          "const": "NMX2023(RC)",
          "title": "NMX2023(RC)"
        },
        {
          "const": "NMX2023(MKS)(RC)",
          "title": "NMX2023(MKS)(RC)"
        },
        {
          "const": "NMX NTC-2017(RC)",
          "title": "NMX NTC-2017(RC)"
        },
        {
          "const": "CSA(RC)",
          "title": "CSA(RC)"
        },
        {
          "const": "BS(RC)",
          "title": "BS(RC)"
        },
        {
          "const": "EN04(RC)",
          "title": "EN04(RC)"
        },
        {
          "const": "EN(RC)",
          "title": "EN(RC)"
        },
        {
          "const": "NTC08(RC)",
          "title": "NTC08(RC)"
        },
        {
          "const": "NTC12(RC)",
          "title": "NTC12(RC)"
        },
        {
          "const": "NTC18(RC)",
          "title": "NTC18(RC)"
        },
        {
          "const": "UNI(RC)",
          "title": "UNI(RC)"
        },
        {
          "const": "SS(RC)",
          "title": "SS(RC)"
        },
        {
          "const": "GOST-SP(RC)",
          "title": "GOST-SP(RC)"
        },
        {
          "const": "GOST-SNIP(RC)",
          "title": "GOST-SNIP(RC)"
        },
        {
          "const": "JIS(RC)",
          "title": "JIS(RC)"
        },
        {
          "const": "JIS-Civil(RC)",
          "title": "JIS-Civil(RC)"
        },
        {
          "const": "JTJ023-85(RC)",
          "title": "JTJ023-85(RC)"
        },
        {
          "const": "Q/CR 9300-18(RC)",
          "title": "Q/CR 9300-18(RC)"
        },
        {
          "const": "GB 50917-13(RC)",
          "title": "GB 50917-13(RC)"
        },
        {
          "const": "GB/T10(RC)",
          "title": "GB/T10(RC)"
        },
        {
          "const": "GB(RC)",
          "title": "GB(RC)"
        },
        {
          "const": "GB-Civil(RC)",
          "title": "GB-Civil(RC)"
        },
        {
          "const": "TB10092-17(RC)",
          "title": "TB10092-17(RC)"
        },
        {
          "const": "JTG3362-18(RC)",
          "title": "JTG3362-18(RC)"
        },
        {
          "const": "JTG04(RC)",
          "title": "JTG04(RC)"
        },
        {
          "const": "TB05(RC)",
          "title": "TB05(RC)"
        },
        {
          "const": "KS19(RC)",
          "title": "KS19(RC)"
        },
        {
          "const": "KS01(RC)",
          "title": "KS01(RC)"
        },
        {
          "const": "KS(RC)",
          "title": "KS(RC)"
        },
        {
          "const": "KSCE-LSD15(RC)",
          "title": "KSCE-LSD15(RC)"
        },
        {
          "const": "KS01-Civil(RC)",
          "title": "KS01-Civil(RC)"
        },
        {
          "const": "KS-Civil(RC)",
          "title": "KS-Civil(RC)"
        },
        {
          "const": "PNS49(RC)",
          "title": "PNS49(RC)"
        },
        {
          "const": "SNI(RC)",
          "title": "SNI(RC)"
        },
        {
          "const": "TIS(RC)",
          "title": "TIS(RC)"
        },
        {
          "const": "TIS(MKS)(RC)",
          "title": "TIS(MKS)(RC)"
        },
        {
          "const": "IRC(RC)",
          "title": "IRC(RC)"
        },
        {
          "const": "IRS(RC)",
          "title": "IRS(RC)"
        },
        {
          "const": "IS(RC)",
          "title": "IS(RC)"
        },
        {
          "const": "CNS560-18(RC)",
          "title": "CNS560-18(RC)"
        },
        {
          "const": "CNS560(RC)",
          "title": "CNS560(RC)"
        },
        {
          "const": "CNS(RC)",
          "title": "CNS(RC)"
        },
        {
          "const": "AS17(RC)",
          "title": "AS17(RC)"
        },
        {
          "const": "TMH7(RC)",
          "title": "TMH7(RC)"
        },
        {
          "const": "SP63.2018(RC)",
          "title": "SP63.2018(RC)"
        },
        {
          "const": "TS(RC)",
          "title": "TS(RC)"
        },
        {
          "const": "NBR 6118(RC)",
          "title": "NBR 6118(RC)"
        }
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
      "default": 1,
      "visibleWhen": {
        "LIGHT_WEIGHT_FACTOR": true
      }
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
          "COMP_STRENGTH"
        ],
        "not": {
          "required": [
            "GRADE"
          ]
        }
      }
    },
    {
      "if": {
        "properties": {
          "LIGHT_WEIGHT_FACTOR": {
            "const": true
          }
        },
        "required": [
          "LIGHT_WEIGHT_FACTOR"
        ]
      },
      "then": {
        "required": [
          "FACTOR_VALUE"
        ]
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "ASTM19(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "Grade C2500",
              "Grade C3000",
              "Grade C3500",
              "Grade C4000",
              "Grade C4500",
              "Grade C5000",
              "Grade C6000",
              "Grade C7000",
              "Grade C8000",
              "Grade C9000",
              "Grade C10000"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "ASTM(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "Grade C2500",
              "Grade C3000",
              "Grade C3500",
              "Grade C4000",
              "Grade C4500",
              "Grade C5000",
              "Grade C6000",
              "Grade C7000",
              "Grade C8000",
              "Grade C9000",
              "Grade C10000"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "U.S.C(US)(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "Grade C2500",
              "Grade C3000",
              "Grade C3500",
              "Grade C4000",
              "Grade C4500",
              "Grade C5000",
              "Grade C6000",
              "Grade C7000",
              "Grade C8000",
              "Grade C9000",
              "Grade C10000"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "U.S.C(SI)(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "Grade C18",
              "Grade C21",
              "Grade C25",
              "Grade C28",
              "Grade C32",
              "Grade C35",
              "Grade C42",
              "Grade C49",
              "Grade C56",
              "Grade C63",
              "Grade C69"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "NMX2023(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "250-C1A(C)",
              "250-C1A(B)",
              "300-C1A(C)",
              "300-C1A(B)",
              "350-C1A(C)",
              "350-C1A(B)",
              "400-C1B(C)",
              "400-C1B(B)",
              "450-C1B(C)",
              "450-C1B(B)",
              "500-C1B(C)",
              "500-C1B(B)",
              "550-C1B(C)",
              "550-C1B(B)",
              "600-C1B(C)",
              "600-C1B(B)",
              "650-C1B(C)",
              "650-C1B(B)",
              "700-C1B(C)",
              "700-C1B(B)",
              "200-C2",
              "250-C2",
              "300-C2",
              "350-C2"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "NMX2023(MKS)(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "250-C1A(C)",
              "250-C1A(B)",
              "300-C1A(C)",
              "300-C1A(B)",
              "350-C1A(C)",
              "350-C1A(B)",
              "400-C1B(C)",
              "400-C1B(B)",
              "450-C1B(C)",
              "450-C1B(B)",
              "500-C1B(C)",
              "500-C1B(B)",
              "550-C1B(C)",
              "550-C1B(B)",
              "600-C1B(C)",
              "600-C1B(B)",
              "650-C1B(C)",
              "650-C1B(B)",
              "700-C1B(C)",
              "700-C1B(B)",
              "200-C2",
              "250-C2",
              "300-C2",
              "350-C2"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "NMX NTC-2017(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "200-C1C",
              "250-C1C",
              "300-C1C",
              "350-C1C",
              "400-C1C",
              "450-C1C",
              "500-C1C",
              "550-C1C",
              "600-C1C",
              "650-C1C",
              "700-C1C",
              "750-C1C",
              "800-C1C",
              "200-C1B",
              "250-C1B",
              "300-C1B",
              "350-C1B",
              "400-C1B",
              "450-C1B",
              "500-C1B",
              "550-C1B",
              "600-C1B",
              "650-C1B",
              "700-C1B",
              "750-C1B",
              "800-C1B",
              "150-C2",
              "200-C2",
              "250-C2",
              "300-C2",
              "400-C2"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "CSA(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C25",
              "C30",
              "C35",
              "C40",
              "C45",
              "C50"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "BS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C15",
              "C20",
              "C25",
              "C30",
              "C35",
              "C40",
              "C45",
              "C50",
              "C55",
              "C60"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "EN04(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C12/15",
              "C16/20",
              "C20/25",
              "C25/30",
              "C30/37",
              "C32/40",
              "C35/45",
              "C40/50",
              "C45/55",
              "C50/60",
              "C55/67",
              "C60/75",
              "C70/85",
              "C80/95",
              "C90/105"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "EN(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C12/15",
              "C16/20",
              "C20/25",
              "C25/30",
              "C30/37",
              "C35/45",
              "C40/50",
              "C45/55",
              "C50/60"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "NTC08(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C8/10",
              "C12/15",
              "C16/20",
              "C20/25",
              "C25/30",
              "C28/35",
              "C30/37",
              "C32/40",
              "C35/45",
              "C40/50",
              "C45/55",
              "C50/60",
              "C55/67",
              "C60/75",
              "C70/85",
              "C80/95",
              "C90/105"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "NTC12(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C8/10",
              "C12/15",
              "C16/20",
              "C20/25",
              "C25/30",
              "C28/35",
              "C30/37",
              "C32/40",
              "C35/45",
              "C40/50",
              "C45/55",
              "C50/60",
              "C55/67",
              "C60/75",
              "C70/85",
              "C80/95",
              "C90/105"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "NTC18(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C8/10",
              "C12/15",
              "C16/20",
              "C20/25",
              "C25/30",
              "C28/35",
              "C30/37",
              "C32/40",
              "C35/45",
              "C40/50",
              "C45/55",
              "C50/60",
              "C55/67",
              "C60/75",
              "C70/85",
              "C80/95",
              "C90/105"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "UNI(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "Rck10",
              "Rck15",
              "Rck20",
              "Rck25",
              "Rck30",
              "Rck35",
              "Rck40",
              "Rck45",
              "Rck50"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "SS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C12/15",
              "C16/20",
              "C20/25",
              "C25/30",
              "C30/37",
              "C32/40",
              "C35/45",
              "C40/50",
              "C45/55",
              "C50/60",
              "C55/67",
              "C60/75",
              "C70/85",
              "C80/95",
              "C90/105"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "GOST-SP(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "B20",
              "B22.5",
              "B25",
              "B27.5",
              "B30",
              "B35",
              "B40",
              "B45",
              "B50",
              "B55",
              "B60"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "GOST-SNIP(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "B20",
              "B22.5",
              "B25",
              "B27.5",
              "B30",
              "B35",
              "B40",
              "B45",
              "B50",
              "B55",
              "B60"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "JIS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "Fc18",
              "Fc21",
              "Fc24",
              "Fc27",
              "Fc30",
              "Fc33",
              "Fc36",
              "Fc39",
              "Fc42",
              "Fc45",
              "Fc48",
              "Fc51",
              "Fc54",
              "Fc57",
              "Fc60",
              "Fc18(LT1)",
              "Fc21(LT1)",
              "Fc24(LT1)",
              "Fc27(LT1)",
              "Fc30(LT1)",
              "Fc33(LT1)",
              "Fc36(LT1)",
              "Fc18(LT2)",
              "Fc21(LT2)",
              "Fc24(LT2)",
              "Fc27(LT2)"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "JIS-Civil(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "Fc21",
              "Fc24",
              "Fc27",
              "Fc30",
              "Fc36",
              "Fc40",
              "Fc50",
              "Fc60",
              "Fc70",
              "Fc80"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "JTJ023-85(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C15",
              "C20",
              "C25",
              "C30",
              "C40",
              "C50",
              "C60"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "Q/CR 9300-18(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C25",
              "C30",
              "C35",
              "C40",
              "C45",
              "C50",
              "C55",
              "C60"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "GB 50917-13(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C30",
              "C35",
              "C40",
              "C45",
              "C50",
              "C55",
              "C60"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "GB/T10(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C15",
              "C20",
              "C25",
              "C30",
              "C35",
              "C40",
              "C45",
              "C50",
              "C55",
              "C60",
              "C65",
              "C70",
              "C75",
              "C80"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "GB(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C15",
              "C20",
              "C25",
              "C30",
              "C35",
              "C40",
              "C45",
              "C50",
              "C55",
              "C60",
              "C65",
              "C70",
              "C75",
              "C80"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "GB-Civil(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "15",
              "20",
              "25",
              "30",
              "40",
              "50",
              "60"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "TB10092-17(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C25",
              "C30",
              "C35",
              "C40",
              "C45",
              "C50",
              "C55",
              "C60"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "JTG3362-18(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C25",
              "C30",
              "C35",
              "C40",
              "C45",
              "C50",
              "C55",
              "C60",
              "C65",
              "C70",
              "C75",
              "C80"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "JTG04(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C15",
              "C20",
              "C25",
              "C30",
              "C35",
              "C40",
              "C45",
              "C50",
              "C55",
              "C60",
              "C65",
              "C70",
              "C75",
              "C80"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "TB05(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C20",
              "C25",
              "C30",
              "C35",
              "C40",
              "C45",
              "C50",
              "C55",
              "C60"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "KS19(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C15",
              "C18",
              "C21",
              "C24",
              "C27",
              "C30",
              "C35",
              "C40",
              "C45",
              "C49",
              "C50",
              "C55",
              "C60",
              "C65",
              "C70",
              "C75",
              "C80",
              "C85",
              "C90",
              "C95"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "KS01(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C15",
              "C18",
              "C21",
              "C24",
              "C27",
              "C30",
              "C35",
              "C40",
              "C45",
              "C49",
              "C50",
              "C55",
              "C60",
              "C65",
              "C70",
              "C75",
              "C80",
              "C85",
              "C90",
              "C95"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "KS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C150",
              "C180",
              "C210",
              "C240",
              "C270",
              "C300",
              "C350",
              "C400",
              "C450",
              "C500",
              "C550",
              "C600",
              "C650",
              "C700"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "KSCE-LSD15(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C15",
              "C18",
              "C21",
              "C24",
              "C27",
              "C30",
              "C35",
              "C40",
              "C45",
              "C50",
              "C55",
              "C60",
              "C65",
              "C70",
              "C75",
              "C80",
              "C85",
              "C90",
              "C95"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "KS01-Civil(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C15",
              "C18",
              "C21",
              "C24",
              "C27",
              "C30",
              "C35",
              "C40",
              "C45",
              "C49",
              "C50",
              "C55",
              "C60",
              "C65",
              "C70",
              "C75",
              "C80",
              "C85",
              "C90",
              "C95"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "KS-Civil(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C150",
              "C180",
              "C210",
              "C240",
              "C270",
              "C300",
              "C350",
              "C400",
              "C450",
              "C500",
              "C550",
              "C600",
              "C650",
              "C700"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "PNS49(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "Grade C18",
              "Grade C21",
              "Grade C25",
              "Grade C28",
              "Grade C32",
              "Grade C35",
              "Grade C42",
              "Grade C49",
              "Grade C56",
              "Grade C63",
              "Grade C69"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "SNI(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "fc17",
              "fc21",
              "fc25",
              "fc30",
              "fc35",
              "fc40",
              "fc45",
              "fc50",
              "fc55",
              "fc60"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "TIS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C150",
              "C180",
              "C210",
              "C240",
              "C250",
              "C280",
              "C300",
              "C320",
              "C350",
              "C380",
              "C400",
              "C450",
              "C500",
              "C550",
              "C600",
              "C650",
              "C700"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "TIS(MKS)(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C150",
              "C180",
              "C210",
              "C240",
              "C250",
              "C280",
              "C300",
              "C320",
              "C350",
              "C380",
              "C400",
              "C450",
              "C500",
              "C550",
              "C600",
              "C650",
              "C700"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "IRC(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "M15",
              "M20",
              "M25",
              "M30",
              "M35",
              "M40",
              "M45",
              "M50",
              "M55",
              "M60",
              "M65",
              "M70",
              "M75",
              "M80",
              "M85",
              "M90"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "IRS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "M20",
              "M25",
              "M30",
              "M35",
              "M40",
              "M45",
              "M50",
              "M55",
              "M60"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "IS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "M10",
              "M15",
              "M20",
              "M25",
              "M30",
              "M35",
              "M40",
              "M45",
              "M50",
              "M55",
              "M60",
              "M65",
              "M70",
              "M75",
              "M80"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "CNS560-18(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C210",
              "C245",
              "C280",
              "C315",
              "C350",
              "C420",
              "C490",
              "C560",
              "C700"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "CNS560(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C210",
              "C245",
              "C280",
              "C315",
              "C350",
              "C420"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "CNS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C210",
              "C245",
              "C280",
              "C315",
              "C350",
              "C420"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "AS17(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C20",
              "C25",
              "C32",
              "C40",
              "C50",
              "C65",
              "C80",
              "C100"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "TMH7(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "Grade 20",
              "Grade 25",
              "Grade 30",
              "Grade 40",
              "Grade 50",
              "Grade 60"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "SP63.2018(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "B3.5",
              "B5",
              "B7.5",
              "B10",
              "B12.5",
              "B15",
              "B20",
              "B25",
              "B30",
              "B35",
              "B40",
              "B45",
              "B50",
              "B55",
              "B60",
              "B70",
              "B80",
              "B90",
              "B100",
              "B3.5A",
              "B5A",
              "B7.5A",
              "B10A",
              "B12.5A",
              "B15A",
              "B20A",
              "B25A",
              "B30A",
              "B35A",
              "B40A",
              "B15B",
              "B20B",
              "B25B",
              "B30B",
              "B35B",
              "B40B",
              "B45B",
              "B50B",
              "B55B",
              "B60B",
              "LB2.5D800",
              "LB3.5D800",
              "LB5D800",
              "LB7.5D800",
              "LB2.5D1000",
              "LB3.5D1000",
              "LB5D1000",
              "LB7.5D1000",
              "LB10D1000",
              "LB12.5D1000",
              "LB2.5D1200",
              "LB3.5D1200",
              "LB5D1200",
              "LB7.5D1200",
              "LB10D1200",
              "LB12.5D1200",
              "LB15D1200",
              "LB2.5D1400",
              "LB3.5D1400",
              "LB5D1400",
              "LB7.5D1400",
              "LB10D1400",
              "LB12.5D1400",
              "LB15D1400",
              "LB20D1400",
              "LB25D1400",
              "LB30D1400",
              "LB3.5D1600",
              "LB5D1600",
              "LB7.5D1600",
              "LB10D1600",
              "LB12.5D1600",
              "LB15D1600",
              "LB20D1600",
              "LB25D1600",
              "LB30D1600",
              "LB35D1600",
              "LB5D1800",
              "LB7.5D1800",
              "LB10D1800",
              "LB12.5D1800",
              "LB15D1800",
              "LB20D1800",
              "LB25D1800",
              "LB30D1800",
              "LB35D1800",
              "LB40D1800",
              "LB7.5D2000",
              "LB10D2000",
              "LB12.5D2000",
              "LB15D2000",
              "LB20D2000",
              "LB25D2000",
              "LB30D2000",
              "LB35D2000",
              "LB40D2000",
              "CB1.5D500",
              "CB1.5D600",
              "CB2D600",
              "CB2.5D600",
              "CB1.5D700",
              "CB2D700",
              "CB2.5D700",
              "CB3.5D700",
              "CB2.5D800",
              "CB3.5D800",
              "CB5D800",
              "CB3.5D900",
              "CB5D900",
              "CB7.5D900",
              "CB5D1000",
              "CB7.5D1000",
              "CB10D1000",
              "CB7.5D1100",
              "CB10D1100",
              "CB12.5D1100",
              "CB15D1100",
              "CB10D1200",
              "CB12.5D1200",
              "CB15D1200"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "TS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C16",
              "C18",
              "C20",
              "C25",
              "C30",
              "C35",
              "C40",
              "C45",
              "C50"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "NBR 6118(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE"
        ],
        "not": {
          "required": [
            "NAME"
          ]
        },
        "properties": {
          "GRADE": {
            "type": "string",
            "enum": [
              "C20BD",
              "C20GG",
              "C20LS",
              "C20SS",
              "C25BD",
              "C25GG",
              "C25LS",
              "C25SS",
              "C30BD",
              "C30GG",
              "C30LS",
              "C30SS",
              "C35BD",
              "C35GG",
              "C35LS",
              "C35SS",
              "C40BD",
              "C40GG",
              "C40LS",
              "C40SS",
              "C45BD",
              "C45GG",
              "C45LS",
              "C45SS",
              "C50BD",
              "C50GG",
              "C50LS",
              "C50SS",
              "C55BD",
              "C55GG",
              "C55LS",
              "C55SS",
              "C60BD",
              "C60GG",
              "C60LS",
              "C60SS",
              "C65BD",
              "C65GG",
              "C65LS",
              "C65SS",
              "C70BD",
              "C70GG",
              "C70LS",
              "C70SS",
              "C75BD",
              "C75GG",
              "C75LS",
              "C75SS",
              "C80BD",
              "C80GG",
              "C80LS",
              "C80SS",
              "C85BD",
              "C85GG",
              "C85LS",
              "C85SS",
              "C90BD",
              "C90GG",
              "C90LS",
              "C90SS"
            ]
          }
        }
      }
    }
  ]
}
```

### 附屬 Schema — Rebar Material（鋼筋材料）

**原文** [英文 58043403493785](https://support.midasuser.com/hc/en-us/articles/58043403493785)

用于 `GIRDER_REBAR_PROP` 和 `SLAB_REBAR_PROP` 的官方材料設置附屬 Schema。

> ⚠️ 附屬文章的 Input URI 僅顯示 `{base url} +`。

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件映射，每個鍵是字符串標識符。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 規範 · None: "None" · ASTM19(RC): "ASTM19(RC)" · ASTM(RC): "ASTM(RC)" · U.S.C(US)(RC): "U.S.C(US)(RC)" · U.S.C(SI)(RC): "U.S.C(SI)(RC)" · NMX2023(RC): "NMX2023(RC)" · NMX2023(MKS)(RC): "NMX2023(MKS)(RC)" · NMX NTC-2017(RC): "NMX NTC-2017(RC)" · CSA(RC): "CSA(RC)" · BS(RC): "BS(RC)" · EN04(RC): "EN04(RC)" · EN(RC): "EN(RC)" · NTC08(RC): "NTC08(RC)" · NTC12(RC): "NTC12(RC)" · NTC18(RC): "NTC18(RC)" · UNI(RC): "UNI(RC)" · SS(RC): "SS(RC)" · GOST-SP(RC): "GOST-SP(RC)" · GOST-SNIP(RC): "GOST-SNIP(RC)" · JIS(RC): "JIS(RC)" · JIS-Civil(RC): "JIS-Civil(RC)" · JTJ023-85(RC): "JTJ023-85(RC)" · Q/CR 9300-18(RC): "Q/CR 9300-18(RC)" · GB 50917-13(RC): "GB 50917-13(RC)" · GB/T10(RC): "GB/T10(RC)" · GB(RC): "GB(RC)" · GB-Civil(RC): "GB-Civil(RC)" · TB10092-17(RC): "TB10092-17(RC)" · JTG3362-18(RC): "JTG3362-18(RC)" · JTG04(RC): "JTG04(RC)" · TB05(RC): "TB05(RC)" · KS19(RC): "KS19(RC)" · KS01(RC): "KS01(RC)" · KS(RC): "KS(RC)" · KSCE-LSD15(RC): "KSCE-LSD15(RC)" · KS01-Civil(RC): "KS01-Civil(RC)" · KS-Civil(RC): "KS-Civil(RC)" · PNS49(RC): "PNS49(RC)" · SNI(RC): "SNI(RC)" · TIS(RC): "TIS(RC)" · TIS(MKS)(RC): "TIS(MKS)(RC)" · IRC(RC): "IRC(RC)" · IRS(RC): "IRS(RC)" · IS(RC): "IS(RC)" · CNS560-18(RC): "CNS560-18(RC)" · CNS560(RC): "CNS560(RC)" · CNS(RC): "CNS(RC)" · AS17(RC): "AS17(RC)" · TMH7(RC): "TMH7(RC)" · SP63.2018(RC): "SP63.2018(RC)" · TS(RC): "TS(RC)" · NBR 6118(RC): "NBR 6118(RC)" | `"CODE"` | string | - | **Required** |
| 2 | ["CODE" 為 None 時] 主筋名稱 約束: · 長度: 最小 1 | `"NAME_MAIN_REBAR"` | string | - | **Required** |
| 3 | ["CODE" 為 None 時] 次要鋼筋名稱 約束: · 長度: 最小 1 | `"NAME_SUB_REBAR"` | string | - | **Required** |
| 4 | ["CODE" 為 None 時] Fy 約束: · 取值範圍: >= 0 | `"Fy"` | number | - | **Required** |
| 5 | ["CODE" 為 None 時] Fys 約束: · 取值範圍: >= 0 | `"Fys"` | number | - | **Required** |
| 6 | ["CODE" 為 ASTM19(RC) 時] 主筋等級 · Grade 40: "Grade 40" · Grade 60: "Grade 60" · Grade 80: "Grade 80" · Grade 100: "Grade 100" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 7 | ["CODE" 為 ASTM19(RC) 時] 次要鋼筋等級 · Grade 40: "Grade 40" · Grade 60: "Grade 60" · Grade 80: "Grade 80" · Grade 100: "Grade 100" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 8 | ["CODE" 為 ASTM(RC) 時] 主筋等級 · Grade 40: "Grade 40" · Grade 50: "Grade 50" · Grade 60: "Grade 60" · Grade 75: "Grade 75" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 9 | ["CODE" 為 ASTM(RC) 時] 次要鋼筋等級 · Grade 40: "Grade 40" · Grade 50: "Grade 50" · Grade 60: "Grade 60" · Grade 75: "Grade 75" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 10 | ["CODE" 為 U.S.C(US)(RC) 時] 主筋等級 · Grade 40: "Grade 40" · Grade 60: "Grade 60" · Grade 75: "Grade 75" · Grade 80: "Grade 80" · Grade 100: "Grade 100" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 11 | ["CODE" 為 U.S.C(US)(RC) 時] 次要鋼筋等級 · Grade 40: "Grade 40" · Grade 60: "Grade 60" · Grade 75: "Grade 75" · Grade 80: "Grade 80" · Grade 100: "Grade 100" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 12 | ["CODE" 為 U.S.C(SI)(RC) 時] 主筋等級 · Grade 280: "Grade 280" · Grade 420: "Grade 420" · Grade 520: "Grade 520" · Grade 550: "Grade 550" · Grade 690: "Grade 690" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 13 | ["CODE" 為 U.S.C(SI)(RC) 時] 次要鋼筋等級 · Grade 280: "Grade 280" · Grade 420: "Grade 420" · Grade 520: "Grade 520" · Grade 550: "Grade 550" · Grade 690: "Grade 690" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 14 | ["CODE" 為 NMX2023(RC) 時] 主筋等級 · Grade 42: "Grade 42" · Grade 56: "Grade 56" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 15 | ["CODE" 為 NMX2023(RC) 時] 次要鋼筋等級 · Grade 42: "Grade 42" · Grade 56: "Grade 56" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 16 | ["CODE" 為 NMX2023(MKS)(RC) 時] 主筋等級 · Grade 42: "Grade 42" · Grade 56: "Grade 56" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 17 | ["CODE" 為 NMX2023(MKS)(RC) 時] 次要鋼筋等級 · Grade 42: "Grade 42" · Grade 56: "Grade 56" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 18 | ["CODE" 為 NMX NTC-2017(RC) 時] 主筋等級 · Grade 42: "Grade 42" · Grade 56: "Grade 56" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 19 | ["CODE" 為 NMX NTC-2017(RC) 時] 次要鋼筋等級 · Grade 42: "Grade 42" · Grade 56: "Grade 56" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 20 | [當 "CODE" 為 CSA(RC) 時] 主筋等級 · 300R: "300R" · 400R: "400R" · 500R: "500R" · 400W: "400W" · 500W: "500W" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 21 | [當 "CODE" 為 CSA(RC) 時] 次要鋼筋等級 · 300R: "300R" · 400R: "400R" · 500R: "500R" · 400W: "400W" · 500W: "500W" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 22 | [當 "CODE" 為 BS(RC) 時] 主筋等級 · S250: "S250" · S460: "S460" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 23 | [當 "CODE" 為 BS(RC) 時] 次要鋼筋等級 · S250: "S250" · S460: "S460" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 24 | [當 "CODE" 為 EN04(RC) 時] 主筋等級 · Class A: "Class A" · Class B: "Class B" · Class C: "Class C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 25 | [當 "CODE" 為 EN04(RC) 時] 次要鋼筋等級 · Class A: "Class A" · Class B: "Class B" · Class C: "Class C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 26 | [當 "CODE" 為 EN(RC) 時] 主筋等級 · S220: "S220" · S250: "S250" · S300: "S300" · S400: "S400" · S460: "S460" · S500: "S500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 27 | [當 "CODE" 為 EN(RC) 時] 次要鋼筋等級 · S220: "S220" · S250: "S250" · S300: "S300" · S400: "S400" · S460: "S460" · S500: "S500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 28 | [當 "CODE" 為 NTC08(RC) 時] 主筋等級 · B450C: "B450C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 29 | [當 "CODE" 為 NTC08(RC) 時] 次要鋼筋等級 · B450C: "B450C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 30 | [當 "CODE" 為 NTC12(RC) 時] 主筋等級 · B450C: "B450C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 31 | [當 "CODE" 為 NTC12(RC) 時] 次要鋼筋等級 · B450C: "B450C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 32 | [當 "CODE" 為 NTC18(RC) 時] 主筋等級 · B450C: "B450C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 33 | [當 "CODE" 為 NTC18(RC) 時] 次要鋼筋等級 · B450C: "B450C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 34 | [當 "CODE" 為 UNI(RC) 時] 主筋等級 · FeB22k: "FeB22k" · FeB32k: "FeB32k" · FeB38k: "FeB38k" · FeB44k: "FeB44k" · B450C: "B450C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 35 | [當 "CODE" 為 UNI(RC) 時] 次要鋼筋等級 · FeB22k: "FeB22k" · FeB32k: "FeB32k" · FeB38k: "FeB38k" · FeB44k: "FeB44k" · B450C: "B450C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 36 | [當 "CODE" 為 SS(RC) 時] 主筋等級 · Class A: "Class A" · Class B: "Class B" · Class C: "Class C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 37 | [當 "CODE" 為 SS(RC) 時] 次要鋼筋等級 · Class A: "Class A" · Class B: "Class B" · Class C: "Class C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 38 | [當 "CODE" 為 GOST-SP(RC) 時] 主筋等級 · A240: "A240" · A300: "A300" · A400: "A400" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 39 | [當 "CODE" 為 GOST-SP(RC) 時] 次要鋼筋等級 · A240: "A240" · A300: "A300" · A400: "A400" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 40 | [當 "CODE" 為 GOST-SNIP(RC) 時] 主筋等級 · A-I: "A-I" · A-II: "A-II" · A-III: "A-III" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 41 | [當 "CODE" 為 GOST-SNIP(RC) 時] 次要鋼筋等級 · A-I: "A-I" · A-II: "A-II" · A-III: "A-III" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 42 | [當 "CODE" 為 JIS(RC) 時] 主筋等級 · SR235: "SR235" · SR295: "SR295" · SD295A: "SD295A" · SD295B: "SD295B" · SD345: "SD345" · SD390: "SD390" · SD490: "SD490" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 43 | [當 "CODE" 為 JIS(RC) 時] 次要鋼筋等級 · SR235: "SR235" · SR295: "SR295" · SD295A: "SD295A" · SD295B: "SD295B" · SD345: "SD345" · SD390: "SD390" · SD490: "SD490" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 44 | [當 "CODE" 為 JIS-Civil(RC) 時] 主筋等級 · SR235: "SR235" · SD295A: "SD295A" · SD295B: "SD295B" · SD345: "SD345" · SD390: "SD390" · SD490: "SD490" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 45 | [當 "CODE" 為 JIS-Civil(RC) 時] 次要鋼筋等級 · SR235: "SR235" · SD295A: "SD295A" · SD295B: "SD295B" · SD345: "SD345" · SD390: "SD390" · SD490: "SD490" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 46 | [當 "CODE" 為 JTJ023-85(RC) 時] 主筋等級 · Grade 1: "Grade 1" · Grade 2: "Grade 2" · Grade 3: "Grade 3" · 5 Hao: "5 Hao" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 47 | [當 "CODE" 為 JTJ023-85(RC) 時] 次要鋼筋等級 · Grade 1: "Grade 1" · Grade 2: "Grade 2" · Grade 3: "Grade 3" · 5 Hao: "5 Hao" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 48 | [當 "CODE" 為 Q/CR 9300-18(RC) 時] 主筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRB500: "HRB500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 49 | [當 "CODE" 為 Q/CR 9300-18(RC) 時] 次要鋼筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRB500: "HRB500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 50 | [當 "CODE" 為 GB 50917-13(RC) 時] 主筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" · HRBF500: "HRBF500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 51 | [當 "CODE" 為 GB 50917-13(RC) 時] 次要鋼筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" · HRBF500: "HRBF500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 52 | [當 "CODE" 為 GB/T10(RC) 時] 主筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" · HRBF500: "HRBF500" · RRB500: "RRB500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 53 | [當 "CODE" 為 GB/T10(RC) 時] 次要鋼筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" · HRBF500: "HRBF500" · RRB500: "RRB500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 54 | [當 "CODE" 為 GB(RC) 時] 主筋等級 · HPB235: "HPB235" · HRB335: "HRB335" · HRB400: "HRB400" · RRB400: "RRB400" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 55 | [當 "CODE" 為 GB(RC) 時] 次要鋼筋等級 · HPB235: "HPB235" · HRB335: "HRB335" · HRB400: "HRB400" · RRB400: "RRB400" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 56 | [當 "CODE" 為 GB-Civil(RC) 時] 主筋等級 · Grade 1: "Grade 1" · Grade 2: "Grade 2" · Grade 3: "Grade 3" · 5 Hao: "5 Hao" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 57 | [當 "CODE" 為 GB-Civil(RC) 時] 次要鋼筋等級 · Grade 1: "Grade 1" · Grade 2: "Grade 2" · Grade 3: "Grade 3" · 5 Hao: "5 Hao" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 58 | [當 "CODE" 為 TB10092-17(RC) 時] 主筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRB500: "HRB500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 59 | [當 "CODE" 為 TB10092-17(RC) 時] 次要鋼筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRB500: "HRB500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 60 | [當 "CODE" 為 JTG3362-18(RC) 時] 主筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 61 | [當 "CODE" 為 JTG3362-18(RC) 時] 次要鋼筋等級 · HPB300: "HPB300" · HRB400: "HRB400" · HRBF400: "HRBF400" · RRB400: "RRB400" · HRB500: "HRB500" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 62 | [當 "CODE" 為 JTG04(RC) 時] 主筋等級 · R235: "R235" · HRB335: "HRB335" · HRB400: "HRB400" · KL400: "KL400" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 63 | [當 "CODE" 為 JTG04(RC) 時] 次要鋼筋等級 · R235: "R235" · HRB335: "HRB335" · HRB400: "HRB400" · KL400: "KL400" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 64 | [當 "CODE" 為 TB05(RC) 時] 主筋等級 · Q235: "Q235" · HRB335: "HRB335" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 65 | [當 "CODE" 為 TB05(RC) 時] 次要鋼筋等級 · Q235: "Q235" · HRB335: "HRB335" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 66 | [當 "CODE" 為 KS19(RC) 時] 主筋等級 · SD300: "SD300" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" · SD700: "SD700" · SD400S: "SD400S" · SD500S: "SD500S" · SD600S: "SD600S" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 67 | [當 "CODE" 為 KS19(RC) 時] 次要鋼筋等級 · SD300: "SD300" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" · SD700: "SD700" · SD400S: "SD400S" · SD500S: "SD500S" · SD600S: "SD600S" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 68 | [當 "CODE" 為 KS01(RC) 時] 主筋等級 · SD240: "SD240" · SD300: "SD300" · SD350: "SD350" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 69 | [當 "CODE" 為 KS01(RC) 時] 次要鋼筋等級 · SD240: "SD240" · SD300: "SD300" · SD350: "SD350" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 70 | [當 "CODE" 為 KS(RC) 時] 主筋等級 · SD24: "SD24" · SD30: "SD30" · SD35: "SD35" · SD40: "SD40" · SD50: "SD50" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 71 | [當 "CODE" 為 KS(RC) 時] 次要鋼筋等級 · SD24: "SD24" · SD30: "SD30" · SD35: "SD35" · SD40: "SD40" · SD50: "SD50" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 72 | [當 "CODE" 為 KSCE-LSD15(RC) 時] 主筋等級 · SD240: "SD240" · SD300: "SD300" · SD350: "SD350" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 73 | [當 "CODE" 為 KSCE-LSD15(RC) 時] 次要鋼筋等級 · SD240: "SD240" · SD300: "SD300" · SD350: "SD350" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 74 | [當 "CODE" 為 KS01-Civil(RC) 時] 主筋等級 · SD240: "SD240" · SD300: "SD300" · SD350: "SD350" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 75 | [當 "CODE" 為 KS01-Civil(RC) 時] 次要鋼筋等級 · SD240: "SD240" · SD300: "SD300" · SD350: "SD350" · SD400: "SD400" · SD500: "SD500" · SD600: "SD600" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 76 | [當 "CODE" 為 KS-Civil(RC) 時] 主筋等級 · SD24: "SD24" · SD30: "SD30" · SD35: "SD35" · SD40: "SD40" · SD50: "SD50" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 77 | [當 "CODE" 為 KS-Civil(RC) 時] 次要鋼筋等級 · SD24: "SD24" · SD30: "SD30" · SD35: "SD35" · SD40: "SD40" · SD50: "SD50" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 78 | [當 "CODE" 為 PNS49(RC) 時] 主筋等級 · 230R: "230R" · 280R: "280R" · 420R: "420R" · 520R: "520R" · 550R: "550R" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 79 | [當 "CODE" 為 PNS49(RC) 時] 次要鋼筋等級 · 230R: "230R" · 280R: "280R" · 420R: "420R" · 520R: "520R" · 550R: "550R" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 80 | [當 "CODE" 為 SNI(RC) 時] 主筋等級 · BjTP 280: "BjTP 280" · BjTS 280: "BjTS 280" · BjTS 420A: "BjTS 420A" · BjTS 420B: "BjTS 420B" · BjTS 520: "BjTS 520" · BjTS 550: "BjTS 550" · BjTS 700: "BjTS 700" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 81 | [當 "CODE" 為 SNI(RC) 時] 次要鋼筋等級 · BjTP 280: "BjTP 280" · BjTS 280: "BjTS 280" · BjTS 420A: "BjTS 420A" · BjTS 420B: "BjTS 420B" · BjTS 520: "BjTS 520" · BjTS 550: "BjTS 550" · BjTS 700: "BjTS 700" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 82 | [當 "CODE" 為 TIS(RC) 時] 主筋等級 · SR24: "SR24" · SD30: "SD30" · SD40: "SD40" · SD50: "SD50" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 83 | [當 "CODE" 為 TIS(RC) 時] 次要鋼筋等級 · SR24: "SR24" · SD30: "SD30" · SD40: "SD40" · SD50: "SD50" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 84 | [當 "CODE" 為 TIS(MKS)(RC) 時] 主筋等級 · SR24: "SR24" · SD30: "SD30" · SD40: "SD40" · SD50: "SD50" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 85 | [當 "CODE" 為 TIS(MKS)(RC) 時] 次要鋼筋等級 · SR24: "SR24" · SD30: "SD30" · SD40: "SD40" · SD50: "SD50" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 86 | [當 "CODE" 為 IRC(RC) 時] 主筋等級 · Fe415: "Fe415" · Fe500: "Fe500" · Fe550: "Fe550" · Fe600: "Fe600" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 87 | [當 "CODE" 為 IRC(RC) 時] 次要鋼筋等級 · Fe415: "Fe415" · Fe500: "Fe500" · Fe550: "Fe550" · Fe600: "Fe600" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 88 | [當 "CODE" 為 IRS(RC) 時] 主筋等級 · Fe415: "Fe415" · Fe500: "Fe500" · Fe550: "Fe550" · Fe600: "Fe600" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 89 | [當 "CODE" 為 IRS(RC) 時] 次要鋼筋等級 · Fe415: "Fe415" · Fe500: "Fe500" · Fe550: "Fe550" · Fe600: "Fe600" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 90 | [當 "CODE" 為 IS(RC) 時] 主筋等級 · Fe240: "Fe240" · Fe250: "Fe250" · Fe415: "Fe415" · Fe500: "Fe500" · Fe550: "Fe550" · Fe600: "Fe600" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 91 | [當 "CODE" 為 IS(RC) 時] 次要鋼筋等級 · Fe240: "Fe240" · Fe250: "Fe250" · Fe415: "Fe415" · Fe500: "Fe500" · Fe550: "Fe550" · Fe600: "Fe600" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 92 | [當 "CODE" 為 CNS560-18(RC) 時] 主筋等級 · SD280: "SD280" · SD280W: "SD280W" · SD420: "SD420" · SD420W: "SD420W" · SD490W: "SD490W" · SD550W: "SD550W" · SD690: "SD690" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 93 | [當 "CODE" 為 CNS560-18(RC) 時] 次要鋼筋等級 · SD280: "SD280" · SD280W: "SD280W" · SD420: "SD420" · SD420W: "SD420W" · SD490W: "SD490W" · SD550W: "SD550W" · SD690: "SD690" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 94 | [當 "CODE" 為 CNS560(RC) 時] 主筋等級 · SR240: "SR240" · SR300: "SR300" · SD280: "SD280" · SD280W: "SD280W" · SD420: "SD420" · SD420W: "SD420W" · SD490: "SD490" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 95 | [當 "CODE" 為 CNS560(RC) 時] 次要鋼筋等級 · SR240: "SR240" · SR300: "SR300" · SD280: "SD280" · SD280W: "SD280W" · SD420: "SD420" · SD420W: "SD420W" · SD490: "SD490" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 96 | [當 "CODE" 為 CNS(RC) 時] 主筋等級 · SD24: "SD24" · SD28: "SD28" · SD30: "SD30" · SD35: "SD35" · SD42: "SD42" · SD42W: "SD42W" · SD50: "SD50" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 97 | [當 "CODE" 為 CNS(RC) 時] 次要鋼筋等級 · SD24: "SD24" · SD28: "SD28" · SD30: "SD30" · SD35: "SD35" · SD42: "SD42" · SD42W: "SD42W" · SD50: "SD50" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 98 | [當 "CODE" 為 AS17(RC) 時] 主筋等級 · D500L: "D500L" · D500N: "D500N" · D500E: "D500E" · D500LP: "D500LP" · D600N: "D600N" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 99 | [當 "CODE" 為 AS17(RC) 時] 次要鋼筋等級 · D500L: "D500L" · D500N: "D500N" · D500E: "D500E" · D500LP: "D500LP" · D600N: "D600N" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 100 | [當 "CODE" 為 TMH7(RC) 時] 主筋等級 · Type A: "Type A" · Type B: "Type B" · Type C: "Type C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 101 | [當 "CODE" 為 TMH7(RC) 時] 次要鋼筋等級 · Type A: "Type A" · Type B: "Type B" · Type C: "Type C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 102 | [當 "CODE" 為 SP63.2018(RC) 時] 主筋等級 · A240: "A240" · A240_sw: "A240_sw" · A400: "A400" · A400_sw: "A400_sw" · A500: "A500" · A500_sw: "A500_sw" · A600: "A600" · A800: "A800" · A1000: "A1000" · B500: "B500" · B500_sw: "B500_sw" · BP500: "BP500" · BP1200: "BP1200" · BP1300: "BP1300" · BP1400: "BP1400" · BP1500: "BP1500" · BP1600: "BP1600" · K1400: "K1400" · K1450: "K1450" · K1500: "K1500" · K1550: "K1550" · K1650: "K1650" · K1750: "K1750" · K1850: "K1850" · K1900: "K1900" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 103 | [當 "CODE" 為 SP63.2018(RC) 時] 次要鋼筋等級 · A240: "A240" · A240_sw: "A240_sw" · A400: "A400" · A400_sw: "A400_sw" · A500: "A500" · A500_sw: "A500_sw" · A600: "A600" · A800: "A800" · A1000: "A1000" · B500: "B500" · B500_sw: "B500_sw" · BP500: "BP500" · BP1200: "BP1200" · BP1300: "BP1300" · BP1400: "BP1400" · BP1500: "BP1500" · BP1600: "BP1600" · K1400: "K1400" · K1450: "K1450" · K1500: "K1500" · K1550: "K1550" · K1650: "K1650" · K1750: "K1750" · K1850: "K1850" · K1900: "K1900" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 104 | [當 "CODE" 為 TS(RC) 時] 主筋等級 · B420C: "B420C" · B520C: "B520C" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 105 | [當 "CODE" 為 TS(RC) 時] 次要鋼筋等級 · B420C: "B420C" · B520C: "B520C" | `"GRADE_SUB_REBAR"` | string | - | **Required** |
| 106 | [當 "CODE" 為 NBR 6118(RC) 時] 主筋等級 · CA25: "CA25" · CA50: "CA50" · CA60: "CA60" | `"GRADE_MAIN_REBAR"` | string | - | **Required** |
| 107 | [當 "CODE" 為 NBR 6118(RC) 時] 次要鋼筋等級 · CA25: "CA25" · CA50: "CA50" · CA60: "CA60" | `"GRADE_SUB_REBAR"` | string | - | **Required** |

**JSON Schema**

```json
{
  "title": "Rebar Material",
  "description": "Detailed schema for rebar material settings used by GIRDER_REBAR_PROP and SLAB_REBAR_PROP in Modify Material.",
  "type": "object",
  "required": [
    "CODE"
  ],
  "additionalProperties": false,
  "properties": {
    "CODE": {
      "type": "string",
      "description": "Rebar design code. If CODE is 'None', input custom rebar names, Fy and Fys directly instead of selecting GRADE_MAIN_REBAR and GRADE_SUB_REBAR.",
      "oneOf": [
        {
          "const": "None",
          "title": "None"
        },
        {
          "const": "ASTM19(RC)",
          "title": "ASTM19(RC)"
        },
        {
          "const": "ASTM(RC)",
          "title": "ASTM(RC)"
        },
        {
          "const": "U.S.C(US)(RC)",
          "title": "U.S.C(US)(RC)"
        },
        {
          "const": "U.S.C(SI)(RC)",
          "title": "U.S.C(SI)(RC)"
        },
        {
          "const": "NMX2023(RC)",
          "title": "NMX2023(RC)"
        },
        {
          "const": "NMX2023(MKS)(RC)",
          "title": "NMX2023(MKS)(RC)"
        },
        {
          "const": "NMX NTC-2017(RC)",
          "title": "NMX NTC-2017(RC)"
        },
        {
          "const": "CSA(RC)",
          "title": "CSA(RC)"
        },
        {
          "const": "BS(RC)",
          "title": "BS(RC)"
        },
        {
          "const": "EN04(RC)",
          "title": "EN04(RC)"
        },
        {
          "const": "EN(RC)",
          "title": "EN(RC)"
        },
        {
          "const": "NTC08(RC)",
          "title": "NTC08(RC)"
        },
        {
          "const": "NTC12(RC)",
          "title": "NTC12(RC)"
        },
        {
          "const": "NTC18(RC)",
          "title": "NTC18(RC)"
        },
        {
          "const": "UNI(RC)",
          "title": "UNI(RC)"
        },
        {
          "const": "SS(RC)",
          "title": "SS(RC)"
        },
        {
          "const": "GOST-SP(RC)",
          "title": "GOST-SP(RC)"
        },
        {
          "const": "GOST-SNIP(RC)",
          "title": "GOST-SNIP(RC)"
        },
        {
          "const": "JIS(RC)",
          "title": "JIS(RC)"
        },
        {
          "const": "JIS-Civil(RC)",
          "title": "JIS-Civil(RC)"
        },
        {
          "const": "JTJ023-85(RC)",
          "title": "JTJ023-85(RC)"
        },
        {
          "const": "Q/CR 9300-18(RC)",
          "title": "Q/CR 9300-18(RC)"
        },
        {
          "const": "GB 50917-13(RC)",
          "title": "GB 50917-13(RC)"
        },
        {
          "const": "GB/T10(RC)",
          "title": "GB/T10(RC)"
        },
        {
          "const": "GB(RC)",
          "title": "GB(RC)"
        },
        {
          "const": "GB-Civil(RC)",
          "title": "GB-Civil(RC)"
        },
        {
          "const": "TB10092-17(RC)",
          "title": "TB10092-17(RC)"
        },
        {
          "const": "JTG3362-18(RC)",
          "title": "JTG3362-18(RC)"
        },
        {
          "const": "JTG04(RC)",
          "title": "JTG04(RC)"
        },
        {
          "const": "TB05(RC)",
          "title": "TB05(RC)"
        },
        {
          "const": "KS19(RC)",
          "title": "KS19(RC)"
        },
        {
          "const": "KS01(RC)",
          "title": "KS01(RC)"
        },
        {
          "const": "KS(RC)",
          "title": "KS(RC)"
        },
        {
          "const": "KSCE-LSD15(RC)",
          "title": "KSCE-LSD15(RC)"
        },
        {
          "const": "KS01-Civil(RC)",
          "title": "KS01-Civil(RC)"
        },
        {
          "const": "KS-Civil(RC)",
          "title": "KS-Civil(RC)"
        },
        {
          "const": "PNS49(RC)",
          "title": "PNS49(RC)"
        },
        {
          "const": "SNI(RC)",
          "title": "SNI(RC)"
        },
        {
          "const": "TIS(RC)",
          "title": "TIS(RC)"
        },
        {
          "const": "TIS(MKS)(RC)",
          "title": "TIS(MKS)(RC)"
        },
        {
          "const": "IRC(RC)",
          "title": "IRC(RC)"
        },
        {
          "const": "IRS(RC)",
          "title": "IRS(RC)"
        },
        {
          "const": "IS(RC)",
          "title": "IS(RC)"
        },
        {
          "const": "CNS560-18(RC)",
          "title": "CNS560-18(RC)"
        },
        {
          "const": "CNS560(RC)",
          "title": "CNS560(RC)"
        },
        {
          "const": "CNS(RC)",
          "title": "CNS(RC)"
        },
        {
          "const": "AS17(RC)",
          "title": "AS17(RC)"
        },
        {
          "const": "TMH7(RC)",
          "title": "TMH7(RC)"
        },
        {
          "const": "SP63.2018(RC)",
          "title": "SP63.2018(RC)"
        },
        {
          "const": "TS(RC)",
          "title": "TS(RC)"
        },
        {
          "const": "NBR 6118(RC)",
          "title": "NBR 6118(RC)"
        }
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
          "NAME_MAIN_REBAR",
          "NAME_SUB_REBAR",
          "Fy",
          "Fys"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "GRADE_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "GRADE_SUB_REBAR"
              ]
            }
          ]
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "ASTM19(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• Grade 40 : \"Grade 40\"\n• Grade 60 : \"Grade 60\"\n• Grade 80 : \"Grade 80\"\n• Grade 100 : \"Grade 100\"",
            "enum": [
              "Grade 40",
              "Grade 60",
              "Grade 80",
              "Grade 100"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• Grade 40 : \"Grade 40\"\n• Grade 60 : \"Grade 60\"\n• Grade 80 : \"Grade 80\"\n• Grade 100 : \"Grade 100\"",
            "enum": [
              "Grade 40",
              "Grade 60",
              "Grade 80",
              "Grade 100"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "ASTM(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• Grade 40 : \"Grade 40\"\n• Grade 50 : \"Grade 50\"\n• Grade 60 : \"Grade 60\"\n• Grade 75 : \"Grade 75\"",
            "enum": [
              "Grade 40",
              "Grade 50",
              "Grade 60",
              "Grade 75"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• Grade 40 : \"Grade 40\"\n• Grade 50 : \"Grade 50\"\n• Grade 60 : \"Grade 60\"\n• Grade 75 : \"Grade 75\"",
            "enum": [
              "Grade 40",
              "Grade 50",
              "Grade 60",
              "Grade 75"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "U.S.C(US)(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• Grade 40 : \"Grade 40\"\n• Grade 60 : \"Grade 60\"\n• Grade 75 : \"Grade 75\"\n• Grade 80 : \"Grade 80\"\n• Grade 100 : \"Grade 100\"",
            "enum": [
              "Grade 40",
              "Grade 60",
              "Grade 75",
              "Grade 80",
              "Grade 100"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "Grade 40",
              "Grade 60",
              "Grade 75",
              "Grade 80",
              "Grade 100"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "U.S.C(SI)(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• Grade 280 : \"Grade 280\"\n• Grade 420 : \"Grade 420\"\n• Grade 520 : \"Grade 520\"\n• Grade 550 : \"Grade 550\"\n• Grade 690 : \"Grade 690\"",
            "enum": [
              "Grade 280",
              "Grade 420",
              "Grade 520",
              "Grade 550",
              "Grade 690"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• Grade 280 : \"Grade 280\"\n• Grade 420 : \"Grade 420\"\n• Grade 520 : \"Grade 520\"\n• Grade 550 : \"Grade 550\"\n• Grade 690 : \"Grade 690\"",
            "enum": [
              "Grade 280",
              "Grade 420",
              "Grade 520",
              "Grade 550",
              "Grade 690"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "NMX2023(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "Grade 42",
              "Grade 56"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "Grade 42",
              "Grade 56"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "NMX2023(MKS)(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "Grade 42",
              "Grade 56"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "Grade 42",
              "Grade 56"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "NMX NTC-2017(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "Grade 42",
              "Grade 56"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "Grade 42",
              "Grade 56"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "CSA(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "300R",
              "400R",
              "500R",
              "400W",
              "500W"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "300R",
              "400R",
              "500R",
              "400W",
              "500W"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "BS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "S250",
              "S460"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• S250 : \"S250\"\n• S460 : \"S460\"",
            "enum": [
              "S250",
              "S460"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "EN04(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "Class A",
              "Class B",
              "Class C"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "Class A",
              "Class B",
              "Class C"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "EN(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "S220",
              "S250",
              "S300",
              "S400",
              "S460",
              "S500"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "S220",
              "S250",
              "S300",
              "S400",
              "S460",
              "S500"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "NTC08(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "B450C"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• B450C : \"B450C\"",
            "enum": [
              "B450C"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "NTC12(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "B450C"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• B450C : \"B450C\"",
            "enum": [
              "B450C"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "NTC18(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "B450C"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• B450C : \"B450C\"",
            "enum": [
              "B450C"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "UNI(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• FeB22k : \"FeB22k\"\n• FeB32k : \"FeB32k\"\n• FeB38k : \"FeB38k\"\n• FeB44k : \"FeB44k\"\n• B450C : \"B450C\"",
            "enum": [
              "FeB22k",
              "FeB32k",
              "FeB38k",
              "FeB44k",
              "B450C"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "FeB22k",
              "FeB32k",
              "FeB38k",
              "FeB44k",
              "B450C"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "SS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "Class A",
              "Class B",
              "Class C"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "Class A",
              "Class B",
              "Class C"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "GOST-SP(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• A240 : \"A240\"\n• A300 : \"A300\"\n• A400 : \"A400\"",
            "enum": [
              "A240",
              "A300",
              "A400"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• A240 : \"A240\"\n• A300 : \"A300\"\n• A400 : \"A400\"",
            "enum": [
              "A240",
              "A300",
              "A400"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "GOST-SNIP(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "A-I",
              "A-II",
              "A-III"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "A-I",
              "A-II",
              "A-III"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "JIS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "SR235",
              "SR295",
              "SD295A",
              "SD295B",
              "SD345",
              "SD390",
              "SD490"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "SR235",
              "SR295",
              "SD295A",
              "SD295B",
              "SD345",
              "SD390",
              "SD490"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "JIS-Civil(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "SR235",
              "SD295A",
              "SD295B",
              "SD345",
              "SD390",
              "SD490"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "SR235",
              "SD295A",
              "SD295B",
              "SD345",
              "SD390",
              "SD490"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "JTJ023-85(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "Grade 1",
              "Grade 2",
              "Grade 3",
              "5 Hao"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "Grade 1",
              "Grade 2",
              "Grade 3",
              "5 Hao"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "Q/CR 9300-18(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "HPB300",
              "HRB400",
              "HRB500"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "HPB300",
              "HRB400",
              "HRB500"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "GB 50917-13(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "HPB300",
              "HRB400",
              "HRBF400",
              "RRB400",
              "HRB500",
              "HRBF500"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "HPB300",
              "HRB400",
              "HRBF400",
              "RRB400",
              "HRB500",
              "HRBF500"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "GB/T10(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "HPB300",
              "HRB400",
              "HRBF400",
              "RRB400",
              "HRB500",
              "HRBF500",
              "RRB500"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "HPB300",
              "HRB400",
              "HRBF400",
              "RRB400",
              "HRB500",
              "HRBF500",
              "RRB500"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "GB(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "HPB235",
              "HRB335",
              "HRB400",
              "RRB400"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "HPB235",
              "HRB335",
              "HRB400",
              "RRB400"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "GB-Civil(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "Grade 1",
              "Grade 2",
              "Grade 3",
              "5 Hao"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "Grade 1",
              "Grade 2",
              "Grade 3",
              "5 Hao"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "TB10092-17(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "HPB300",
              "HRB400",
              "HRB500"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "HPB300",
              "HRB400",
              "HRB500"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "JTG3362-18(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "HPB300",
              "HRB400",
              "HRBF400",
              "RRB400",
              "HRB500"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "HPB300",
              "HRB400",
              "HRBF400",
              "RRB400",
              "HRB500"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "JTG04(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "R235",
              "HRB335",
              "HRB400",
              "KL400"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "R235",
              "HRB335",
              "HRB400",
              "KL400"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "TB05(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "Q235",
              "HRB335"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• Q235 : \"Q235\"\n• HRB335 : \"HRB335\"",
            "enum": [
              "Q235",
              "HRB335"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "KS19(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "SD300",
              "SD400",
              "SD500",
              "SD600",
              "SD700",
              "SD400S",
              "SD500S",
              "SD600S"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "SD300",
              "SD400",
              "SD500",
              "SD600",
              "SD700",
              "SD400S",
              "SD500S",
              "SD600S"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "KS01(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "SD240",
              "SD300",
              "SD350",
              "SD400",
              "SD500",
              "SD600"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "SD240",
              "SD300",
              "SD350",
              "SD400",
              "SD500",
              "SD600"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "KS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "SD24",
              "SD30",
              "SD35",
              "SD40",
              "SD50"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "SD24",
              "SD30",
              "SD35",
              "SD40",
              "SD50"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "KSCE-LSD15(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "SD240",
              "SD300",
              "SD350",
              "SD400",
              "SD500",
              "SD600"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "SD240",
              "SD300",
              "SD350",
              "SD400",
              "SD500",
              "SD600"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "KS01-Civil(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "SD240",
              "SD300",
              "SD350",
              "SD400",
              "SD500",
              "SD600"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "SD240",
              "SD300",
              "SD350",
              "SD400",
              "SD500",
              "SD600"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "KS-Civil(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "SD24",
              "SD30",
              "SD35",
              "SD40",
              "SD50"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "SD24",
              "SD30",
              "SD35",
              "SD40",
              "SD50"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "PNS49(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• 230R : \"230R\"\n• 280R : \"280R\"\n• 420R : \"420R\"\n• 520R : \"520R\"\n• 550R : \"550R\"",
            "enum": [
              "230R",
              "280R",
              "420R",
              "520R",
              "550R"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• 230R : \"230R\"\n• 280R : \"280R\"\n• 420R : \"420R\"\n• 520R : \"520R\"\n• 550R : \"550R\"",
            "enum": [
              "230R",
              "280R",
              "420R",
              "520R",
              "550R"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "SNI(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• BjTP 280 : \"BjTP 280\"\n• BjTS 280 : \"BjTS 280\"\n• BjTS 420A : \"BjTS 420A\"\n• BjTS 420B : \"BjTS 420B\"\n• BjTS 520 : \"BjTS 520\"\n• BjTS 550 : \"BjTS 550\"\n• BjTS 700 : \"BjTS 700\"",
            "enum": [
              "BjTP 280",
              "BjTS 280",
              "BjTS 420A",
              "BjTS 420B",
              "BjTS 520",
              "BjTS 550",
              "BjTS 700"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "enum": [
              "BjTP 280",
              "BjTS 280",
              "BjTS 420A",
              "BjTS 420B",
              "BjTS 520",
              "BjTS 550",
              "BjTS 700"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "TIS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• SR24 : \"SR24\"\n• SD30 : \"SD30\"\n• SD40 : \"SD40\"\n• SD50 : \"SD50\"",
            "enum": [
              "SR24",
              "SD30",
              "SD40",
              "SD50"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• SR24 : \"SR24\"\n• SD30 : \"SD30\"\n• SD40 : \"SD40\"\n• SD50 : \"SD50\"",
            "enum": [
              "SR24",
              "SD30",
              "SD40",
              "SD50"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "TIS(MKS)(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• SR24 : \"SR24\"\n• SD30 : \"SD30\"\n• SD40 : \"SD40\"\n• SD50 : \"SD50\"",
            "enum": [
              "SR24",
              "SD30",
              "SD40",
              "SD50"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• SR24 : \"SR24\"\n• SD30 : \"SD30\"\n• SD40 : \"SD40\"\n• SD50 : \"SD50\"",
            "enum": [
              "SR24",
              "SD30",
              "SD40",
              "SD50"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "IRC(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• Fe415 : \"Fe415\"\n• Fe500 : \"Fe500\"\n• Fe550 : \"Fe550\"\n• Fe600 : \"Fe600\"",
            "enum": [
              "Fe415",
              "Fe500",
              "Fe550",
              "Fe600"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• Fe415 : \"Fe415\"\n• Fe500 : \"Fe500\"\n• Fe550 : \"Fe550\"\n• Fe600 : \"Fe600\"",
            "enum": [
              "Fe415",
              "Fe500",
              "Fe550",
              "Fe600"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "IRS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• Fe415 : \"Fe415\"\n• Fe500 : \"Fe500\"\n• Fe550 : \"Fe550\"\n• Fe600 : \"Fe600\"",
            "enum": [
              "Fe415",
              "Fe500",
              "Fe550",
              "Fe600"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• Fe415 : \"Fe415\"\n• Fe500 : \"Fe500\"\n• Fe550 : \"Fe550\"\n• Fe600 : \"Fe600\"",
            "enum": [
              "Fe415",
              "Fe500",
              "Fe550",
              "Fe600"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "IS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• Fe240 : \"Fe240\"\n• Fe250 : \"Fe250\"\n• Fe415 : \"Fe415\"\n• Fe500 : \"Fe500\"\n• Fe550 : \"Fe550\"\n• Fe600 : \"Fe600\"",
            "enum": [
              "Fe240",
              "Fe250",
              "Fe415",
              "Fe500",
              "Fe550",
              "Fe600"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• Fe240 : \"Fe240\"\n• Fe250 : \"Fe250\"\n• Fe415 : \"Fe415\"\n• Fe500 : \"Fe500\"\n• Fe550 : \"Fe550\"\n• Fe600 : \"Fe600\"",
            "enum": [
              "Fe240",
              "Fe250",
              "Fe415",
              "Fe500",
              "Fe550",
              "Fe600"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "CNS560-18(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• SD280 : \"SD280\"\n• SD280W : \"SD280W\"\n• SD420 : \"SD420\"\n• SD420W : \"SD420W\"\n• SD490W : \"SD490W\"\n• SD550W : \"SD550W\"\n• SD690 : \"SD690\"",
            "enum": [
              "SD280",
              "SD280W",
              "SD420",
              "SD420W",
              "SD490W",
              "SD550W",
              "SD690"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• SD280 : \"SD280\"\n• SD280W : \"SD280W\"\n• SD420 : \"SD420\"\n• SD420W : \"SD420W\"\n• SD490W : \"SD490W\"\n• SD550W : \"SD550W\"\n• SD690 : \"SD690\"",
            "enum": [
              "SD280",
              "SD280W",
              "SD420",
              "SD420W",
              "SD490W",
              "SD550W",
              "SD690"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "CNS560(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• SR240 : \"SR240\"\n• SR300 : \"SR300\"\n• SD280 : \"SD280\"\n• SD280W : \"SD280W\"\n• SD420 : \"SD420\"\n• SD420W : \"SD420W\"\n• SD490 : \"SD490\"",
            "enum": [
              "SR240",
              "SR300",
              "SD280",
              "SD280W",
              "SD420",
              "SD420W",
              "SD490"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• SR240 : \"SR240\"\n• SR300 : \"SR300\"\n• SD280 : \"SD280\"\n• SD280W : \"SD280W\"\n• SD420 : \"SD420\"\n• SD420W : \"SD420W\"\n• SD490 : \"SD490\"",
            "enum": [
              "SR240",
              "SR300",
              "SD280",
              "SD280W",
              "SD420",
              "SD420W",
              "SD490"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "CNS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "enum": [
              "SD24",
              "SD28",
              "SD30",
              "SD35",
              "SD42",
              "SD42W",
              "SD50"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• SD24 : \"SD24\"\n• SD28 : \"SD28\"\n• SD30 : \"SD30\"\n• SD35 : \"SD35\"\n• SD42 : \"SD42\"\n• SD42W : \"SD42W\"\n• SD50 : \"SD50\"",
            "enum": [
              "SD24",
              "SD28",
              "SD30",
              "SD35",
              "SD42",
              "SD42W",
              "SD50"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "AS17(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• D500L : \"D500L\"\n• D500N : \"D500N\"\n• D500E : \"D500E\"\n• D500LP : \"D500LP\"\n• D600N : \"D600N\"",
            "enum": [
              "D500L",
              "D500N",
              "D500E",
              "D500LP",
              "D600N"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• D500L : \"D500L\"\n• D500N : \"D500N\"\n• D500E : \"D500E\"\n• D500LP : \"D500LP\"\n• D600N : \"D600N\"",
            "enum": [
              "D500L",
              "D500N",
              "D500E",
              "D500LP",
              "D600N"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "TMH7(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• Type A : \"Type A\"\n• Type B : \"Type B\"\n• Type C : \"Type C\"",
            "enum": [
              "Type A",
              "Type B",
              "Type C"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• Type A : \"Type A\"\n• Type B : \"Type B\"\n• Type C : \"Type C\"",
            "enum": [
              "Type A",
              "Type B",
              "Type C"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "SP63.2018(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• A240 : \"A240\"\n• A240_sw : \"A240_sw\"\n• A400 : \"A400\"\n• A400_sw : \"A400_sw\"\n• A500 : \"A500\"\n• A500_sw : \"A500_sw\"\n• A600 : \"A600\"\n• A800 : \"A800\"\n• A1000 : \"A1000\"\n• B500 : \"B500\"\n• B500_sw : \"B500_sw\"\n• BP500 : \"BP500\"\n• BP1200 : \"BP1200\"\n• BP1300 : \"BP1300\"\n• BP1400 : \"BP1400\"\n• BP1500 : \"BP1500\"\n• BP1600 : \"BP1600\"\n• K1400 : \"K1400\"\n• K1450 : \"K1450\"\n• K1500 : \"K1500\"\n• K1550 : \"K1550\"\n• K1650 : \"K1650\"\n• K1750 : \"K1750\"\n• K1850 : \"K1850\"\n• K1900 : \"K1900\"",
            "enum": [
              "A240",
              "A240_sw",
              "A400",
              "A400_sw",
              "A500",
              "A500_sw",
              "A600",
              "A800",
              "A1000",
              "B500",
              "B500_sw",
              "BP500",
              "BP1200",
              "BP1300",
              "BP1400",
              "BP1500",
              "BP1600",
              "K1400",
              "K1450",
              "K1500",
              "K1550",
              "K1650",
              "K1750",
              "K1850",
              "K1900"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• A240 : \"A240\"\n• A240_sw : \"A240_sw\"\n• A400 : \"A400\"\n• A400_sw : \"A400_sw\"\n• A500 : \"A500\"\n• A500_sw : \"A500_sw\"\n• A600 : \"A600\"\n• A800 : \"A800\"\n• A1000 : \"A1000\"\n• B500 : \"B500\"\n• B500_sw : \"B500_sw\"\n• BP500 : \"BP500\"\n• BP1200 : \"BP1200\"\n• BP1300 : \"BP1300\"\n• BP1400 : \"BP1400\"\n• BP1500 : \"BP1500\"\n• BP1600 : \"BP1600\"\n• K1400 : \"K1400\"\n• K1450 : \"K1450\"\n• K1500 : \"K1500\"\n• K1550 : \"K1550\"\n• K1650 : \"K1650\"\n• K1750 : \"K1750\"\n• K1850 : \"K1850\"\n• K1900 : \"K1900\"",
            "enum": [
              "A240",
              "A240_sw",
              "A400",
              "A400_sw",
              "A500",
              "A500_sw",
              "A600",
              "A800",
              "A1000",
              "B500",
              "B500_sw",
              "BP500",
              "BP1200",
              "BP1300",
              "BP1400",
              "BP1500",
              "BP1600",
              "K1400",
              "K1450",
              "K1500",
              "K1550",
              "K1650",
              "K1750",
              "K1850",
              "K1900"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "TS(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• B420C : \"B420C\"\n• B520C : \"B520C\"",
            "enum": [
              "B420C",
              "B520C"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• B420C : \"B420C\"\n• B520C : \"B520C\"",
            "enum": [
              "B420C",
              "B520C"
            ]
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "CODE": {
            "const": "NBR 6118(RC)"
          }
        },
        "required": [
          "CODE"
        ]
      },
      "then": {
        "required": [
          "GRADE_MAIN_REBAR",
          "GRADE_SUB_REBAR"
        ],
        "not": {
          "anyOf": [
            {
              "required": [
                "Fy"
              ]
            },
            {
              "required": [
                "Fys"
              ]
            },
            {
              "required": [
                "NAME_MAIN_REBAR"
              ]
            },
            {
              "required": [
                "NAME_SUB_REBAR"
              ]
            }
          ]
        },
        "properties": {
          "GRADE_MAIN_REBAR": {
            "type": "string",
            "description": "Grade of main rebar.\n\nEnum Values:\n• CA25 : \"CA25\"\n• CA50 : \"CA50\"\n• CA60 : \"CA60\"",
            "enum": [
              "CA25",
              "CA50",
              "CA60"
            ]
          },
          "GRADE_SUB_REBAR": {
            "type": "string",
            "description": "Grade of sub-rebar.\n\nEnum Values:\n• CA25 : \"CA25\"\n• CA50 : \"CA50\"\n• CA60 : \"CA60\"",
            "enum": [
              "CA25",
              "CA50",
              "CA60"
            ]
          }
        }
      }
    }
  ]
}
```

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
        "COMP_STRENGTH": 27579,
        "LIGHT_WEIGHT_FACTOR": false
      },
      "GIRDER_REBAR_PROP": {
        "CODE": "None",
        "NAME_MAIN_REBAR": "User-Gr60",
        "NAME_SUB_REBAR": "User-Gr40",
        "Fy": 413685,
        "Fys": 275790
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
        "COMP_STRENGTH": 27579.0
      },
      "GIRDER_REBAR_PROP": {
        "CODE": "None",
        "NAME_MAIN_REBAR": "User-Gr60",
        "NAME_SUB_REBAR": "User-Gr40",
        "Fy": 413685.0,
        "Fys": 275790.0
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/MATD"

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
        "COMP_STRENGTH": 27579,
        "LIGHT_WEIGHT_FACTOR": false
      },
      "GIRDER_REBAR_PROP": {
        "CODE": "None",
        "NAME_MAIN_REBAR": "User-Gr60",
        "NAME_SUB_REBAR": "User-Gr40",
        "Fy": 413685,
        "Fys": 275790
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

## 6. `RPSC` — Longitudinal Rebar-Reinforcements（縱向鋼筋-配筋）<a id="rpsc"></a>

> **功能** 輸入縱向鋼筋配筋資訊。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/RPSC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 57946907749017](https://support.midasuser.com/hc/en-us/articles/57946907749017)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是斷面 ID（例如 "1"）。斷面必須是 PSC 斷面或組合斷面。僅當模型中有虛擬梁且其 PSC 設計規範支持虛擬梁時可用。 | `"Assign"` | object | - | **Required** |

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
      "description": "Keyed object (dictionary). Each property name is a section ID (e.g., \"1\"). The section must be a PSC or composite section. Available only when the model has virtual beams and its PSC design code supports virtual beams.",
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
              "description": "Cracked section option. Shown only for composite sections; omitted from GET otherwise. When omitted in a request the stored value is kept (false for a new record)."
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/RPSC"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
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
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```

### 舊版韓文原文<a id="rpsc-previous-ko"></a>

**原文** [韓文 57946914266905](https://support.midasuser.com/hc/ko/articles/57946914266905)

**原文 Active Methods** `POST` · `GET` · `PUT` · `DELETE`

> ⚠️ 舊版 Schema 將主筋 NUM 的最小值以及 MBARS·MBAR_ITEMS 的最少項數設為 1，英文 Schema 則設為 0。舊版 Schema 中還有根據 OPT_MBAR_J 決定 MBARS 項數的條件。

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] I/J 端縱向鋼筋相同 | `"OPT_MBAR_J"` | boolean | - | **Required** |
| 2 | [General] I/J 端抗剪鋼筋相同 | `"OPT_SBAR_J"` | boolean | - | **Required** |
| 3 | [General] 開裂斷面 | `"OPT_CRACKED"` | boolean | - | **Required** |
| 4 | [General] 抗剪鋼筋項 約束: · 項數: 1 ~ 2 Index 0: i 斷面, Index 1: j 斷面 | `"SBAR_ITEMS"` | Array [object] | - | **Required** |
| 4.1 | └ [General] 斜向鋼筋 | `"OPT_DR"` | boolean | false | Optional |
| 4.2 | └ [General] 腹板用鋼筋 | `"OPT_SBW"` | boolean | false | Optional |
| 4.3 | └ [General] 抗扭鋼筋 | `"OPT_TR"` | boolean | false | Optional |
| 4.4 | └ [General] 有箍筋 | `"OPT_SR"` | boolean | false | Optional |
| 4.5 | └ [General] 封閉箍筋 | `"OPT_LBAR_FLG"` | boolean | false | Optional |
| 4.6 | └ [當 "OPT_DR" 為 true 時] [DR] 間距 | `"DR_PITCH"` | number | - | Optional |
| 4.7 | └ [當 "OPT_DR" 為 true 時] [DR] 角度 | `"DR_THETA"` | number | - | Optional |
| 4.8 | └ [當 "OPT_DR" 為 true 時] [DR] 面積 | `"DR_AW"` | number | - | Optional |
| 4.9 | └ [當 "OPT_SBW" 為 true 時] [SBW] 間距 | `"SBW_PITCH"` | number | - | Optional |
| 4.10 | └ [當 "OPT_SBW" 為 true 時] [SBW] 角度 | `"SBW_ANGLE"` | number | - | Optional |
| 4.11 | └ [當 "OPT_SBW" 為 true 時] [SBW] 面積 | `"SBW_AP"` | number | - | Optional |
| 4.12 | └ [當 "OPT_SBW" 為 true 時] [SBW] 預加力 | `"SBW_PS"` | number | - | Optional |
| 4.13 | └ [當 "OPT_SBW" 為 true 時] [SBW] 抗剪折減係數 | `"SBW_FACTOR"` | number | - | Optional |
| 4.14 | └ [當 "OPT_TR" 為 true 時] [TR] 間距 | `"TR_PITCH"` | number | - | Optional |
| 4.15 | └ [當 "OPT_TR" 為 true 時] [TR] 面積（腹板） | `"TR_AWT"` | number | - | Optional |
| 4.16 | └ [當 "OPT_TR" 為 true 時] [TR] 面積（縱向） | `"TR_ALT"` | number | - | Optional |
| 4.17 | └ [當 "OPT_SR" 為 true 時] [SR] 間距 | `"SR_PITCH"` | number | - | Optional |
| 4.18 | └ [當 "OPT_SR" 為 true 時] [SR] 面積 | `"SR_AW"` | number | - | Optional |
| 4.19 | └ [當 "OPT_LBAR_FLG" 為 true 時] 保護層厚度 | `"LBAR_THICK"` | number | - | Optional |
| 4.20 | └ [當 "OPT_LBAR_FLG" 為 true 時] 包含翼緣/懸臂 · 不勾選: "0" · 勾選: "1" | `"LBAR_INC_FC"` | integer | - | Optional |
| 5 | [General] 縱向鋼筋 約束: · 項數: 1 ~ 2 Index 0: i 斷面, Index 1: j 斷面 | `"MBARS"` | Array [object] | - | **Required** |
| 5.1 | └ [General] 縱向鋼筋項 約束: · 項數: 最少 1 | `"MBAR_ITEMS"` | Array [object] | - | **Required** |
| 5.1.1 | 　　└ [General] 斷面位置 - I / J · I: "I" · J: "J" | `"IJ"` | string | - | **Required** |
| 5.1.2 | 　　└ [General] 鋼筋名稱 | `"NAME"` | string | - | **Required** |
| 5.1.3 | 　　└ [General] 參考 Y · 形心: "0" · 左: "1" | `"REF_Y"` | integer | - | **Required** |
| 5.1.4 | 　　└ [General] 距 Y 方向參考點的距離 | `"Y"` | number | 0 | Optional |
| 5.1.5 | 　　└ [General] 參考 Z · 頂部: "0" · 底部: "1" | `"REF_Z"` | integer | - | **Required** |
| 5.1.6 | 　　└ [General] 距 Z 方向參考點的距離 | `"Z"` | number | 0 | Optional |
| 5.1.7 | 　　└ [General] 鋼筋根數 約束: · 取值範圍: >= 1 | `"NUM"` | integer | - | **Required** |
| 5.1.8 | 　　└ [General] 間距 約束: · 取值範圍: >= 0 | `"SPACING"` | number | 0 | Optional |
| 5.1.9 | 　　└ [General] Part | `"PART"` | integer | - | **Required** |

**JSON Schema**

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
          "title": "RPSC Longitudinal Rebar",
          "type": "object",
          "description": "Section Manager - Reinforcements. Longitudinal reinforcement data for /db/RPSC.",
          "required": [
            "OPT_MBAR_J",
            "OPT_SBAR_J",
            "OPT_CRACKED",
            "SBAR_ITEMS",
            "MBARS"
          ],
          "additionalProperties": false,
          "properties": {
            "OPT_MBAR_J": {
              "type": "boolean",
              "description": "Same rebar data at I-end and J-end for longitudinal reinforcement.",
              "x-ui": {
                "groupId": "GENERAL",
                "label": "Same Longitudinal Rebar at I/J",
                "order": 1
              }
            },
            "OPT_SBAR_J": {
              "type": "boolean",
              "description": "Same shear rebar data at I-end and J-end.",
              "x-ui": {
                "groupId": "GENERAL",
                "label": "Same Shear Rebar at I/J",
                "order": 2
              }
            },
            "OPT_CRACKED": {
              "type": "boolean",
              "description": "Cracked section option.",
              "x-ui": {
                "groupId": "GENERAL",
                "label": "Cracked Section",
                "order": 3
              }
            },
            "SBAR_ITEMS": {
              "type": "array",
              "description": "Shear reinforcement data. Kept in this longitudinal schema because /db/RPSC requires the shear item list in the documented payload.",
              "items": {
                "type": "object",
                "additionalProperties": false,
                "properties": {
                  "OPT_DR": {
                    "type": "boolean",
                    "description": "Diagonal reinforcement.",
                    "default": false,
                    "x-ui": {
                      "label": "Diagonal Reinforcement"
                    }
                  },
                  "DR_PITCH": {
                    "type": "number",
                    "description": "[DR] Pitch.",
                    "x-ui": {
                      "label": "[DR] Pitch"
                    },
                    "x-optional-when": {
                      "OPT_DR": true
                    }
                  },
                  "DR_THETA": {
                    "type": "number",
                    "description": "[DR] Angle.",
                    "x-ui": {
                      "label": "[DR] Angle"
                    },
                    "x-optional-when": {
                      "OPT_DR": true
                    }
                  },
                  "DR_AW": {
                    "type": "number",
                    "description": "[DR] Area.",
                    "x-ui": {
                      "label": "[DR] Area"
                    },
                    "x-optional-when": {
                      "OPT_DR": true
                    }
                  },
                  "OPT_SBW": {
                    "type": "boolean",
                    "description": "Steel bar for web.",
                    "default": false,
                    "x-ui": {
                      "label": "Steel Bar for Web"
                    }
                  },
                  "SBW_PITCH": {
                    "type": "number",
                    "description": "[SBW] Pitch.",
                    "x-ui": {
                      "label": "[SBW] Pitch"
                    },
                    "x-optional-when": {
                      "OPT_SBW": true
                    }
                  },
                  "SBW_ANGLE": {
                    "type": "number",
                    "description": "[SBW] Angle.",
                    "x-ui": {
                      "label": "[SBW] Angle"
                    },
                    "x-optional-when": {
                      "OPT_SBW": true
                    }
                  },
                  "SBW_AP": {
                    "type": "number",
                    "description": "[SBW] Area.",
                    "x-ui": {
                      "label": "[SBW] Area"
                    },
                    "x-optional-when": {
                      "OPT_SBW": true
                    }
                  },
                  "SBW_PS": {
                    "type": "number",
                    "description": "[SBW] Pre-force.",
                    "x-ui": {
                      "label": "[SBW] Pre-force"
                    },
                    "x-optional-when": {
                      "OPT_SBW": true
                    }
                  },
                  "SBW_FACTOR": {
                    "type": "number",
                    "description": "[SBW] Shear reduction factor.",
                    "x-ui": {
                      "label": "[SBW] Shear Reduction Factor"
                    },
                    "x-optional-when": {
                      "OPT_SBW": true
                    }
                  },
                  "OPT_TR": {
                    "type": "boolean",
                    "description": "Torsional reinforcement.",
                    "default": false,
                    "x-ui": {
                      "label": "Torsional Reinforcement"
                    }
                  },
                  "TR_PITCH": {
                    "type": "number",
                    "description": "[TR] Pitch.",
                    "x-ui": {
                      "label": "[TR] Pitch"
                    },
                    "x-optional-when": {
                      "OPT_TR": true
                    }
                  },
                  "TR_AWT": {
                    "type": "number",
                    "description": "[TR] Area (web).",
                    "x-ui": {
                      "label": "[TR] Area (Web)"
                    },
                    "x-optional-when": {
                      "OPT_TR": true
                    }
                  },
                  "TR_ALT": {
                    "type": "number",
                    "description": "[TR] Area (longitudinal).",
                    "x-ui": {
                      "label": "[TR] Area (Long.)"
                    },
                    "x-optional-when": {
                      "OPT_TR": true
                    }
                  },
                  "OPT_SR": {
                    "type": "boolean",
                    "description": "Stirrup exists.",
                    "default": false,
                    "x-ui": {
                      "label": "Stirrup Exists"
                    }
                  },
                  "SR_PITCH": {
                    "type": "number",
                    "description": "[SR] Pitch.",
                    "x-ui": {
                      "label": "[SR] Pitch"
                    },
                    "x-optional-when": {
                      "OPT_SR": true
                    }
                  },
                  "SR_AW": {
                    "type": "number",
                    "description": "[SR] Area.",
                    "x-ui": {
                      "label": "[SR] Area"
                    },
                    "x-optional-when": {
                      "OPT_SR": true
                    }
                  },
                  "OPT_LBAR_FLG": {
                    "type": "boolean",
                    "description": "Enclosing stirrup.",
                    "default": false,
                    "x-ui": {
                      "label": "Enclosing Stirrup"
                    }
                  },
                  "LBAR_THICK": {
                    "type": "number",
                    "description": "Cover thickness for enclosed section area.",
                    "x-ui": {
                      "label": "Cover Thickness"
                    },
                    "x-optional-when": {
                      "OPT_LBAR_FLG": true
                    }
                  },
                  "LBAR_INC_FC": {
                    "type": "integer",
                    "description": "Include flange/cantilever. 0: check off, 1: check on.",
                    "enum": [
                      0,
                      1
                    ],
                    "x-ui": {
                      "label": "Include Flange/Cantilever"
                    },
                    "x-enum-labels": [
                      "Check off",
                      "Check on"
                    ],
                    "x-optional-when": {
                      "OPT_LBAR_FLG": true
                    }
                  }
                }
              },
              "minItems": 1,
              "maxItems": 2,
              "x-ui": {
                "component": "Table",
                "groupId": "SHEAR_MIN",
                "label": "Shear Reinforcement Items",
                "order": 4,
                "hint": " Index 0: i-section, Index 1: j-section"
              }
            },
            "MBARS": {
              "type": "array",
              "description": "Longitudinal reinforcement properties. Index 0 is I-section, index 1 is J-section when OPT_MBAR_J is false.",
              "items": {
                "type": "object",
                "required": [
                  "MBAR_ITEMS"
                ],
                "additionalProperties": false,
                "properties": {
                  "MBAR_ITEMS": {
                    "type": "array",
                    "description": "Longitudinal reinforcement property details.",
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
                          ],
                          "x-ui": {
                            "label": "Section Positions - I / J",
                            "order": 1
                          }
                        },
                        "NAME": {
                          "type": "string",
                          "description": "Bar name.",
                          "x-ui": {
                            "label": "Bar Name",
                            "order": 2
                          }
                        },
                        "REF_Y": {
                          "type": "integer",
                          "description": "Reference Y. 0: centroid, 1: left.",
                          "enum": [
                            0,
                            1
                          ],
                          "x-ui": {
                            "label": "Reference Y",
                            "order": 3
                          },
                          "x-enum-labels": [
                            "Centroid",
                            "Left"
                          ]
                        },
                        "Y": {
                          "type": "number",
                          "description": "Distance from reference in Y direction.",
                          "default": 0,
                          "x-ui": {
                            "label": "Distance from Reference in Y direction",
                            "order": 4
                          }
                        },
                        "REF_Z": {
                          "type": "integer",
                          "description": "Reference Z. 0: top, 1: bottom.",
                          "enum": [
                            0,
                            1
                          ],
                          "x-ui": {
                            "label": "Reference Z",
                            "order": 5
                          },
                          "x-enum-labels": [
                            "Top",
                            "Bottom"
                          ]
                        },
                        "Z": {
                          "type": "number",
                          "description": "Distance from reference in Z direction.",
                          "default": 0,
                          "x-ui": {
                            "label": "Distance from Reference in Z Direction",
                            "order": 6
                          }
                        },
                        "NUM": {
                          "type": "integer",
                          "description": "Number of rebars.",
                          "minimum": 1,
                          "x-ui": {
                            "label": "Number of Rebar",
                            "order": 7
                          }
                        },
                        "SPACING": {
                          "type": "number",
                          "description": "Spacing between rebars.",
                          "default": 0,
                          "minimum": 0,
                          "x-ui": {
                            "label": "Spacing",
                            "order": 8
                          }
                        },
                        "PART": {
                          "type": "integer",
                          "description": "Part.",
                          "x-ui": {
                            "label": "Part",
                            "order": 9
                          }
                        }
                      },
                      "x-ui": {
                        "label": "Longitudinal Rebar Item"
                      }
                    },
                    "minItems": 1,
                    "x-ui": {
                      "component": "Table",
                      "label": "Longitudinal Rebar Items"
                    }
                  }
                }
              },
              "minItems": 1,
              "maxItems": 2,
              "x-ui": {
                "component": "Table",
                "groupId": "LONGI",
                "label": "Longitudinal Reinforcement",
                "order": 5,
                "hint": " Index 0: i-section, Index 1: j-section"
              }
            }
          },
          "allOf": [
            {
              "if": {
                "properties": {
                  "OPT_MBAR_J": {
                    "const": true
                  }
                }
              },
              "then": {
                "properties": {
                  "MBARS": {
                    "minItems": 1,
                    "maxItems": 1
                  }
                }
              }
            },
            {
              "if": {
                "properties": {
                  "OPT_MBAR_J": {
                    "const": false
                  }
                }
              },
              "then": {
                "properties": {
                  "MBARS": {
                    "minItems": 2,
                    "maxItems": 2
                  }
                }
              }
            },
            {
              "if": {
                "properties": {
                  "OPT_SBAR_J": {
                    "const": true
                  }
                }
              },
              "then": {
                "properties": {
                  "SBAR_ITEMS": {
                    "minItems": 1,
                    "maxItems": 1
                  }
                }
              }
            },
            {
              "if": {
                "properties": {
                  "OPT_SBAR_J": {
                    "const": false
                  }
                }
              },
              "then": {
                "properties": {
                  "SBAR_ITEMS": {
                    "minItems": 1,
                    "maxItems": 2
                  }
                }
              }
            }
          ],
          "x-ui": {
            "groups": [
              {
                "title": "General Options",
                "id": "GENERAL"
              },
              {
                "title": "Shear Reinforcement Flags",
                "id": "SHEAR_MIN"
              },
              {
                "title": "Longitudinal Rebar",
                "id": "LONGI"
              }
            ]
          }
        }
      }
    }
  }
}
```


---

## 7. `SECF` — Longitudinal Rebar-Stiffness（縱向鋼筋-勁度）<a id="secf"></a>

> **功能** 輸入縱向鋼筋的勁度計算資訊。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/SECF
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 57946987740569](https://support.midasuser.com/hc/en-us/articles/57946987740569)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件。每個屬性名是斷面 ID 字符串。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 項 | `"ITEMS"` | array [object] | - | **Required** |
| 1.1 | └ [General] ID | `"ID"` | integer | 0 | Optional |
| 1.2 | └ [General] 邊界群組名稱 | `"GROUP_NAME"` | string |  | Optional |
| 1.3 | └ [General] 面積 | `"AREA_SF"` | number | 1 | Optional |
| 1.4 | └ [General] Y 軸有效剪切面積 | `"ASY_SF"` | number | 1 | Optional |
| 1.5 | └ [General] Z 軸有效剪切面積 | `"ASZ_SF"` | number | 1 | Optional |
| 1.6 | └ [General] 抗扭慣性矩 | `"IXX_SF"` | number | 1 | Optional |
| 1.7 | └ [General] Y 軸斷面慣性矩 | `"IYY_SF"` | number | 1 | Optional |
| 1.8 | └ [General] Z 軸斷面慣性矩 | `"IZZ_SF"` | number | 1 | Optional |
| 1.9 | └ [General] 重量 | `"WGT_SF"` | number | 1 | Optional |
| 1.10 | └ [General] W | `"W_SF"` | number | 1 | Optional |
| 1.11 | └ [General] Part。1: 組合前，2: 組合後，3: 組合前和組合後。僅限組合斷面：鋼-混組合斷面由使用者選擇；混凝土組合斷面使用 3。其他斷面使用 1。 · 組合前: 1 · 組合後: 2 · 組合前和組合後: 3 | `"IPART"` | integer | 1 | Optional |
| 1.12 | └ [General] I/J 端不同（Boolean）。僅限變斷面；其他斷面在 I 端和 J 端始終保存相同的比例係數。 | `"bDiffIJ"` | boolean | true | Optional |
| 1.13 | └ [General] J1 | `"J1"` | number | 1 | Optional |
| 1.14 | └ [General] J2 | `"J2"` | number | 1 | Optional |
| 1.15 | └ [General] J3 | `"J3"` | number | 1 | Optional |
| 1.16 | └ [General] J4 | `"J4"` | number | 1 | Optional |
| 1.17 | └ [General] J5 | `"J5"` | number | 1 | Optional |
| 1.18 | └ [General] J6 | `"J6"` | number | 1 | Optional |
| 1.19 | └ [General] J7 | `"J7"` | number | 1 | Optional |
| 1.20 | └ [General] J8 | `"J8"` | number | 1 | Optional |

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
      "description": "Keyed object. Each property name is a section ID string.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Section Manager - Stiffness",
          "type": "object",
          "description": "Section Manager - Stiffness data for /db/SECF.",
          "required": [
            "ITEMS"
          ],
          "additionalProperties": false,
          "properties": {
            "ITEMS": {
              "description": "Items",
              "type": "array",
              "minItems": 1,
              "items": {
                "type": "object",
                "additionalProperties": false,
                "properties": {
                  "ID": {
                    "description": "ID",
                    "type": "integer",
                    "default": 0
                  },
                  "GROUP_NAME": {
                    "description": "NameofBoundaryGroup",
                    "type": "string",
                    "default": ""
                  },
                  "AREA_SF": {
                    "description": "Area",
                    "type": "number",
                    "default": 1
                  },
                  "ASY_SF": {
                    "description": "AxisYEffectiveShearArea",
                    "type": "number",
                    "default": 1
                  },
                  "ASZ_SF": {
                    "description": "AxisZEffectiveShearArea",
                    "type": "number",
                    "default": 1
                  },
                  "IXX_SF": {
                    "description": "TorsionalResistance",
                    "type": "number",
                    "default": 1
                  },
                  "IYY_SF": {
                    "description": "AxisYAreaMomentofInertia",
                    "type": "number",
                    "default": 1
                  },
                  "IZZ_SF": {
                    "description": "AxisZAreaMomentofInertia",
                    "type": "number",
                    "default": 1
                  },
                  "WGT_SF": {
                    "description": "Weight",
                    "type": "number",
                    "default": 1
                  },
                  "W_SF": {
                    "description": "W",
                    "type": "number",
                    "default": 1
                  },
                  "IPART": {
                    "description": "Part. 1: Before, 2: After, 3: Before and After. Composite sections only: steel composite lets the user choose; concrete composite uses 3. Other sections use 1.",
                    "type": "integer",
                    "enum": [
                      1,
                      2,
                      3
                    ],
                    "default": 1
                  },
                  "bDiffIJ": {
                    "description": "DifferentI=JBoolean. Tapered sections only; other sections always store the same scale factors at I and J.",
                    "type": "boolean",
                    "default": true
                  },
                  "J1": {
                    "description": "J1",
                    "type": "number",
                    "default": 1
                  },
                  "J2": {
                    "description": "J2",
                    "type": "number",
                    "default": 1
                  },
                  "J3": {
                    "description": "J3",
                    "type": "number",
                    "default": 1
                  },
                  "J4": {
                    "description": "J4",
                    "type": "number",
                    "default": 1
                  },
                  "J5": {
                    "description": "J5",
                    "type": "number",
                    "default": 1
                  },
                  "J6": {
                    "description": "J6",
                    "type": "number",
                    "default": 1
                  },
                  "J7": {
                    "description": "J7",
                    "type": "number",
                    "default": 1
                  },
                  "J8": {
                    "description": "J8",
                    "type": "number",
                    "default": 1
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

- `SECF`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        {
          "ID": 1,
          "GROUP_NAME": "",
          "AREA_SF": 1.05,
          "ASY_SF": 0.95,
          "ASZ_SF": 0.95,
          "IXX_SF": 0.9,
          "IYY_SF": 1.1,
          "IZZ_SF": 1.1,
          "WGT_SF": 1.0,
          "W_SF": 1.0,
          "IPART": 1,
          "bDiffIJ": false
        }
      ]
    }
  }
}
```

**回應**

```json
{
  "SECF": {
    "1": {
      "ITEMS": [
        {
          "ID": 1,
          "GROUP_NAME": "",
          "AREA_SF": 1.05,
          "ASY_SF": 0.95,
          "ASZ_SF": 0.95,
          "IXX_SF": 0.9,
          "IYY_SF": 1.1,
          "IZZ_SF": 1.1,
          "WGT_SF": 1.0,
          "W_SF": 1.0,
          "IPART": 1,
          "bDiffIJ": false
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/SECF"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "ITEMS": [
        {
          "ID": 1,
          "GROUP_NAME": "",
          "AREA_SF": 1.05,
          "ASY_SF": 0.95,
          "ASZ_SF": 0.95,
          "IXX_SF": 0.9,
          "IYY_SF": 1.1,
          "IZZ_SF": 1.1,
          "WGT_SF": 1.0,
          "W_SF": 1.0,
          "IPART": 1,
          "bDiffIJ": false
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

### 舊版韓文原文<a id="secf-previous-ko"></a>

**原文** [韓文 57946974912921](https://support.midasuser.com/hc/ko/articles/57946974912921)

**原文 Active Methods** `POST` · `GET` · `PUT` · `DELETE`

> ⚠️ 英文 Schema 將 IPART 限制為 1·2·3。舊版 Schema 在擴展屬性中說明 SECTION_TYPE 為 COMPOSITE 時的條件。

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件。每個屬性名是斷面 ID 字符串。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 項 約束: · 項數: 最少 1 | `"ITEMS"` | Array [object] | - | **Required** |
| 1.1 | └ [General] ID | `"ID"` | integer | 0 | Optional |
| 1.2 | └ [General] 邊界群組名稱 | `"GROUP_NAME"` | string | "" | Optional |
| 1.3 | └ [General] 面積 | `"AREA_SF"` | number | 1 | Optional |
| 1.4 | └ [General] Y 軸有效剪切面積 | `"ASY_SF"` | number | 1 | Optional |
| 1.5 | └ [General] Z 軸有效剪切面積 | `"ASZ_SF"` | number | 1 | Optional |
| 1.6 | └ [General] 抗扭慣性矩 | `"IXX_SF"` | number | 1 | Optional |
| 1.7 | └ [General] Y 軸斷面慣性矩 | `"IYY_SF"` | number | 1 | Optional |
| 1.8 | └ [General] Z 軸斷面慣性矩 | `"IZZ_SF"` | number | 1 | Optional |
| 1.9 | └ [General] 重量 | `"WGT_SF"` | number | 1 | Optional |
| 1.10 | └ [General] W | `"W_SF"` | number | 1 | Optional |
| 1.11 | └ [General] J2 | `"J2"` | number | 1 | Optional |
| 1.12 | └ [General] J3 | `"J3"` | number | 1 | Optional |
| 1.13 | └ [General] J4 | `"J4"` | number | 1 | Optional |
| 1.14 | └ [General] J5 | `"J5"` | number | 1 | Optional |
| 1.15 | └ [General] J6 | `"J6"` | number | 1 | Optional |
| 1.16 | └ [General] J7 | `"J7"` | number | 1 | Optional |
| 1.17 | └ [General] J8 | `"J8"` | number | 1 | Optional |
| 1.18 | └ [當 "SECTION_TYPE" 為 COMPOSITE 時] Part | `"IPART"` | integer | 1 | Optional |
| 1.19 | └ [當 "SECTION_TYPE" 為 COMPOSITE 時] I/J 端不同（Boolean） | `"bDiffIJ"` | boolean | true | Optional |
| 1.20 | └ [當 "SECTION_TYPE" 為 COMPOSITE 時] J1 | `"J1"` | number | 1 | Optional |

**JSON Schema**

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
      "description": "Keyed object. Each property name is a section ID string.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Section Manager - Stiffness",
          "type": "object",
          "description": "Section Manager - Stiffness data for /db/SECF.",
          "required": [
            "ITEMS"
          ],
          "additionalProperties": false,
          "properties": {
            "ITEMS": {
              "description": "Items",
              "type": "array",
              "minItems": 1,
              "items": {
                "type": "object",
                "additionalProperties": false,
                "properties": {
                  "ID": {
                    "description": "ID",
                    "type": "integer",
                    "default": 0
                  },
                  "GROUP_NAME": {
                    "description": "NameofBoundaryGroup",
                    "type": "string",
                    "default": ""
                  },
                  "AREA_SF": {
                    "description": "Area",
                    "type": "number",
                    "default": 1
                  },
                  "ASY_SF": {
                    "description": "AxisYEffectiveShearArea",
                    "type": "number",
                    "default": 1
                  },
                  "ASZ_SF": {
                    "description": "AxisZEffectiveShearArea",
                    "type": "number",
                    "default": 1
                  },
                  "IXX_SF": {
                    "description": "TorsionalResistance",
                    "type": "number",
                    "default": 1
                  },
                  "IYY_SF": {
                    "description": "AxisYAreaMomentofInertia",
                    "type": "number",
                    "default": 1
                  },
                  "IZZ_SF": {
                    "description": "AxisZAreaMomentofInertia",
                    "type": "number",
                    "default": 1
                  },
                  "WGT_SF": {
                    "description": "Weight",
                    "type": "number",
                    "default": 1
                  },
                  "W_SF": {
                    "description": "W",
                    "type": "number",
                    "default": 1
                  },
                  "IPART": {
                    "description": "Part",
                    "type": "integer",
                    "default": 1,
                    "x-optional-when": {
                      "SECTION_TYPE": "COMPOSITE"
                    }
                  },
                  "bDiffIJ": {
                    "description": "DifferentI=JBoolean",
                    "type": "boolean",
                    "default": true,
                    "x-optional-when": {
                      "SECTION_TYPE": "COMPOSITE"
                    }
                  },
                  "J1": {
                    "description": "J1",
                    "type": "number",
                    "default": 1,
                    "x-optional-when": {
                      "SECTION_TYPE": "COMPOSITE"
                    }
                  },
                  "J2": {
                    "description": "J2",
                    "type": "number",
                    "default": 1
                  },
                  "J3": {
                    "description": "J3",
                    "type": "number",
                    "default": 1
                  },
                  "J4": {
                    "description": "J4",
                    "type": "number",
                    "default": 1
                  },
                  "J5": {
                    "description": "J5",
                    "type": "number",
                    "default": 1
                  },
                  "J6": {
                    "description": "J6",
                    "type": "number",
                    "default": 1
                  },
                  "J7": {
                    "description": "J7",
                    "type": "number",
                    "default": 1
                  },
                  "J8": {
                    "description": "J8",
                    "type": "number",
                    "default": 1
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


---

## 8. `STRPSSM` — Longitudinal Rebar-Stress Points（縱向鋼筋-應力點）<a id="strpssm"></a>

> **功能** 輸入縱向鋼筋的應力計算位置。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/STRPSSM
```

### Active Methods

`POST` · `GET` · `DELETE` · `PUT`

### Specifications

**原文** [英文 64738109002649](https://support.midasuser.com/hc/en-us/articles/64738109002649)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 斷面 ID 映射。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] i 端和 j 端使用相同的附加應力點資料 | `"OPT_SAME_J"` | boolean | true | Optional |
| 2 | [General] 點數 1 | `"POINT_SIZE_1"` | integer | - | **Required** |
| 3 | [General] 點數 2 | `"POINT_SIZE_2"` | integer | - | **Required** |
| 4 | [General] 點資料 1 | `"POINT1"` | array [object] | - | **Required** |
| 4.1 | └ [General] 點 Y 座標 | `"Y"` | number | - | **Required** |
| 4.2 | └ [General] 點 Z 座標 | `"Z"` | number | - | **Required** |
| 5 | [General] 點資料 2 | `"POINT2"` | array [object] | - | **Required** |
| 5.1 | └ [General] 點 Y 座標 | `"Y"` | number | - | **Required** |
| 5.2 | └ [General] 點 Z 座標 | `"Z"` | number | - | **Required** |

### JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "STRPSSM API Schema",
  "type": "object",
  "description": "Stress point settings for section manager (DB/STRPSSM).",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Map of section IDs.",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "POINT_SIZE_1",
            "POINT_SIZE_2",
            "POINT1",
            "POINT2"
          ],
          "additionalProperties": false,
          "properties": {
            "OPT_SAME_J": {
              "description": "Same Additional Stress Points Data at i & j-end",
              "type": "boolean",
              "default": true
            },
            "POINT_SIZE_1": {
              "description": "Point Size 1",
              "type": "integer"
            },
            "POINT_SIZE_2": {
              "description": "Point Size 2",
              "type": "integer"
            },
            "POINT1": {
              "description": "PointData1",
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "Y",
                  "Z"
                ],
                "additionalProperties": false,
                "properties": {
                  "Y": {
                    "description": "PointY",
                    "type": "number"
                  },
                  "Z": {
                    "description": "PointZ",
                    "type": "number"
                  }
                }
              }
            },
            "POINT2": {
              "description": "PointData2",
              "type": "array",
              "items": {
                "type": "object",
                "required": [
                  "Y",
                  "Z"
                ],
                "additionalProperties": false,
                "properties": {
                  "Y": {
                    "description": "PointY",
                    "type": "number"
                  },
                  "Z": {
                    "description": "PointZ",
                    "type": "number"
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

- `STRPSSM`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "OPT_SAME_J": false,
      "POINT_SIZE_1": 6,
      "POINT_SIZE_2": 6,
      "POINT1": [
        {
          "Y": -1.2,
          "Z": 0.75
        },
        {
          "Y": 1.2,
          "Z": 0.75
        },
        {
          "Y": 0.13,
          "Z": 0.2
        },
        {
          "Y": 0.33,
          "Z": -0.8
        },
        {
          "Y": -0.33,
          "Z": -0.8
        },
        {
          "Y": -0.13,
          "Z": 0.2
        }
      ],
      "POINT2": [
        {
          "Y": -1.2,
          "Z": 0.7
        },
        {
          "Y": 1.2,
          "Z": 0.7
        },
        {
          "Y": 0.13,
          "Z": 0.0
        },
        {
          "Y": 0.33,
          "Z": -0.85
        },
        {
          "Y": -0.33,
          "Z": -0.85
        },
        {
          "Y": -0.13,
          "Z": 0.0
        }
      ]
    }
  }
}
```

**回應**

```json
{
  "STRPSSM": {
    "1": {
      "OPT_SAME_J": false,
      "POINT_SIZE_1": 6,
      "POINT_SIZE_2": 6,
      "POINT1": [
        {
          "Y": -1.2,
          "Z": 0.75
        },
        {
          "Y": 1.2,
          "Z": 0.75
        },
        {
          "Y": 0.13,
          "Z": 0.2
        },
        {
          "Y": 0.33,
          "Z": -0.8
        },
        {
          "Y": -0.33,
          "Z": -0.8
        },
        {
          "Y": -0.13,
          "Z": 0.2
        }
      ],
      "POINT2": [
        {
          "Y": -1.2,
          "Z": 0.7
        },
        {
          "Y": 1.2,
          "Z": 0.7
        },
        {
          "Y": 0.13,
          "Z": 0.0
        },
        {
          "Y": 0.33,
          "Z": -0.85
        },
        {
          "Y": -0.33,
          "Z": -0.85
        },
        {
          "Y": -0.13,
          "Z": 0.0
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/STRPSSM"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "OPT_SAME_J": false,
      "POINT_SIZE_1": 6,
      "POINT_SIZE_2": 6,
      "POINT1": [
        {
          "Y": -1.2,
          "Z": 0.75
        },
        {
          "Y": 1.2,
          "Z": 0.75
        },
        {
          "Y": 0.13,
          "Z": 0.2
        },
        {
          "Y": 0.33,
          "Z": -0.8
        },
        {
          "Y": -0.33,
          "Z": -0.8
        },
        {
          "Y": -0.13,
          "Z": 0.2
        }
      ],
      "POINT2": [
        {
          "Y": -1.2,
          "Z": 0.7
        },
        {
          "Y": 1.2,
          "Z": 0.7
        },
        {
          "Y": 0.13,
          "Z": 0.0
        },
        {
          "Y": 0.33,
          "Z": -0.85
        },
        {
          "Y": -0.33,
          "Z": -0.85
        },
        {
          "Y": -0.13,
          "Z": 0.0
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

## 9. `DIDP` — Design Position（設計位置）<a id="didp"></a>

> **功能** 指定執行 PSC 設計的位置。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/DIDP
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 58078143157785](https://support.midasuser.com/hc/en-us/articles/58078143157785)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 以 ID 字符串為鍵的物件，每個條目代表一個單元（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 彎矩類型 · 無: 0 · I: 1 · J: 2 · I & J: 3 | `"MOMENT_TYPE"` | integer | - | **Required** |
| 2 | [General] 剪力類型 · 無: 0 · I: 1 · J: 2 · I & J: 3 | `"SHEAR_TYPE"` | integer | - | **Required** |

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
      "description": "Object keyed by ID strings, where each entry represents an element (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "MOMENT_TYPE",
            "SHEAR_TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "MOMENT_TYPE": {
              "type": "integer",
              "description": "Moment Type",
              "enum": [
                0,
                1,
                2,
                3
              ]
            },
            "SHEAR_TYPE": {
              "type": "integer",
              "description": "Shear Type",
              "enum": [
                0,
                1,
                2,
                3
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

- `DIDP`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "MOMENT_TYPE": 0,
      "SHEAR_TYPE": 0
    },
    "2": {
      "MOMENT_TYPE": 1,
      "SHEAR_TYPE": 1
    },
    "3": {
      "MOMENT_TYPE": 2,
      "SHEAR_TYPE": 2
    },
    "4": {
      "MOMENT_TYPE": 3,
      "SHEAR_TYPE": 3
    },
    "5": {
      "MOMENT_TYPE": 3,
      "SHEAR_TYPE": 1
    },
    "6": {
      "MOMENT_TYPE": 1,
      "SHEAR_TYPE": 3
    }
  }
}
```

**回應**

```json
{
  "DIDP": {
    "1": {
      "MOMENT_TYPE": 0,
      "SHEAR_TYPE": 0
    },
    "2": {
      "MOMENT_TYPE": 1,
      "SHEAR_TYPE": 1
    },
    "3": {
      "MOMENT_TYPE": 2,
      "SHEAR_TYPE": 2
    },
    "4": {
      "MOMENT_TYPE": 3,
      "SHEAR_TYPE": 3
    },
    "5": {
      "MOMENT_TYPE": 3,
      "SHEAR_TYPE": 1
    },
    "6": {
      "MOMENT_TYPE": 1,
      "SHEAR_TYPE": 3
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/DIDP"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "MOMENT_TYPE": 0,
      "SHEAR_TYPE": 0
    },
    "2": {
      "MOMENT_TYPE": 1,
      "SHEAR_TYPE": 1
    },
    "3": {
      "MOMENT_TYPE": 2,
      "SHEAR_TYPE": 2
    },
    "4": {
      "MOMENT_TYPE": 3,
      "SHEAR_TYPE": 3
    },
    "5": {
      "MOMENT_TYPE": 3,
      "SHEAR_TYPE": 1
    },
    "6": {
      "MOMENT_TYPE": 1,
      "SHEAR_TYPE": 3
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 10. `DIOP` — Output Position（輸出位置）<a id="diop"></a>

> **功能** 指定 PSC 設計結果的輸出位置。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/DIOP
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 58078690517017](https://support.midasuser.com/hc/en-us/articles/58078690517017)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 以 ID 字符串為鍵的物件，每個條目代表一個單元（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 抗彎強度 | `"MOMENT_STRENGTH"` | object | - | **Required** |
| 1.1 | └ [General] 正彎矩 · 無: 0 · I: 1 · J: 2 · I & J: 3 | `"POSITIVE_MOMENT"` | integer | - | **Required** |
| 1.2 | └ [General] 負彎矩 · 無: 0 · I: 1 · J: 2 · I & J: 3 | `"NEGATIVE_MOMENT"` | integer | - | **Required** |
| 2 | [General] 剪力類型 · 無: 0 · I: 1 · J: 2 · I & J: 3 | `"SHEAR_TYPE"` | integer | - | **Required** |
| 3 | [General] 扭矩類型 · 無: 0 · I: 1 · J: 2 · I & J: 3 | `"TORSION_TYPE"` | integer | - | **Required** |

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
      "description": "Object keyed by ID strings, where each entry represents an element (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "MOMENT_STRENGTH",
            "SHEAR_TYPE",
            "TORSION_TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "MOMENT_STRENGTH": {
              "type": "object",
              "description": "Moment Strength",
              "additionalProperties": false,
              "required": [
                "POSITIVE_MOMENT",
                "NEGATIVE_MOMENT"
              ],
              "properties": {
                "POSITIVE_MOMENT": {
                  "type": "integer",
                  "description": "Positive Moment",
                  "enum": [
                    0,
                    1,
                    2,
                    3
                  ]
                },
                "NEGATIVE_MOMENT": {
                  "type": "integer",
                  "description": "Negative Moment",
                  "enum": [
                    0,
                    1,
                    2,
                    3
                  ]
                }
              }
            },
            "SHEAR_TYPE": {
              "type": "integer",
              "description": "Shear Type",
              "enum": [
                0,
                1,
                2,
                3
              ]
            },
            "TORSION_TYPE": {
              "type": "integer",
              "description": "Torsion Type",
              "enum": [
                0,
                1,
                2,
                3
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

- `DIOP`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "46": {
      "SHEAR_TYPE": 0,
      "TORSION_TYPE": 0,
      "MOMENT_STRENGTH": {
        "POSITIVE_MOMENT": 3,
        "NEGATIVE_MOMENT": 3
      }
    }
  }
}
```

**回應**

```json
{
  "DIOP": {
    "46": {
      "MOMENT_STRENGTH": {
        "POSITIVE_MOMENT": 3,
        "NEGATIVE_MOMENT": 3
      },
      "SHEAR_TYPE": 0,
      "TORSION_TYPE": 0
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/DIOP"

payload = json.loads(r'''
{
  "Assign": {
    "46": {
      "SHEAR_TYPE": 0,
      "TORSION_TYPE": 0,
      "MOMENT_STRENGTH": {
        "POSITIVE_MOMENT": 3,
        "NEGATIVE_MOMENT": 3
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

## 11. `PSC-ANAL` — Perform Design（執行設計）<a id="psc-anal"></a>

> **功能** 執行 PSC 設計。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/PSC-ANAL
```

### Active Methods

`POST`

### Specifications

**原文** [英文 57947090728857](https://support.midasuser.com/hc/en-us/articles/57947090728857)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 執行 PSC 設計 | `"TYPE"` | string | PSC_PERFORM_DESIGN | **Required** |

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
          "title": "PSC Perform Design",
          "type": "object",
          "required": [
            "TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "TYPE": {
              "type": "string",
              "description": "PSC Perform Design",
              "default": "PSC_PERFORM_DESIGN"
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

- `PSC_PERFORM_RESPONSE`

### Request / Response JSON

**請求**

```json
{
  "Argument": {
    "1": {
      "TYPE": "PSC_PERFORM_DESIGN"
    }
  }
}
```

**回應**

```json
{
  "PSC_PERFORM_RESPONSE": {
    "SUCCESS": true,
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/PSC-ANAL"

payload = json.loads(r'''
{
  "Argument": {
    "1": {
      "TYPE": "PSC_PERFORM_DESIGN"
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```

### 舊版韓文原文<a id="psc-anal-previous-ko"></a>

**原文** [韓文 57947082529945](https://support.midasuser.com/hc/ko/articles/57947082529945)

**原文 Active Methods** `POST`

> ⚠️ 舊版 Schema 的 TYPE 預設值為 "PSC_Perform_Design"，英文 Schema 和最新請求範例使用 "PSC_PERFORM_DESIGN"。

**Specifications**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 執行 PSC 設計 | `"TYPE"` | string | "PSC_Perform_Design" | **Required** |

**JSON Schema**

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
          "title": "PSC Perform Design",
          "type": "object",
          "required": [
            "TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "TYPE": {
              "type": "string",
              "description": "PSC Perform Design",
              "default": "PSC_Perform_Design"
            }
          }
        }
      }
    }
  }
}
```


---

## 12. `TABLE` · `PSC_DGN_FORCE` — Design Forces（設計內力）<a id="table-psc_dgn_force"></a>

> **功能** 查詢 PSC 設計所用的構件內力。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 58329976060057](https://support.midasuser.com/hc/en-us/articles/58329976060057)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string |  | Optional |
| 2 | [General] 表格類型 · PSC_DGN_FORCE | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 4 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 4.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 4.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 4.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 4.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 5 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 5.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 5.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 6 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 7 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 7.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 7.2 | └ [General] 指定 ID 範圍（例如 '1to160'） | `"TO"` | string | - | Optional |
| 7.3 | └ [General] 指定結構群組名稱 | `"STRUCTURE_GROUP_NAME"` | string | - | Optional |
| 8 | [General] 單元部位 | `"PARTS"` | array | ["All"] | Optional |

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
            "PSC_DGN_FORCE"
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
              "Elem",
              "Part",
              "LComName",
              "Type",
              "Fx",
              "Fy",
              "Fz",
              "Mx",
              "My",
              "Mz"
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

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `TEST` — `Index`, `Elem`, `Part`, `LComName`, `Type`, `Fx`, `Fy`, `Fz`, `Mx`, `My`, `Mz`

### Request / Response JSON

**請求**

```json
{
  "Argument": {
    "TABLE_NAME": "TEST",
    "TABLE_TYPE": "PSC_DGN_FORCE",
    "COMPONENTS": [
      "Elem",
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
    "PARTS": [
      "PartI",
      "PartJ"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        1
      ]
    }
  }
}
```

**回應**

```json
{
  "TEST": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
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
        "1",
        "I",
        "t1",
        "-",
        "-522.3250",
        "160.5134",
        "5251.2995",
        "127261.6960",
        "-190141.3440",
        "855.3526"
      ],
      [
        "2",
        "1",
        "I",
        "t2",
        "-",
        "-44887.8440",
        "-24.0405",
        "6097.2835",
        "-660.3240",
        "-26261.9340",
        "790.3708"
      ],
      [
        "3",
        "1",
        "I",
        "t3",
        "-",
        "-1.5914",
        "0.4888",
        "17.0109",
        "386.9365",
        "-578.5244",
        "2.6056"
      ],
      [
        "4",
        "1",
        "I",
        "t4",
        "-",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "5",
        "1",
        "I",
        "cLCB1",
        "FX-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "6",
        "1",
        "I",
        "cLCB1",
        "FX-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "7",
        "1",
        "I",
        "cLCB1",
        "FY-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "8",
        "1",
        "I",
        "cLCB1",
        "FY-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "9",
        "1",
        "I",
        "cLCB1",
        "FZ-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "10",
        "1",
        "I",
        "cLCB1",
        "FZ-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "11",
        "1",
        "I",
        "cLCB1",
        "MX-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "12",
        "1",
        "I",
        "cLCB1",
        "MX-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "13",
        "1",
        "I",
        "cLCB1",
        "MY-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "14",
        "1",
        "I",
        "cLCB1",
        "MY-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "15",
        "1",
        "I",
        "cLCB1",
        "MZ-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "16",
        "1",
        "I",
        "cLCB1",
        "MZ-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "17",
        "1",
        "I",
        "cLCB2",
        "FX-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "18",
        "1",
        "I",
        "cLCB2",
        "FX-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "19",
        "1",
        "I",
        "cLCB2",
        "FY-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "20",
        "1",
        "I",
        "cLCB2",
        "FY-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "21",
        "1",
        "I",
        "cLCB2",
        "FZ-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "22",
        "1",
        "I",
        "cLCB2",
        "FZ-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "23",
        "1",
        "I",
        "cLCB2",
        "MX-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "24",
        "1",
        "I",
        "cLCB2",
        "MX-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "25",
        "1",
        "I",
        "cLCB2",
        "MY-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "26",
        "1",
        "I",
        "cLCB2",
        "MY-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "27",
        "1",
        "I",
        "cLCB2",
        "MZ-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "28",
        "1",
        "I",
        "cLCB2",
        "MZ-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "29",
        "1",
        "I",
        "cLCB3",
        "-",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "30",
        "1",
        "I",
        "cLCB4",
        "-",
        "-46007.9836",
        "168.4733",
        "14315.5996",
        "196538.7951",
        "-321023.6989",
        "2324.9512"
      ],
      [
        "31",
        "1",
        "I",
        "cLCB5",
        "FX-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "32",
        "1",
        "I",
        "cLCB5",
        "FX-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "33",
        "1",
        "I",
        "cLCB5",
        "FY-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "34",
        "1",
        "I",
        "cLCB5",
        "FY-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "35",
        "1",
        "I",
        "cLCB5",
        "FZ-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "36",
        "1",
        "I",
        "cLCB5",
        "FZ-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "37",
        "1",
        "I",
        "cLCB5",
        "MX-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "38",
        "1",
        "I",
        "cLCB5",
        "MX-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "39",
        "1",
        "I",
        "cLCB5",
        "MY-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "40",
        "1",
        "I",
        "cLCB5",
        "MY-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "41",
        "1",
        "I",
        "cLCB5",
        "MZ-MAX",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "42",
        "1",
        "I",
        "cLCB5",
        "MZ-MIN",
        "-45873.2269",
        "127.0693",
        "12964.1416",
        "163703.3968",
        "-271969.5049",
        "2104.2934"
      ],
      [
        "43",
        "1",
        "I",
        "cLCB6",
        "FX-MAX",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "44",
        "1",
        "I",
        "cLCB6",
        "FX-MIN",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "45",
        "1",
        "I",
        "cLCB6",
        "FY-MAX",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "46",
        "1",
        "I",
        "cLCB6",
        "FY-MIN",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "47",
        "1",
        "I",
        "cLCB6",
        "FZ-MAX",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "48",
        "1",
        "I",
        "cLCB6",
        "FZ-MIN",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "49",
        "1",
        "I",
        "cLCB6",
        "MX-MAX",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "50",
        "1",
        "I",
        "cLCB6",
        "MX-MIN",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "51",
        "1",
        "I",
        "cLCB6",
        "MY-MAX",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "52",
        "1",
        "I",
        "cLCB6",
        "MY-MIN",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "53",
        "1",
        "I",
        "cLCB6",
        "MZ-MAX",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "54",
        "1",
        "I",
        "cLCB6",
        "MZ-MIN",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "55",
        "1",
        "I",
        "cLCB7",
        "FX-MAX",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "56",
        "1",
        "I",
        "cLCB7",
        "FX-MIN",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "57",
        "1",
        "I",
        "cLCB7",
        "FY-MAX",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "58",
        "1",
        "I",
        "cLCB7",
        "FY-MIN",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "59",
        "1",
        "I",
        "cLCB7",
        "FZ-MAX",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "60",
        "1",
        "I",
        "cLCB7",
        "FZ-MIN",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "61",
        "1",
        "I",
        "cLCB7",
        "MX-MAX",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "62",
        "1",
        "I",
        "cLCB7",
        "MX-MIN",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "63",
        "1",
        "I",
        "cLCB7",
        "MY-MAX",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "64",
        "1",
        "I",
        "cLCB7",
        "MY-MIN",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "65",
        "1",
        "I",
        "cLCB7",
        "MZ-MAX",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "66",
        "1",
        "I",
        "cLCB7",
        "MZ-MIN",
        "-45781.8338",
        "193.6172",
        "11612.6819",
        "130868.0151",
        "-222915.3155",
        "2075.6920"
      ],
      [
        "67",
        "1",
        "I",
        "cLCB8",
        "FX-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "68",
        "1",
        "I",
        "cLCB8",
        "FX-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "69",
        "1",
        "I",
        "cLCB8",
        "FY-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "70",
        "1",
        "I",
        "cLCB8",
        "FY-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "71",
        "1",
        "I",
        "cLCB8",
        "FZ-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "72",
        "1",
        "I",
        "cLCB8",
        "FZ-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "73",
        "1",
        "I",
        "cLCB8",
        "MX-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "74",
        "1",
        "I",
        "cLCB8",
        "MX-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "75",
        "1",
        "I",
        "cLCB8",
        "MY-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "76",
        "1",
        "I",
        "cLCB8",
        "MY-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "77",
        "1",
        "I",
        "cLCB8",
        "MZ-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "78",
        "1",
        "I",
        "cLCB8",
        "MZ-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "79",
        "1",
        "I",
        "cLCB9",
        "FX-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "80",
        "1",
        "I",
        "cLCB9",
        "FX-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "81",
        "1",
        "I",
        "cLCB9",
        "FY-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "82",
        "1",
        "I",
        "cLCB9",
        "FY-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "83",
        "1",
        "I",
        "cLCB9",
        "FZ-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "84",
        "1",
        "I",
        "cLCB9",
        "FZ-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "85",
        "1",
        "I",
        "cLCB9",
        "MX-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "86",
        "1",
        "I",
        "cLCB9",
        "MX-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "87",
        "1",
        "I",
        "cLCB9",
        "MY-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "88",
        "1",
        "I",
        "cLCB9",
        "MY-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "89",
        "1",
        "I",
        "cLCB9",
        "MZ-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "90",
        "1",
        "I",
        "cLCB9",
        "MZ-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "91",
        "1",
        "I",
        "cLCB10",
        "FX-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "92",
        "1",
        "I",
        "cLCB10",
        "FX-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "93",
        "1",
        "I",
        "cLCB10",
        "FY-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "94",
        "1",
        "I",
        "cLCB10",
        "FY-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "95",
        "1",
        "I",
        "cLCB10",
        "FZ-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "96",
        "1",
        "I",
        "cLCB10",
        "FZ-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "97",
        "1",
        "I",
        "cLCB10",
        "MX-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "98",
        "1",
        "I",
        "cLCB10",
        "MX-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "99",
        "1",
        "I",
        "cLCB10",
        "MY-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "100",
        "1",
        "I",
        "cLCB10",
        "MY-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "101",
        "1",
        "I",
        "cLCB10",
        "MZ-MAX",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "102",
        "1",
        "I",
        "cLCB10",
        "MZ-MIN",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "103",
        "1",
        "I",
        "cLCB11",
        "-",
        "-88309.1624",
        "-22.2864",
        "17729.1771",
        "130868.2201",
        "-244229.2003",
        "1693.2381"
      ],
      [
        "104",
        "1",
        "I",
        "cLCB12",
        "FX-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "105",
        "1",
        "I",
        "cLCB12",
        "FX-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "106",
        "1",
        "I",
        "cLCB12",
        "FY-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "107",
        "1",
        "I",
        "cLCB12",
        "FY-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "108",
        "1",
        "I",
        "cLCB12",
        "FZ-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "109",
        "1",
        "I",
        "cLCB12",
        "FZ-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "110",
        "1",
        "I",
        "cLCB12",
        "MX-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "111",
        "1",
        "I",
        "cLCB12",
        "MX-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "112",
        "1",
        "I",
        "cLCB12",
        "MY-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "113",
        "1",
        "I",
        "cLCB12",
        "MY-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "114",
        "1",
        "I",
        "cLCB12",
        "MZ-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "115",
        "1",
        "I",
        "cLCB12",
        "MZ-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "116",
        "1",
        "I",
        "cLCB13",
        "FX-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "117",
        "1",
        "I",
        "cLCB13",
        "FX-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "118",
        "1",
        "I",
        "cLCB13",
        "FY-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "119",
        "1",
        "I",
        "cLCB13",
        "FY-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "120",
        "1",
        "I",
        "cLCB13",
        "FZ-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "121",
        "1",
        "I",
        "cLCB13",
        "FZ-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "122",
        "1",
        "I",
        "cLCB13",
        "MX-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "123",
        "1",
        "I",
        "cLCB13",
        "MX-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "124",
        "1",
        "I",
        "cLCB13",
        "MY-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "125",
        "1",
        "I",
        "cLCB13",
        "MY-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "126",
        "1",
        "I",
        "cLCB13",
        "MZ-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "127",
        "1",
        "I",
        "cLCB13",
        "MZ-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "128",
        "1",
        "J",
        "t1",
        "-",
        "-522.3250",
        "160.5134",
        "5899.0110",
        "127261.6960",
        "-214786.0960",
        "145.8097"
      ],
      [
        "129",
        "1",
        "J",
        "t2",
        "-",
        "-43374.5280",
        "-24.0405",
        "4531.7890",
        "-660.3849",
        "-49394.5000",
        "896.5821"
      ],
      [
        "130",
        "1",
        "J",
        "t3",
        "-",
        "-1.5914",
        "0.4888",
        "17.0109",
        "386.9365",
        "-653.7204",
        "0.4450"
      ],
      [
        "131",
        "1",
        "J",
        "t4",
        "-",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "132",
        "1",
        "J",
        "cLCB1",
        "FX-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "133",
        "1",
        "J",
        "cLCB1",
        "FX-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "134",
        "1",
        "J",
        "cLCB1",
        "FY-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "135",
        "1",
        "J",
        "cLCB1",
        "FY-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "136",
        "1",
        "J",
        "cLCB1",
        "FZ-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "137",
        "1",
        "J",
        "cLCB1",
        "FZ-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "138",
        "1",
        "J",
        "cLCB1",
        "MX-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "139",
        "1",
        "J",
        "cLCB1",
        "MX-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "140",
        "1",
        "J",
        "cLCB1",
        "MY-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "141",
        "1",
        "J",
        "cLCB1",
        "MY-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "142",
        "1",
        "J",
        "cLCB1",
        "MZ-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "143",
        "1",
        "J",
        "cLCB1",
        "MZ-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "144",
        "1",
        "J",
        "cLCB2",
        "FX-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "145",
        "1",
        "J",
        "cLCB2",
        "FX-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "146",
        "1",
        "J",
        "cLCB2",
        "FY-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "147",
        "1",
        "J",
        "cLCB2",
        "FY-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "148",
        "1",
        "J",
        "cLCB2",
        "FZ-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "149",
        "1",
        "J",
        "cLCB2",
        "FZ-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "150",
        "1",
        "J",
        "cLCB2",
        "MX-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "151",
        "1",
        "J",
        "cLCB2",
        "MX-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "152",
        "1",
        "J",
        "cLCB2",
        "MY-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "153",
        "1",
        "J",
        "cLCB2",
        "MY-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "154",
        "1",
        "J",
        "cLCB2",
        "MZ-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "155",
        "1",
        "J",
        "cLCB2",
        "MZ-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "156",
        "1",
        "J",
        "cLCB3",
        "-",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "157",
        "1",
        "J",
        "cLCB4",
        "-",
        "-44494.6676",
        "168.4733",
        "13792.7091",
        "196476.0250",
        "-382789.3987",
        "1580.1629"
      ],
      [
        "158",
        "1",
        "J",
        "cLCB5",
        "FX-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "159",
        "1",
        "J",
        "cLCB5",
        "FX-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "160",
        "1",
        "J",
        "cLCB5",
        "FY-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "161",
        "1",
        "J",
        "cLCB5",
        "FY-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "162",
        "1",
        "J",
        "cLCB5",
        "FZ-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "163",
        "1",
        "J",
        "cLCB5",
        "FZ-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "164",
        "1",
        "J",
        "cLCB5",
        "MX-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "165",
        "1",
        "J",
        "cLCB5",
        "MX-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "166",
        "1",
        "J",
        "cLCB5",
        "MY-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "167",
        "1",
        "J",
        "cLCB5",
        "MY-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "168",
        "1",
        "J",
        "cLCB5",
        "MZ-MAX",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "169",
        "1",
        "J",
        "cLCB5",
        "MZ-MIN",
        "-44359.9109",
        "127.0693",
        "12267.4837",
        "163651.0782",
        "-327377.0723",
        "1542.5296"
      ],
      [
        "170",
        "1",
        "J",
        "cLCB6",
        "FX-MAX",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "171",
        "1",
        "J",
        "cLCB6",
        "FX-MIN",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "172",
        "1",
        "J",
        "cLCB6",
        "FY-MAX",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "173",
        "1",
        "J",
        "cLCB6",
        "FY-MIN",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "174",
        "1",
        "J",
        "cLCB6",
        "FZ-MAX",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "175",
        "1",
        "J",
        "cLCB6",
        "FZ-MIN",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "176",
        "1",
        "J",
        "cLCB6",
        "MX-MAX",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "177",
        "1",
        "J",
        "cLCB6",
        "MX-MIN",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "178",
        "1",
        "J",
        "cLCB6",
        "MY-MAX",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "179",
        "1",
        "J",
        "cLCB6",
        "MY-MIN",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "180",
        "1",
        "J",
        "cLCB6",
        "MZ-MAX",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "181",
        "1",
        "J",
        "cLCB6",
        "MZ-MIN",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "182",
        "1",
        "J",
        "cLCB7",
        "FX-MAX",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "183",
        "1",
        "J",
        "cLCB7",
        "FX-MIN",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "184",
        "1",
        "J",
        "cLCB7",
        "FY-MAX",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "185",
        "1",
        "J",
        "cLCB7",
        "FY-MIN",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "186",
        "1",
        "J",
        "cLCB7",
        "FZ-MAX",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "187",
        "1",
        "J",
        "cLCB7",
        "FZ-MIN",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "188",
        "1",
        "J",
        "cLCB7",
        "MX-MAX",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "189",
        "1",
        "J",
        "cLCB7",
        "MX-MIN",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "190",
        "1",
        "J",
        "cLCB7",
        "MY-MAX",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "191",
        "1",
        "J",
        "cLCB7",
        "MY-MIN",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "192",
        "1",
        "J",
        "cLCB7",
        "MZ-MAX",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "193",
        "1",
        "J",
        "cLCB7",
        "MZ-MIN",
        "-44268.5178",
        "193.6172",
        "10742.2567",
        "130826.1480",
        "-271964.7436",
        "1219.7562"
      ],
      [
        "194",
        "1",
        "J",
        "cLCB8",
        "FX-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "195",
        "1",
        "J",
        "cLCB8",
        "FX-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "196",
        "1",
        "J",
        "cLCB8",
        "FY-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "197",
        "1",
        "J",
        "cLCB8",
        "FY-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "198",
        "1",
        "J",
        "cLCB8",
        "FZ-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "199",
        "1",
        "J",
        "cLCB8",
        "FZ-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "200",
        "1",
        "J",
        "cLCB8",
        "MX-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "201",
        "1",
        "J",
        "cLCB8",
        "MX-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "202",
        "1",
        "J",
        "cLCB8",
        "MY-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "203",
        "1",
        "J",
        "cLCB8",
        "MY-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "204",
        "1",
        "J",
        "cLCB8",
        "MZ-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "205",
        "1",
        "J",
        "cLCB8",
        "MZ-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "206",
        "1",
        "J",
        "cLCB9",
        "FX-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "207",
        "1",
        "J",
        "cLCB9",
        "FX-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "208",
        "1",
        "J",
        "cLCB9",
        "FY-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "209",
        "1",
        "J",
        "cLCB9",
        "FY-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "210",
        "1",
        "J",
        "cLCB9",
        "FZ-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "211",
        "1",
        "J",
        "cLCB9",
        "FZ-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "212",
        "1",
        "J",
        "cLCB9",
        "MX-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "213",
        "1",
        "J",
        "cLCB9",
        "MX-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "214",
        "1",
        "J",
        "cLCB9",
        "MY-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "215",
        "1",
        "J",
        "cLCB9",
        "MY-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "216",
        "1",
        "J",
        "cLCB9",
        "MZ-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "217",
        "1",
        "J",
        "cLCB9",
        "MZ-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "218",
        "1",
        "J",
        "cLCB10",
        "FX-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "219",
        "1",
        "J",
        "cLCB10",
        "FX-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "220",
        "1",
        "J",
        "cLCB10",
        "FY-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "221",
        "1",
        "J",
        "cLCB10",
        "FY-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "222",
        "1",
        "J",
        "cLCB10",
        "FZ-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "223",
        "1",
        "J",
        "cLCB10",
        "FZ-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "224",
        "1",
        "J",
        "cLCB10",
        "MX-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "225",
        "1",
        "J",
        "cLCB10",
        "MX-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "226",
        "1",
        "J",
        "cLCB10",
        "MY-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "227",
        "1",
        "J",
        "cLCB10",
        "MY-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "228",
        "1",
        "J",
        "cLCB10",
        "MZ-MAX",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "229",
        "1",
        "J",
        "cLCB10",
        "MZ-MIN",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "230",
        "1",
        "J",
        "cLCB11",
        "-",
        "-85347.9024",
        "-22.2864",
        "15360.8859",
        "130826.2947",
        "-316661.1524",
        "1791.6390"
      ],
      [
        "231",
        "1",
        "J",
        "cLCB12",
        "FX-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "232",
        "1",
        "J",
        "cLCB12",
        "FX-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "233",
        "1",
        "J",
        "cLCB12",
        "FY-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "234",
        "1",
        "J",
        "cLCB12",
        "FY-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "235",
        "1",
        "J",
        "cLCB12",
        "FZ-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "236",
        "1",
        "J",
        "cLCB12",
        "FZ-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "237",
        "1",
        "J",
        "cLCB12",
        "MX-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "238",
        "1",
        "J",
        "cLCB12",
        "MX-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "239",
        "1",
        "J",
        "cLCB12",
        "MY-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "240",
        "1",
        "J",
        "cLCB12",
        "MY-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "241",
        "1",
        "J",
        "cLCB12",
        "MZ-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "242",
        "1",
        "J",
        "cLCB12",
        "MZ-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "243",
        "1",
        "J",
        "cLCB13",
        "FX-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "244",
        "1",
        "J",
        "cLCB13",
        "FX-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "245",
        "1",
        "J",
        "cLCB13",
        "FY-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "246",
        "1",
        "J",
        "cLCB13",
        "FY-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "247",
        "1",
        "J",
        "cLCB13",
        "FZ-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "248",
        "1",
        "J",
        "cLCB13",
        "FZ-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "249",
        "1",
        "J",
        "cLCB13",
        "MX-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "250",
        "1",
        "J",
        "cLCB13",
        "MX-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "251",
        "1",
        "J",
        "cLCB13",
        "MY-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "252",
        "1",
        "J",
        "cLCB13",
        "MY-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "253",
        "1",
        "J",
        "cLCB13",
        "MZ-MAX",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "254",
        "1",
        "J",
        "cLCB13",
        "MZ-MIN",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "TEST",
    "TABLE_TYPE": "PSC_DGN_FORCE",
    "COMPONENTS": [
      "Elem",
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
    "PARTS": [
      "PartI",
      "PartJ"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        1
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

## 13. `TABLE` · `PSC_STRESS_CS` — Check stress for cross section at a construction stage（施工階段斷面應力檢核）<a id="table-psc_stress_cs"></a>

> **功能** 查詢各施工階段斷面的應力檢核結果。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/TABLE
```

### Active Methods

`POST` · `GET` · `DELETE` · `PUT`

### Specifications

**原文** [英文 58334071429401](https://support.midasuser.com/hc/en-us/articles/58334071429401)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string |  | Optional |
| 2 | [General] 表格類型 · 施工階段斷面應力檢核: "PSC_STRESS_CS" · 施工階段斷面應力檢核（虛擬梁）: "PSC_STRESS_CS_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 4 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 4.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 4.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 4.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 4.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 5 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 5.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 5.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 6 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 7 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 7.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 7.2 | └ [General] 指定 ID 範圍（例如 '1to160'） | `"TO"` | string | - | Optional |
| 8 | [General] 單元部位 | `"PARTS"` | array | ["All"] | Optional |
| 9 | [General] 受壓/受拉 | `"COMP_TENS"` | array | ["All"] | Optional |
| 10 | [General] 主梁/板 · 主梁: "girder" · 板: "slab" | `"GIRDER_SLAB"` | string | girder | Optional |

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
          "description": "PSC Stress Result Table Type",
          "enum": [
            "PSC_STRESS_CS",
            "PSC_STRESS_CS_VBEAM"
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
              "Elem",
              "Part",
              "Girder/Slab",
              "Comp./Tens.",
              "Stage",
              "CHK",
              "FT",
              "FB",
              "FTL",
              "FBL",
              "FTR",
              "FBR",
              "FMAX",
              "ALW"
            ]
          }
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Element No. Input",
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
              "PartJ"
            ]
          },
          "default": [
            "All"
          ]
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
          },
          "default": [
            "All"
          ]
        },
        "GIRDER_SLAB": {
          "type": "string",
          "description": "Girder or Slab Selection",
          "default": "girder",
          "enum": [
            "girder",
            "slab"
          ]
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `TEST` — `Index`, `Elem`, `Part`, `Girder/Slab`, `Comp./Tens.`, `Stage`, `FT`, `FB`, `FTL`, `FBL`, `FTR`, `FBR`, `FMAX`, `ALW`

### Request / Response JSON

**請求 — PSC_STRESS_CS**

```json
{
  "Argument": {
    "TABLE_NAME": "TEST",
    "TABLE_TYPE": "PSC_STRESS_CS",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Girder/Slab",
      "Comp./Tens.",
      "Stage",
      "FT",
      "FB",
      "FTL",
      "FBL",
      "FTR",
      "FBR",
      "FMAX",
      "ALW"
    ],
    "PARTS": [
      "PartI"
    ],
    "COMP_TENS": [
      "Tension",
      "Compression"
    ],
    "NODE_ELEMS": {
      "TO": "1to3"
    }
  }
}
```

**請求 — PSC_STRESS_CS_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "TEST",
    "TABLE_TYPE": "PSC_STRESS_CS_VBEAM",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Girder/Slab",
      "Comp./Tens.",
      "Stage",
      "FT",
      "FB",
      "FTL",
      "FBL",
      "FTR",
      "FBR",
      "FMAX",
      "ALW"
    ],
    "PARTS": [
      "PartI"
    ],
    "COMP_TENS": [
      "Tension",
      "Compression"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        201
      ]
    }
  }
}
```

**回應 — PSC_STRESS_CS**

```json
{
  "TEST": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Girder/Slab",
      "Comp./Tens.",
      "Stage",
      "FT",
      "FB",
      "FTL",
      "FBL",
      "FTR",
      "FBR",
      "FMAX",
      "ALW"
    ],
    "DATA": [
      [
        "1",
        "1",
        "I[3]",
        "Girder(PSC)",
        "Compression",
        "CS1",
        "3751.3677",
        "12246.9260",
        "3751.1188",
        "12246.7940",
        "3751.6170",
        "12247.0580",
        "12247.0580",
        "26000.0000"
      ],
      [
        "2",
        "1",
        "I[3]",
        "Girder(PSC)",
        "Tension",
        "CS1",
        "3751.3677",
        "12246.9260",
        "3751.1188",
        "12246.7940",
        "3751.6170",
        "12247.0580",
        "3751.1188",
        "-3985.6650"
      ],
      [
        "3",
        "2",
        "I[5]",
        "Girder(PSC)",
        "Compression",
        "CS1",
        "-249.7975",
        "17570.0600",
        "-250.0384",
        "17569.9320",
        "-249.5570",
        "17570.1880",
        "17570.1880",
        "26000.0000"
      ],
      [
        "4",
        "2",
        "I[5]",
        "Girder(PSC)",
        "Tension",
        "CS2",
        "-322.5890",
        "17131.6785",
        "-373.7556",
        "17104.5900",
        "-271.4219",
        "17158.7680",
        "-373.7556",
        "-1378.9519"
      ],
      [
        "5",
        "3",
        "I[4]",
        "Girder(PSC)",
        "Compression",
        "CS1",
        "-2662.2040",
        "20678.9410",
        "-2662.4385",
        "20678.8180",
        "-2661.9700",
        "20679.0660",
        "20679.0660",
        "26000.0000"
      ],
      [
        "6",
        "3",
        "I[4]",
        "Girder(PSC)",
        "Tension",
        "CS2",
        "-2684.2205",
        "20212.5085",
        "-2729.2760",
        "20188.6560",
        "-2639.1658",
        "20236.3600",
        "-2729.2760",
        "-1378.9519"
      ]
    ]
  }
}
```

**回應 — PSC_STRESS_CS_VBEAM**

```json
{
  "TEST": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Girder/Slab",
      "Comp./Tens.",
      "Stage",
      "FT",
      "FB",
      "FTL",
      "FBL",
      "FTR",
      "FBR",
      "FMAX",
      "ALW"
    ],
    "DATA": [
      [
        "1",
        "201",
        "I",
        "Girder(Composite)",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "2",
        "201",
        "I",
        "Girder(Composite)",
        "-",
        "-",
        "-",
        "-",
        "-",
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

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "TEST",
    "TABLE_TYPE": "PSC_STRESS_CS",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Girder/Slab",
      "Comp./Tens.",
      "Stage",
      "FT",
      "FB",
      "FTL",
      "FBL",
      "FTR",
      "FBR",
      "FMAX",
      "ALW"
    ],
    "PARTS": [
      "PartI"
    ],
    "COMP_TENS": [
      "Tension",
      "Compression"
    ],
    "NODE_ELEMS": {
      "TO": "1to3"
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 14. `TABLE` · `PSC_STRESS_TENDON` — Check tensile stress for Prestressing tendons（預力鋼束拉應力檢核）<a id="table-psc_stress_tendon"></a>

> **功能** 查詢預力鋼束的拉應力檢核結果。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 58337271509017](https://support.midasuser.com/hc/en-us/articles/58337271509017)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string |  | Optional |
| 2 | [General] 表格類型 · 預力鋼束拉應力檢核: "PSC_STRESS_TENDON" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 4 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 4.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 4.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 4.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 4.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 5 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 5.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 5.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 6 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 7 | [General] 鋼束選擇 | `"TENDON"` | object | - | Optional |
| 7.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 7.2 | └ [General] 指定 ID 範圍（例如 '1to160'） | `"TO"` | string | - | Optional |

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
          "description": "Check Tensile Stress for Prestressing Tendons - Result Table Type",
          "enum": [
            "PSC_STRESS_TENDON"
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
              "Tendon",
              "FDL1",
              "FDL2",
              "FLL1",
              "AFDL1",
              "AFDL2",
              "AFLL1"
            ]
          }
        },
        "TENDON": {
          "type": "object",
          "description": "Tendon Number",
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
            }
          }
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `test` — `Index`, `FDL1`, `FDL2`, `FLL1`, `AFDL1`, `AFDL2`, `AFLL1`

### Request / Response JSON

**請求**

```json
{
  "Argument": {
    "TABLE_TYPE": "PSC_STRESS_TENDON",
    "TABLE_NAME": "test",
    "COMPONENTS": [
      "FDL1",
      "FDL2",
      "FLL1",
      "AFDL1",
      "AFDL2",
      "AFLL1"
    ],
    "TENDON": {
      "KEYS": [
        1
      ]
    }
  }
}
```

**回應**

```json
{
  "test": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "FDL1",
      "FDL2",
      "FLL1",
      "AFDL1",
      "AFDL2",
      "AFLL1"
    ],
    "DATA": [
      [
        "1",
        "1135758.6930",
        "1262391.6367",
        "1224976.1691",
        "1302000.0000",
        "1376400.0000",
        "1264000.0000"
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_TYPE": "PSC_STRESS_TENDON",
    "TABLE_NAME": "test",
    "COMPONENTS": [
      "FDL1",
      "FDL2",
      "FLL1",
      "AFDL1",
      "AFDL2",
      "AFLL1"
    ],
    "TENDON": {
      "KEYS": [
        1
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

## 15. `TABLE` · `PSC_STRESS_SERVICE` — Check stress for cross section at service loads（使用載重下斷面應力檢核）<a id="table-psc_stress_service"></a>

> **功能** 查詢使用載重下的斷面應力檢核結果。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 58334269624601](https://support.midasuser.com/hc/en-us/articles/58334269624601)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string |  | Optional |
| 2 | [General] 表格類型 · 使用載重下斷面應力檢核: "PSC_STRESS_SERVICE" · 使用載重下斷面應力檢核（虛擬梁）: "PSC_STRESS_SERVICE_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 4 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 4.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 4.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 4.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 4.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 5 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 5.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 5.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 6 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 7 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 7.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 7.2 | └ [General] 指定 ID 範圍（例如 '1to160'） | `"TO"` | string | - | Optional |
| 8 | [General] 單元部位 | `"PARTS"` | array | ["All"] | Optional |
| 9 | [General] 受壓/受拉 | `"COMP_TENS"` | array | ["All"] | Optional |
| 10 | [General] 主梁/板 · 主梁: "girder" · 板: "slab" | `"GIRDER_SLAB"` | string | girder | Optional |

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
          "description": "Check Stress for Cross Section at a service loads - Result Table Type",
          "enum": [
            "PSC_STRESS_SERVICE",
            "PSC_STRESS_SERVICE_VBEAM"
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
              "Elem",
              "Part",
              "Girder/Slab",
              "Comp./Tens.",
              "LComName",
              "Type",
              "CHK",
              "FT",
              "FB",
              "FTL",
              "FBL",
              "FTR",
              "FBR",
              "FMAX",
              "ALW"
            ]
          }
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Element No. Input",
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
              "PartJ"
            ]
          },
          "default": [
            "All"
          ]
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
          },
          "default": [
            "All"
          ]
        },
        "GIRDER_SLAB": {
          "type": "string",
          "description": "Girder or Slab Selection",
          "default": "girder",
          "enum": [
            "girder",
            "slab"
          ]
        }
      }
    }
  }
}
```

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `test` — `Index`, `Elem`, `Part`, `Girder/Slab`, `Comp./Tens.`, `LComName`, `Type`, `CHK`, `FT`, `FB`, `FTL`, `FBL`, `FTR`, `FBR`, `FMAX`, `ALW`

### Request / Response JSON

**請求 — PSC_STRESS_SERVICE**

```json
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_STRESS_SERVICE",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Girder/Slab",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "FT",
      "FB",
      "FTL",
      "FBL",
      "FTR",
      "FBR",
      "FMAX",
      "ALW"
    ],
    "PARTS": [
      "PartI"
    ],
    "COMP_TENS": [
      "Compression",
      "Tension"
    ],
    "NODE_ELEMS": {
      "TO": "1to3"
    }
  }
}
```

**請求 — PSC_STRESS_SERVICE_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_STRESS_SERVICE_VBEAM",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Girder/Slab",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "FT",
      "FB",
      "FTL",
      "FBL",
      "FTR",
      "FBR",
      "FMAX",
      "ALW"
    ],
    "PARTS": [
      "PartI"
    ],
    "COMP_TENS": [
      "Compression",
      "Tension"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        201
      ]
    }
  }
}
```

**回應 — PSC_STRESS_SERVICE**

```json
{
  "test": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Girder/Slab",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "FT",
      "FB",
      "FTL",
      "FBL",
      "FTR",
      "FBR",
      "FMAX",
      "ALW"
    ],
    "DATA": [
      [
        "1",
        "1",
        "I[1]",
        "Girder(PSC)",
        "Compression",
        "cLCB3",
        "-",
        "OK",
        "238.4914",
        "634.0510",
        "238.4915",
        "634.0511",
        "238.4915",
        "634.0511",
        "634.0511",
        "18000.0000"
      ],
      [
        "2",
        "1",
        "I[1]",
        "Girder(PSC)",
        "Tension",
        "cLCB4",
        "-",
        "OK",
        "238.4914",
        "634.0510",
        "238.4915",
        "634.0511",
        "238.4915",
        "634.0511",
        "238.4914",
        "-1574.3377"
      ],
      [
        "3",
        "2",
        "I[2]",
        "Girder(PSC)",
        "Compression",
        "cLCB3",
        "-",
        "OK",
        "2087.5340",
        "-2332.7193",
        "2087.5340",
        "-2332.7193",
        "2087.5340",
        "-2332.7193",
        "2087.5340",
        "18000.0000"
      ],
      [
        "4",
        "2",
        "I[2]",
        "Girder(PSC)",
        "Tension",
        "cLCB4",
        "-",
        "NG",
        "2087.5340",
        "-2332.7193",
        "2087.5340",
        "-2332.7193",
        "2087.5340",
        "-2332.7193",
        "-2332.7193",
        "-1574.3377"
      ],
      [
        "5",
        "3",
        "I[3]",
        "Girder(PSC)",
        "Compression",
        "cLCB3",
        "-",
        "OK",
        "3146.8461",
        "-4020.8716",
        "3146.8461",
        "-4020.8716",
        "3146.8461",
        "-4020.8716",
        "3146.8461",
        "18000.0000"
      ],
      [
        "6",
        "3",
        "I[3]",
        "Girder(PSC)",
        "Tension",
        "cLCB4",
        "-",
        "NG",
        "3146.8461",
        "-4020.8716",
        "3146.8461",
        "-4020.8716",
        "3146.8461",
        "-4020.8716",
        "-4020.8716",
        "-1574.3377"
      ]
    ]
  }
}
```

**回應 — PSC_STRESS_SERVICE_VBEAM**

```json
{
  "test": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Girder/Slab",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "FT",
      "FB",
      "FTL",
      "FBL",
      "FTR",
      "FBR",
      "FMAX",
      "ALW"
    ],
    "DATA": [
      [
        "1",
        "201",
        "I",
        "Girder(Composite)",
        "Compression",
        "cLCB2",
        "-",
        "OK",
        "-0.0000",
        "-0.0000",
        "718.8343",
        "-593.0222",
        "729.3292",
        "-593.0222",
        "729.3292",
        "18000.0000"
      ],
      [
        "2",
        "201",
        "I",
        "Girder(Composite)",
        "Tension",
        "cLCB3",
        "-",
        "OK",
        "-0.0000",
        "-0.0000",
        "718.8343",
        "-593.0222",
        "729.3292",
        "-593.0222",
        "-593.0222",
        "-1574.3377"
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_STRESS_SERVICE",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Girder/Slab",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "FT",
      "FB",
      "FTL",
      "FBL",
      "FTR",
      "FBR",
      "FMAX",
      "ALW"
    ],
    "PARTS": [
      "PartI"
    ],
    "COMP_TENS": [
      "Compression",
      "Tension"
    ],
    "NODE_ELEMS": {
      "TO": "1to3"
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 16. `TABLE` · `PSC_PRINCIPAL_CS` — Principal stress at a construction stage（施工階段主應力）<a id="table-psc_principal_cs"></a>

> **功能** 查詢各施工階段斷面的主應力結果。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 58332500765849](https://support.midasuser.com/hc/en-us/articles/58332500765849)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string |  | Optional |
| 2 | [General] 表格類型 · 施工階段主應力: "PSC_PRINCIPAL_CS" · 施工階段主應力（虛擬梁）: "PSC_PRINCIPAL_CS_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 4 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 4.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 4.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 4.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 4.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 5 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 5.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 5.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 6 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 7 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 7.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 7.2 | └ [General] 指定 ID 範圍（例如 '1to160'） | `"TO"` | string | - | Optional |
| 8 | [General] 單元部位 | `"PARTS"` | array | ["All"] | Optional |
| 9 | [General] 受壓/受拉 | `"COMP_TENS"` | array | ["All"] | Optional |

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
          "description": "Principal stress at a construction stage",
          "enum": [
            "PSC_PRINCIPAL_CS",
            "PSC_PRINCIPAL_CS_VBEAM"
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
              "Elem",
              "Part",
              "Comp./Tens.",
              "Stage",
              "CHK",
              "Sig_P1",
              "Sig_P2",
              "Sig_P3",
              "Sig_P4",
              "Sig_P5",
              "Sig_P6",
              "Sig_P7",
              "Sig_P8",
              "Sig_P9",
              "Sig_P10",
              "Sig_MAX",
              "Sig_AP"
            ]
          }
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Element No. Input",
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
              "PartJ"
            ]
          },
          "default": [
            "All"
          ]
        },
        "COMP_TENS": {
          "type": "array",
          "description": "Compression or Tension Stress",
          "items": {
            "type": "string",
            "enum": [
              "Tension"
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

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `test` — `Index`, `Elem`, `Part`, `Comp./Tens.`, `Stage`, `CHK`, `Sig_P1`, `Sig_P2`, `Sig_P3`, `Sig_P4`, `Sig_P5`, `Sig_P6`, `Sig_P7`, `Sig_P8`, `Sig_P9`, `Sig_P10`, `Sig_MAX`, `Sig_AP`

### Request / Response JSON

**請求 — PSC_PRINCIPAL_CS**

```json
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_PRINCIPAL_CS",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Comp./Tens.",
      "Stage",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "PARTS": [
      "PartJ"
    ],
    "COMP_TENS": [
      "Tension"
    ],
    "NODE_ELEMS": {
      "TO": "1to3"
    }
  }
}
```

**請求 — PSC_PRINCIPAL_CS_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_PRINCIPAL_CS_VBEAM",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Comp./Tens.",
      "Stage",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "PARTS": [
      "PartJ"
    ],
    "COMP_TENS": [
      "Tension"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        201
      ]
    }
  }
}
```

**回應 — PSC_PRINCIPAL_CS**

```json
{
  "test": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Comp./Tens.",
      "Stage",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "DATA": [
      [
        "1",
        "1",
        "I[3]",
        "Tension",
        "CS1",
        "OK",
        "-0.0000",
        "-0.0000",
        "-0.0000",
        "-0.0000",
        "-801.6216",
        "-801.6145",
        "-1219.4860",
        "-1219.4793",
        "-530.5488",
        "-530.5564",
        "-1219.4860",
        "-1826.7631"
      ],
      [
        "2",
        "1",
        "I[3]",
        "Tension",
        "CS1",
        "OK",
        "-0.0000",
        "-0.0000",
        "-0.0000",
        "-0.0000",
        "-801.6216",
        "-801.6145",
        "-1219.4860",
        "-1219.4793",
        "-530.5488",
        "-530.5564",
        "-1219.4860",
        "-1826.7631"
      ],
      [
        "3",
        "1",
        "J[5]",
        "Tension",
        "CS2",
        "OK",
        "-349.3734",
        "-299.4497",
        "-0.0191",
        "-0.0191",
        "-769.0312",
        "-791.1918",
        "-743.7100",
        "-761.7593",
        "-223.1049",
        "-231.5367",
        "-791.1918",
        "-1826.7631"
      ],
      [
        "4",
        "1",
        "J[5]",
        "Tension",
        "CS2",
        "OK",
        "-349.3734",
        "-299.4497",
        "-0.0191",
        "-0.0191",
        "-769.0312",
        "-791.1918",
        "-743.7100",
        "-761.7593",
        "-223.1049",
        "-231.5367",
        "-791.1918",
        "-1826.7631"
      ],
      [
        "5",
        "2",
        "I[5]",
        "Tension",
        "CS2",
        "OK",
        "-374.5124",
        "-272.4621",
        "-0.0165",
        "-0.0166",
        "-769.1347",
        "-783.0025",
        "-741.4659",
        "-755.1232",
        "-222.1546",
        "-229.5137",
        "-783.0025",
        "-1826.7631"
      ],
      [
        "6",
        "2",
        "I[5]",
        "Tension",
        "CS2",
        "OK",
        "-374.5124",
        "-272.4621",
        "-0.0165",
        "-0.0166",
        "-769.1347",
        "-783.0025",
        "-741.4659",
        "-755.1232",
        "-222.1546",
        "-229.5137",
        "-783.0025",
        "-1826.7631"
      ],
      [
        "7",
        "2",
        "J[4]",
        "Tension",
        "CS2",
        "NG",
        "-2715.5849",
        "-2655.3847",
        "-0.0140",
        "-0.0140",
        "-1091.4839",
        "-1110.2810",
        "-714.9782",
        "-730.9582",
        "-181.3549",
        "-187.9516",
        "-2715.5849",
        "-1826.7631"
      ],
      [
        "8",
        "2",
        "J[4]",
        "Tension",
        "CS2",
        "NG",
        "-2715.5849",
        "-2655.3847",
        "-0.0140",
        "-0.0140",
        "-1091.4839",
        "-1110.2810",
        "-714.9782",
        "-730.9582",
        "-181.3549",
        "-187.9516",
        "-2715.5849",
        "-1826.7631"
      ],
      [
        "9",
        "3",
        "I[4]",
        "Tension",
        "CS2",
        "NG",
        "-2729.3504",
        "-2639.2427",
        "-0.0100",
        "-0.0101",
        "-1090.6490",
        "-1098.2308",
        "-712.0669",
        "-723.4036",
        "-180.5708",
        "-185.9027",
        "-2729.3504",
        "-1826.7631"
      ],
      [
        "10",
        "3",
        "I[4]",
        "Tension",
        "CS2",
        "NG",
        "-2729.3504",
        "-2639.2427",
        "-0.0100",
        "-0.0101",
        "-1090.6490",
        "-1098.2308",
        "-712.0669",
        "-723.4036",
        "-180.5708",
        "-185.9027",
        "-2729.3504",
        "-1826.7631"
      ],
      [
        "11",
        "3",
        "J[7]",
        "Tension",
        "CS2",
        "NG",
        "-4930.6572",
        "-4869.3977",
        "-0.0088",
        "-0.0088",
        "-1367.4143",
        "-1374.0560",
        "-477.8365",
        "-489.5011",
        "-102.1837",
        "-106.2005",
        "-4930.6572",
        "-1826.7631"
      ],
      [
        "12",
        "3",
        "J[7]",
        "Tension",
        "CS2",
        "NG",
        "-4930.6572",
        "-4869.3977",
        "-0.0088",
        "-0.0088",
        "-1367.4143",
        "-1374.0560",
        "-477.8365",
        "-489.5011",
        "-102.1837",
        "-106.2005",
        "-4930.6572",
        "-1826.7631"
      ]
    ]
  }
}
```

**回應 — PSC_PRINCIPAL_CS_VBEAM**

```json
{
  "test": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Comp./Tens.",
      "Stage",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "DATA": [
      [
        "1",
        "201",
        "J",
        "Tension",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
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

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_PRINCIPAL_CS",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Comp./Tens.",
      "Stage",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "PARTS": [
      "PartJ"
    ],
    "COMP_TENS": [
      "Tension"
    ],
    "NODE_ELEMS": {
      "TO": "1to3"
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```

### 補充原文 — PSC_PRINCIPAL_CS<a id="psc-principal-cs"></a>

**原文** [英文 58336859751193](https://support.midasuser.com/hc/en-us/articles/58336859751193)

**原文 Active Methods** `POST`

> ⚠️ 目錄中鏈接的文章同時提供一般構件和虛擬梁的範例。該文章的 Schema 中有 `Argument.NODE_ELEMS.STRUCTURE_GROUP_NAME`，因此在下方單獨列出。

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件映射，每個鍵是字符串標識符。 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 回應中輸出的表格標題 | `"TABLE_NAME"` | string | "" | Optional |
| 2 | [General] 表格類型 · 施工階段主應力: "PSC_PRINCIPAL_CS" · 施工階段主應力（虛擬梁）: "PSC_PRINCIPAL_CS_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [一般] 導出路徑 選填：將結果保存到檔案路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 4 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 4.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 4.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 4.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 4.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 5 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 5.1 | └ 數字格式 · Default: "Default" · Fixed: "Fixed" · Scientific: "Scientific" · General: "General" | `"FORMAT"` | string | - | Optional |
| 5.2 | └ [General] 小數位數 約束: · 取值範圍: >= 0, <= 15 | `"PLACE"` | integer | - | Optional |
| 6 | [General] 分量 · Elem: "Elem" · Part: "Part" · Comp./Tens.: "Comp./Tens." · Stage: "Stage" · CHK: "CHK" · Sig_P1: "Sig_P1" · Sig_P2: "Sig_P2" · Sig_P3: "Sig_P3" · Sig_P4: "Sig_P4" · Sig_P5: "Sig_P5" · Sig_P6: "Sig_P6" · Sig_P7: "Sig_P7" · Sig_P8: "Sig_P8" · Sig_P9: "Sig_P9" · Sig_P10: "Sig_P10" · Sig_MAX: "Sig_MAX" · Sig_AP: "Sig_AP" | `"COMPONENTS"` | Array [string] | - | Optional |
| 7 | [General] 節點/單元選擇 KEYS、TO、STRUCTURE_GROUP_NAME 三種方式只能使用其中一種 | `"NODE_ELEMS"` | object | - | Optional |
| 7.1 | └ [General] 逐個指定 ID | `"KEYS"` | Array [integer] | - | Optional |
| 7.2 | └ [General] 指定 ID 範圍（例如 '1to160'） | `"TO"` | string | - | Optional |
| 7.3 | └ [General] 指定結構群組名稱 | `"STRUCTURE_GROUP_NAME"` | string | - | Optional |
| 8 | [General] 單元部位 · PartI: "PartI" · PartJ: "PartJ" | `"PARTS"` | Array [string] | ["All"] | Optional |
| 9 | [General] 受壓/受拉 · 受拉: "Tension" | `"COMP_TENS"` | Array [string] | ["All"] | Optional |

**JSON Schema**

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
          "description": "Principal stress at a construction stage",
          "enum": [
            "PSC_PRINCIPAL_CS",
            "PSC_PRINCIPAL_CS_VBEAM"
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
              "Elem",
              "Part",
              "Comp./Tens.",
              "Stage",
              "CHK",
              "Sig_P1",
              "Sig_P2",
              "Sig_P3",
              "Sig_P4",
              "Sig_P5",
              "Sig_P6",
              "Sig_P7",
              "Sig_P8",
              "Sig_P9",
              "Sig_P10",
              "Sig_MAX",
              "Sig_AP"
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
              "PartJ"
            ]
          },
          "default": [
            "All"
          ]
        },
        "COMP_TENS": {
          "type": "array",
          "description": "Compression or Tension Stress",
          "items": {
            "type": "string",
            "enum": [
              "Tension"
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

**Request / Response JSON**

**請求**

```json
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_PRINCIPAL_CS",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Comp./Tens.",
      "Stage",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "PARTS": [
      "PartJ"
    ],
    "COMP_TENS": [
      "Tension"
    ],
    "NODE_ELEMS": {
      "TO": "1to3"
    }
  }
}
```

**回應**

```json
{
  "test": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Comp./Tens.",
      "Stage",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "DATA": [
      [
        "1",
        "1",
        "I[3]",
        "Tension",
        "CS1",
        "OK",
        "-0.0000",
        "-0.0000",
        "-0.0000",
        "-0.0000",
        "-801.6216",
        "-801.6145",
        "-1219.4860",
        "-1219.4793",
        "-530.5488",
        "-530.5564",
        "-1219.4860",
        "-1826.7631"
      ],
      [
        "2",
        "1",
        "I[3]",
        "Tension",
        "CS1",
        "OK",
        "-0.0000",
        "-0.0000",
        "-0.0000",
        "-0.0000",
        "-801.6216",
        "-801.6145",
        "-1219.4860",
        "-1219.4793",
        "-530.5488",
        "-530.5564",
        "-1219.4860",
        "-1826.7631"
      ],
      [
        "3",
        "1",
        "J[5]",
        "Tension",
        "CS2",
        "OK",
        "-349.3734",
        "-299.4497",
        "-0.0191",
        "-0.0191",
        "-769.0312",
        "-791.1918",
        "-743.7100",
        "-761.7593",
        "-223.1049",
        "-231.5367",
        "-791.1918",
        "-1826.7631"
      ],
      [
        "4",
        "1",
        "J[5]",
        "Tension",
        "CS2",
        "OK",
        "-349.3734",
        "-299.4497",
        "-0.0191",
        "-0.0191",
        "-769.0312",
        "-791.1918",
        "-743.7100",
        "-761.7593",
        "-223.1049",
        "-231.5367",
        "-791.1918",
        "-1826.7631"
      ],
      [
        "5",
        "2",
        "I[5]",
        "Tension",
        "CS2",
        "OK",
        "-374.5124",
        "-272.4621",
        "-0.0165",
        "-0.0166",
        "-769.1347",
        "-783.0025",
        "-741.4659",
        "-755.1232",
        "-222.1546",
        "-229.5137",
        "-783.0025",
        "-1826.7631"
      ],
      [
        "6",
        "2",
        "I[5]",
        "Tension",
        "CS2",
        "OK",
        "-374.5124",
        "-272.4621",
        "-0.0165",
        "-0.0166",
        "-769.1347",
        "-783.0025",
        "-741.4659",
        "-755.1232",
        "-222.1546",
        "-229.5137",
        "-783.0025",
        "-1826.7631"
      ],
      [
        "7",
        "2",
        "J[4]",
        "Tension",
        "CS2",
        "NG",
        "-2715.5849",
        "-2655.3847",
        "-0.0140",
        "-0.0140",
        "-1091.4839",
        "-1110.2810",
        "-714.9782",
        "-730.9582",
        "-181.3549",
        "-187.9516",
        "-2715.5849",
        "-1826.7631"
      ],
      [
        "8",
        "2",
        "J[4]",
        "Tension",
        "CS2",
        "NG",
        "-2715.5849",
        "-2655.3847",
        "-0.0140",
        "-0.0140",
        "-1091.4839",
        "-1110.2810",
        "-714.9782",
        "-730.9582",
        "-181.3549",
        "-187.9516",
        "-2715.5849",
        "-1826.7631"
      ],
      [
        "9",
        "3",
        "I[4]",
        "Tension",
        "CS2",
        "NG",
        "-2729.3504",
        "-2639.2427",
        "-0.0100",
        "-0.0101",
        "-1090.6490",
        "-1098.2308",
        "-712.0669",
        "-723.4036",
        "-180.5708",
        "-185.9027",
        "-2729.3504",
        "-1826.7631"
      ],
      [
        "10",
        "3",
        "I[4]",
        "Tension",
        "CS2",
        "NG",
        "-2729.3504",
        "-2639.2427",
        "-0.0100",
        "-0.0101",
        "-1090.6490",
        "-1098.2308",
        "-712.0669",
        "-723.4036",
        "-180.5708",
        "-185.9027",
        "-2729.3504",
        "-1826.7631"
      ],
      [
        "11",
        "3",
        "J[7]",
        "Tension",
        "CS2",
        "NG",
        "-4930.6572",
        "-4869.3977",
        "-0.0088",
        "-0.0088",
        "-1367.4143",
        "-1374.0560",
        "-477.8365",
        "-489.5011",
        "-102.1837",
        "-106.2005",
        "-4930.6572",
        "-1826.7631"
      ],
      [
        "12",
        "3",
        "J[7]",
        "Tension",
        "CS2",
        "NG",
        "-4930.6572",
        "-4869.3977",
        "-0.0088",
        "-0.0088",
        "-1367.4143",
        "-1374.0560",
        "-477.8365",
        "-489.5011",
        "-102.1837",
        "-106.2005",
        "-4930.6572",
        "-1826.7631"
      ]
    ]
  }
}
```


---

## 17. `TABLE` · `PSC_PRINCIPAL_SVC_E` — Principal stress at service loads (excluding torsional shear stress)（使用載重下主應力（不含扭轉剪應力））<a id="table-psc_principal_svc_e"></a>

> **功能** 查詢使用載重下不含扭轉剪應力的主應力結果。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 58336954415385](https://support.midasuser.com/hc/en-us/articles/58336954415385)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string |  | Optional |
| 2 | [General] 表格類型 · 使用載重下主應力（不含扭轉剪應力）: "PSC_PRINCIPAL_SVC_E" · 使用載重下主應力（不含扭轉剪應力）- 虛擬梁: "PSC_PRINCIPAL_SVC_E_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 4 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 4.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 4.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 4.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 4.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 5 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 5.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 5.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 6 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 7 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 7.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 7.2 | └ [General] 指定 ID 範圍（例如 '1to160'） | `"TO"` | string | - | Optional |
| 8 | [General] 單元部位 | `"PARTS"` | array | ["All"] | Optional |
| 9 | [General] 受壓/受拉 | `"COMP_TENS"` | array | ["All"] | Optional |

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
          "description": "Principal stress at service loads (excluding torsional shear stress) - Result Table Type",
          "enum": [
            "PSC_PRINCIPAL_SVC_E",
            "PSC_PRINCIPAL_SVC_E_VBEAM"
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
              "Elem",
              "Part",
              "Comp./Tens.",
              "LComName",
              "Type",
              "CHK",
              "Sig_P1",
              "Sig_P2",
              "Sig_P3",
              "Sig_P4",
              "Sig_P5",
              "Sig_P6",
              "Sig_P7",
              "Sig_P8",
              "Sig_P9",
              "Sig_P10",
              "Sig_MAX",
              "Sig_AP"
            ]
          }
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Element No. Input",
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
              "PartJ"
            ]
          },
          "default": [
            "All"
          ]
        },
        "COMP_TENS": {
          "type": "array",
          "description": "Compression or Tension Stress",
          "items": {
            "type": "string",
            "enum": [
              "Tension"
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

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `TEST` — `Index`, `Elem`, `Part`, `Comp./Tens.`, `LComName`, `Type`, `CHK`, `Sig_P1`, `Sig_P2`, `Sig_P3`, `Sig_P4`, `Sig_P5`, `Sig_P6`, `Sig_P7`, `Sig_P8`, `Sig_P9`, `Sig_P10`, `Sig_MAX`, `Sig_AP`

### Request / Response JSON

**請求 — PSC_PRINCIPAL_SVC_E**

```json
{
  "Argument": {
    "TABLE_NAME": "TEST",
    "TABLE_TYPE": "PSC_PRINCIPAL_SVC_E",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "PARTS": [
      "PartI"
    ],
    "COMP_TENS": [
      "Tension"
    ],
    "NODE_ELEMS": {
      "TO": "1to5"
    }
  }
}
```

**請求 — PSC_PRINCIPAL_SVC_E_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "TEST",
    "TABLE_TYPE": "PSC_PRINCIPAL_SVC_E_VBEAM",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "PARTS": [
      "PartI"
    ],
    "COMP_TENS": [
      "Tension"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        201
      ]
    }
  }
}
```

**回應 — PSC_PRINCIPAL_SVC_E**

```json
{
  "TEST": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "DATA": [
      [
        "1",
        "1",
        "I[3]",
        "Tension",
        "cLCB10",
        "FX-MAX",
        "NG",
        "-29065.1201",
        "-28656.8952",
        "-2217.2060",
        "-2224.9109",
        "-11665.3052",
        "-22919.2938",
        "-948.4351",
        "-15502.3918",
        "-597.0194",
        "-6122.8733",
        "-29065.1201",
        "-1826.7631"
      ],
      [
        "2",
        "2",
        "I[5]",
        "Tension",
        "cLCB10",
        "FX-MAX",
        "NG",
        "-61643.3381",
        "-60922.2571",
        "-1480.3160",
        "-1485.1134",
        "-33868.5470",
        "-33816.7932",
        "-7924.3781",
        "-8500.2931",
        "-1812.9995",
        "-1972.9199",
        "-61643.3381",
        "-1826.7631"
      ],
      [
        "3",
        "3",
        "I[4]",
        "Tension",
        "cLCB10",
        "FX-MAX",
        "NG",
        "-79455.3988",
        "-78698.3410",
        "-802.0009",
        "-804.1877",
        "-45129.5513",
        "-40819.2917",
        "-11476.0507",
        "-1643.2435",
        "-2068.0012",
        "-353.7743",
        "-79455.3988",
        "-1826.7631"
      ],
      [
        "4",
        "4",
        "I[7]",
        "Tension",
        "cLCB10",
        "FX-MAX",
        "NG",
        "-87253.0855",
        "-86562.4849",
        "-384.7878",
        "-385.6694",
        "-49837.3488",
        "-44900.6279",
        "-12897.7803",
        "-461.2578",
        "-2018.3794",
        "-0.2026",
        "-87253.0855",
        "-1826.7631"
      ],
      [
        "5",
        "5",
        "I[6]",
        "Tension",
        "cLCB10",
        "FX-MAX",
        "NG",
        "-87476.5519",
        "-86891.7426",
        "-178.3674",
        "-178.7127",
        "-49641.1435",
        "-45664.8870",
        "-12389.7215",
        "-2979.6527",
        "-1756.8995",
        "-136.3141",
        "-87476.5519",
        "-1826.7631"
      ]
    ]
  }
}
```

**回應 — PSC_PRINCIPAL_SVC_E_VBEAM**

```json
{
  "TEST": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "DATA": [
      [
        "1",
        "201",
        "I",
        "Tension",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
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

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "TEST",
    "TABLE_TYPE": "PSC_PRINCIPAL_SVC_E",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "PARTS": [
      "PartI"
    ],
    "COMP_TENS": [
      "Tension"
    ],
    "NODE_ELEMS": {
      "TO": "1to5"
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 18. `TABLE` · `PSC_PRINCIPAL_SVC` — Principal stress at service loads（使用載重下主應力）<a id="table-psc_principal_svc"></a>

> **功能** 查詢使用載重下的主應力結果。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 58337159836441](https://support.midasuser.com/hc/en-us/articles/58337159836441)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string |  | Optional |
| 2 | [General] 表格類型 · 使用載重下主應力: "PSC_PRINCIPAL_SVC" · 使用載重下主應力（虛擬梁）: "PSC_PRINCIPAL_SVC_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 4 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 4.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 4.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 4.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 4.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 5 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 5.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 5.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 6 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 7 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 7.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 7.2 | └ [General] 指定 ID 範圍（例如 '1to160'） | `"TO"` | string | - | Optional |
| 8 | [General] 單元部位 | `"PARTS"` | array | ["All"] | Optional |
| 9 | [General] 受壓/受拉 | `"COMP_TENS"` | array | ["All"] | Optional |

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
          "description": "Principal stress at service loads - Result Table Type",
          "enum": [
            "PSC_PRINCIPAL_SVC",
            "PSC_PRINCIPAL_SVC_VBEAM"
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
              "Elem",
              "Part",
              "Comp./Tens.",
              "LComName",
              "Type",
              "CHK",
              "Sig_P1",
              "Sig_P2",
              "Sig_P3",
              "Sig_P4",
              "Sig_P5",
              "Sig_P6",
              "Sig_P7",
              "Sig_P8",
              "Sig_P9",
              "Sig_P10",
              "Sig_MAX",
              "Sig_AP"
            ]
          }
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Element No. Input",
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
              "PartJ"
            ]
          },
          "default": [
            "All"
          ]
        },
        "COMP_TENS": {
          "type": "array",
          "description": "Compression or Tension Stress",
          "items": {
            "type": "string",
            "enum": [
              "Tension"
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

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `TEST` — `Index`, `Elem`, `Part`, `Comp./Tens.`, `LComName`, `Type`, `CHK`, `Sig_P1`, `Sig_P2`, `Sig_P3`, `Sig_P4`, `Sig_P5`, `Sig_P6`, `Sig_P7`, `Sig_P8`, `Sig_P9`, `Sig_P10`, `Sig_MAX`, `Sig_AP`

### Request / Response JSON

**請求 — PSC_PRINCIPAL_SVC**

```json
{
  "Argument": {
    "TABLE_TYPE": "PSC_PRINCIPAL_SVC",
    "TABLE_NAME": "TEST",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "PARTS": [
      "PartI"
    ],
    "COMP_TENS": [
      "Tension"
    ],
    "NODE_ELEMS": {
      "TO": "1to3"
    }
  }
}
```

**請求 — PSC_PRINCIPAL_SVC_VBEAM**

```json
{
  "Argument": {
    "TABLE_TYPE": "PSC_PRINCIPAL_SVC_VBEAM",
    "TABLE_NAME": "TEST",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "PARTS": [
      "PartI"
    ],
    "COMP_TENS": [
      "Tension"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        201
      ]
    }
  }
}
```

**回應 — PSC_PRINCIPAL_SVC**

```json
{
  "TEST": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "DATA": [
      [
        "1",
        "1",
        "I[3]",
        "Tension",
        "cLCB10",
        "FX-MAX",
        "NG",
        "-29065.1201",
        "-28656.8952",
        "-2217.2060",
        "-2224.9109",
        "-11665.3052",
        "-22919.2938",
        "-948.4351",
        "-15502.3918",
        "-597.0194",
        "-6122.8733",
        "-29065.1201",
        "-1826.7631"
      ],
      [
        "2",
        "2",
        "I[5]",
        "Tension",
        "cLCB10",
        "FX-MAX",
        "NG",
        "-61643.3381",
        "-60922.2571",
        "-1480.3160",
        "-1485.1134",
        "-33868.5470",
        "-33816.7932",
        "-7924.3781",
        "-8500.2931",
        "-1812.9995",
        "-1972.9199",
        "-61643.3381",
        "-1826.7631"
      ],
      [
        "3",
        "3",
        "I[4]",
        "Tension",
        "cLCB10",
        "FX-MAX",
        "NG",
        "-79455.3988",
        "-78698.3410",
        "-802.0009",
        "-804.1877",
        "-45129.5513",
        "-40819.2917",
        "-11476.0507",
        "-1643.2435",
        "-2068.0012",
        "-353.7743",
        "-79455.3988",
        "-1826.7631"
      ]
    ]
  }
}
```

**回應 — PSC_PRINCIPAL_SVC_VBEAM**

```json
{
  "TEST": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "DATA": [
      [
        "1",
        "201",
        "I",
        "Tension",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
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

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_TYPE": "PSC_PRINCIPAL_SVC",
    "TABLE_NAME": "TEST",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Comp./Tens.",
      "LComName",
      "Type",
      "CHK",
      "Sig_P1",
      "Sig_P2",
      "Sig_P3",
      "Sig_P4",
      "Sig_P5",
      "Sig_P6",
      "Sig_P7",
      "Sig_P8",
      "Sig_P9",
      "Sig_P10",
      "Sig_MAX",
      "Sig_AP"
    ],
    "PARTS": [
      "PartI"
    ],
    "COMP_TENS": [
      "Tension"
    ],
    "NODE_ELEMS": {
      "TO": "1to3"
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 19. `TABLE` · `PSC_CRACK_WIDTH` — Check crack width at service loads（使用載重下裂縫寬度檢核）<a id="table-psc_crack_width"></a>

> **功能** 查詢使用載重下的裂縫寬度檢核結果。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 58337212919321](https://support.midasuser.com/hc/en-us/articles/58337212919321)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string |  | Optional |
| 2 | [General] 表格類型 · 使用載重下裂縫寬度檢核: "PSC_CRACK_WIDTH" · 使用載重下裂縫寬度檢核（虛擬梁）: "PSC_CRACK_WIDTH_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 4 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 4.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 4.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 4.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 4.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 5 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 5.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 5.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 6 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 7 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 7.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 7.2 | └ [General] 指定 ID 範圍（例如 '1to160'） | `"TO"` | string | - | Optional |
| 8 | [General] 單元部位 | `"PARTS"` | array | ["All"] | Optional |
| 9 | [General] 頂部/底部 | `"TOP_BOT"` | array | ["All"] | Optional |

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
          "description": "Check Crack Width at Service Loads - Result Table Type",
          "enum": [
            "PSC_CRACK_WIDTH",
            "PSC_CRACK_WIDTH_VBEAM"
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
              "Elem",
              "Part",
              "Top/Bottom",
              "LComName",
              "Type",
              "CHK",
              "FT",
              "FB",
              "fss",
              "s_use",
              "s_max"
            ]
          }
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Element No. Input",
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
              "PartJ"
            ]
          },
          "default": [
            "All"
          ]
        },
        "TOP_BOT": {
          "type": "array",
          "description": "Top or Bottom",
          "items": {
            "type": "string",
            "enum": [
              "Top",
              "Bottom"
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

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `test` — `Index`, `Elem`, `Part`, `Top/Bottom`, `LComName`, `Type`, `CHK`, `FT`, `FB`, `fss`, `s_use`, `s_max`

### Request / Response JSON

**請求 — PSC_CRACK_WIDTH**

```json
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_CRACK_WIDTH",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Top/Bottom",
      "LComName",
      "Type",
      "CHK",
      "FT",
      "FB",
      "fss",
      "s_use",
      "s_max"
    ],
    "PARTS": [
      "PartI"
    ],
    "NODE_ELEMS": {
      "TO": "1to3"
    }
  }
}
```

**請求 — PSC_CRACK_WIDTH_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_CRACK_WIDTH_VBEAM",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Top/Bottom",
      "LComName",
      "Type",
      "CHK",
      "FT",
      "FB",
      "fss",
      "s_use",
      "s_max"
    ],
    "PARTS": [
      "PartI"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        201
      ]
    }
  }
}
```

**回應 — PSC_CRACK_WIDTH**

```json
{
  "test": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Top/Bottom",
      "LComName",
      "Type",
      "CHK",
      "FT",
      "FB",
      "fss",
      "s_use",
      "s_max"
    ],
    "DATA": [
      [
        "1",
        "1",
        "I[1]",
        "Bottom",
        "cLCB2",
        "-",
        "OK",
        "238.4915",
        "634.0511",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "2",
        "1",
        "I[1]",
        "Top",
        "cLCB2",
        "-",
        "OK",
        "238.4915",
        "634.0511",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "3",
        "2",
        "I[2]",
        "Bottom",
        "cLCB2",
        "-",
        "OK",
        "2087.5340",
        "-2332.7193",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "4",
        "2",
        "I[2]",
        "Top",
        "cLCB2",
        "-",
        "OK",
        "2087.5340",
        "-2332.7193",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "5",
        "3",
        "I[3]",
        "Bottom",
        "cLCB2",
        "-",
        "OK",
        "3146.8461",
        "-4020.8716",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "6",
        "3",
        "I[3]",
        "Top",
        "cLCB2",
        "-",
        "OK",
        "3146.8461",
        "-4020.8716",
        "0.0000",
        "0.0000",
        "0.0000"
      ]
    ]
  }
}
```

**回應 — PSC_CRACK_WIDTH_VBEAM**

```json
{
  "test": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Top/Bottom",
      "LComName",
      "Type",
      "CHK",
      "FT",
      "FB",
      "fss",
      "s_use",
      "s_max"
    ],
    "DATA": [
      [
        "1",
        "201",
        "I",
        "Bottom",
        "cLCB2",
        "-",
        "OK",
        "718.8343",
        "-593.0222",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "2",
        "201",
        "I",
        "Top",
        "-",
        "-",
        "-",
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

### Python 範例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_CRACK_WIDTH",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Top/Bottom",
      "LComName",
      "Type",
      "CHK",
      "FT",
      "FB",
      "fss",
      "s_use",
      "s_max"
    ],
    "PARTS": [
      "PartI"
    ],
    "NODE_ELEMS": {
      "TO": "1to3"
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 20. `TABLE` · `PSC_FLEXURE` — Check Flexure Strength（抗彎強度檢核）<a id="table-psc_flexure"></a>

> **功能** 查詢抗彎強度檢核結果。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 58329524570905](https://support.midasuser.com/hc/en-us/articles/58329524570905)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string |  | Optional |
| 2 | [General] 表格類型 · 抗彎強度檢核: "PSC_FLEXURE" · 抗彎強度檢核（虛擬梁）: "PSC_FLEXURE_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 4 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 4.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 4.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 4.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 4.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 5 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 5.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 5.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 6 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 7 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 7.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 7.2 | └ [General] 指定 ID 範圍（例如 '1to160'） | `"TO"` | string | - | Optional |
| 8 | [General] 單元部位 | `"PARTS"` | array | ["All"] | Optional |
| 9 | [General] 正/負 | `"POS_NEG"` | array | ["All"] | Optional |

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
          "description": "Check Flexure Strength - Result Table Type",
          "enum": [
            "PSC_FLEXURE",
            "PSC_FLEXURE_VBEAM"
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
              "Elem",
              "Part",
              "Positive/Negative",
              "LComName",
              "Type",
              "CHK",
              "Muy",
              "Mcr",
              "Mny",
              "PhiMny",
              "Ratio",
              "PhiMny/min"
            ]
          }
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Element No. Input",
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
              "PartJ"
            ]
          },
          "default": [
            "All"
          ]
        },
        "POS_NEG": {
          "type": "array",
          "description": "Positive or Negative Moment",
          "items": {
            "type": "string",
            "enum": [
              "Positive",
              "Negative"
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

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `TEST` — `Index`, `Elem`, `Part`, `Positive/Negative`, `LComName`, `Type`, `CHK`, `Muy`, `Mcr`, `Mny`, `PhiMny`, `Ratio`, `PhiMny/min`

### Request / Response JSON

**請求 — PSC_FLEXURE**

```json
{
  "Argument": {
    "TABLE_NAME": "TEST",
    "TABLE_TYPE": "PSC_FLEXURE",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Positive/Negative",
      "LComName",
      "Type",
      "CHK",
      "Muy",
      "Mcr",
      "Mny",
      "PhiMny",
      "Ratio",
      "PhiMny/min"
    ],
    "PARTS": [
      "PartI"
    ],
    "POS_NEG": [
      "Positive"
    ]
  }
}
```

**請求 — PSC_FLEXURE_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "TEST",
    "TABLE_TYPE": "PSC_FLEXURE_VBEAM",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Positive/Negative",
      "LComName",
      "Type",
      "CHK",
      "Muy",
      "Mcr",
      "Mny",
      "PhiMny",
      "Ratio",
      "PhiMny/min"
    ],
    "PARTS": [
      "PartI"
    ],
    "POS_NEG": [
      "Positive"
    ]
  }
}
```

**回應 — PSC_FLEXURE**

```json
{
  "TEST": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Positive/Negative",
      "LComName",
      "Type",
      "CHK",
      "Muy",
      "Mcr",
      "Mny",
      "PhiMny",
      "Ratio",
      "PhiMny/min"
    ],
    "DATA": [
      [
        "1",
        "46",
        "I[1]",
        "Positive",
        "gLCB12",
        "FX-MAX",
        "OK",
        "0.0000",
        "39255.5537",
        "8404.5356",
        "6303.4017",
        "0.0000",
        "larger than 100"
      ],
      [
        "2",
        "47",
        "I[2]",
        "Positive",
        "gLCB12",
        "FX-MAX",
        "OK",
        "0.0000",
        "39275.0927",
        "8404.5356",
        "6303.4017",
        "0.0000",
        "larger than 100"
      ],
      [
        "3",
        "48",
        "I[3]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "529.5963",
        "39448.4986",
        "8404.5356",
        "6303.4017",
        "0.0840",
        "8.9491"
      ],
      [
        "4",
        "49",
        "I[4]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1328.2398",
        "39675.8249",
        "8404.5356",
        "6303.4017",
        "0.2107",
        "3.5682"
      ],
      [
        "5",
        "50",
        "I[5]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1440.0132",
        "39716.4275",
        "8404.5356",
        "6303.4017",
        "0.2285",
        "3.2912"
      ],
      [
        "6",
        "51",
        "I[6]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1965.0824",
        "39880.7109",
        "8404.5356",
        "6303.4017",
        "0.3117",
        "2.4118"
      ],
      [
        "7",
        "148",
        "I[104]",
        "Positive",
        "gLCB12",
        "FX-MAX",
        "OK",
        "0.0000",
        "39265.0220",
        "8404.5356",
        "6303.4017",
        "0.0000",
        "larger than 100"
      ],
      [
        "8",
        "149",
        "I[105]",
        "Positive",
        "gLCB12",
        "FX-MAX",
        "OK",
        "0.0000",
        "39283.7178",
        "8404.5356",
        "6303.4017",
        "0.0000",
        "larger than 100"
      ],
      [
        "9",
        "150",
        "I[106]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "548.6292",
        "39449.9412",
        "8404.5356",
        "6303.4017",
        "0.0870",
        "8.6386"
      ],
      [
        "10",
        "151",
        "I[107]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1341.7895",
        "39667.5397",
        "8404.5356",
        "6303.4017",
        "0.2129",
        "3.5321"
      ],
      [
        "11",
        "152",
        "I[108]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1464.4618",
        "39707.6965",
        "8404.5356",
        "6303.4017",
        "0.2323",
        "3.2363"
      ],
      [
        "12",
        "153",
        "I[109]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1996.7806",
        "39867.4023",
        "8404.5356",
        "6303.4017",
        "0.3168",
        "2.3735"
      ],
      [
        "13",
        "250",
        "I[207]",
        "Positive",
        "gLCB12",
        "FX-MAX",
        "OK",
        "0.0000",
        "39259.2475",
        "8404.5356",
        "6303.4017",
        "0.0000",
        "larger than 100"
      ],
      [
        "14",
        "251",
        "I[208]",
        "Positive",
        "gLCB12",
        "FX-MAX",
        "OK",
        "0.0000",
        "39279.5194",
        "8404.5356",
        "6303.4017",
        "0.0000",
        "larger than 100"
      ],
      [
        "15",
        "252",
        "I[209]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "549.8661",
        "39450.9671",
        "8404.5356",
        "6303.4017",
        "0.0872",
        "8.6192"
      ],
      [
        "16",
        "253",
        "I[210]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1376.2448",
        "39676.4281",
        "8404.5356",
        "6303.4017",
        "0.2183",
        "3.4437"
      ],
      [
        "17",
        "254",
        "I[211]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1500.1698",
        "39717.5487",
        "8404.5356",
        "6303.4017",
        "0.2380",
        "3.1592"
      ],
      [
        "18",
        "255",
        "I[212]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "2053.9119",
        "39882.3212",
        "8404.5356",
        "6303.4017",
        "0.3258",
        "2.3075"
      ],
      [
        "19",
        "352",
        "I[310]",
        "Positive",
        "gLCB12",
        "FX-MAX",
        "OK",
        "0.0000",
        "39259.2487",
        "8404.5356",
        "6303.4017",
        "0.0000",
        "larger than 100"
      ],
      [
        "20",
        "353",
        "I[311]",
        "Positive",
        "gLCB12",
        "FX-MAX",
        "OK",
        "0.0000",
        "39279.5050",
        "8404.5356",
        "6303.4017",
        "0.0000",
        "larger than 100"
      ],
      [
        "21",
        "354",
        "I[312]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "555.2808",
        "39450.7428",
        "8404.5356",
        "6303.4017",
        "0.0881",
        "8.5351"
      ],
      [
        "22",
        "355",
        "I[313]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1383.0897",
        "39676.2814",
        "8404.5356",
        "6303.4017",
        "0.2194",
        "3.4267"
      ],
      [
        "23",
        "356",
        "I[314]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1506.6121",
        "39717.3384",
        "8404.5356",
        "6303.4017",
        "0.2390",
        "3.1457"
      ],
      [
        "24",
        "357",
        "I[315]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "2060.1353",
        "39882.0459",
        "8404.5356",
        "6303.4017",
        "0.3268",
        "2.3005"
      ],
      [
        "25",
        "454",
        "I[413]",
        "Positive",
        "gLCB12",
        "FX-MAX",
        "OK",
        "0.0000",
        "39265.0110",
        "8404.5356",
        "7984.3088",
        "0.0000",
        "larger than 100"
      ],
      [
        "26",
        "455",
        "I[414]",
        "Positive",
        "gLCB6",
        "FX-MAX",
        "OK",
        "12.7476",
        "39283.6435",
        "8404.5356",
        "6303.4017",
        "0.0020",
        "larger than 100"
      ],
      [
        "27",
        "456",
        "I[415]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "584.4453",
        "39449.8667",
        "8404.5356",
        "6303.4017",
        "0.0927",
        "8.1092"
      ],
      [
        "28",
        "457",
        "I[416]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1374.0609",
        "39667.3196",
        "8404.5356",
        "6303.4017",
        "0.2180",
        "3.4492"
      ],
      [
        "29",
        "458",
        "I[417]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1496.5402",
        "39707.4556",
        "8404.5356",
        "6303.4017",
        "0.2374",
        "3.1669"
      ],
      [
        "30",
        "459",
        "I[418]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "2025.6189",
        "39866.7837",
        "8404.5356",
        "6303.4017",
        "0.3214",
        "2.3397"
      ],
      [
        "31",
        "556",
        "I[516]",
        "Positive",
        "gLCB12",
        "FX-MAX",
        "OK",
        "0.0000",
        "39254.1974",
        "8404.5356",
        "7984.3088",
        "0.0000",
        "larger than 100"
      ],
      [
        "32",
        "557",
        "I[517]",
        "Positive",
        "gLCB6",
        "FX-MAX",
        "OK",
        "15.3581",
        "39273.3630",
        "8404.5356",
        "6303.4017",
        "0.0024",
        "larger than 100"
      ],
      [
        "33",
        "558",
        "I[518]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "576.2388",
        "39446.3435",
        "8404.5356",
        "6303.4017",
        "0.0914",
        "8.2247"
      ],
      [
        "34",
        "559",
        "I[519]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1367.5329",
        "39673.0773",
        "8404.5356",
        "6303.4017",
        "0.2170",
        "3.4657"
      ],
      [
        "35",
        "560",
        "I[520]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1478.1051",
        "39713.6341",
        "8404.5356",
        "6303.4017",
        "0.2345",
        "3.2064"
      ],
      [
        "36",
        "561",
        "I[521]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "OK",
        "1997.6868",
        "39877.5764",
        "8404.5356",
        "6303.4017",
        "0.3169",
        "2.3724"
      ],
      [
        "37",
        "659",
        "I[2487]",
        "Positive",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-",
        "-"
      ],
      [
        "38",
        "2404",
        "I[2554]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "NG",
        "0.0000",
        "28017.0887",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "39",
        "2405",
        "I[2555]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "NG",
        "0.0000",
        "28017.0887",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "40",
        "2406",
        "I[2556]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "NG",
        "0.0000",
        "28017.0887",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "41",
        "2407",
        "I[2557]",
        "Positive",
        "gLCB1",
        "FX-MAX",
        "NG",
        "0.0000",
        "28017.0887",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ]
    ]
  }
}
```

**回應 — PSC_FLEXURE_VBEAM**

```json
{
  "TEST": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Positive/Negative",
      "LComName",
      "Type",
      "CHK",
      "Muy",
      "Mcr",
      "Mny",
      "PhiMny",
      "Ratio",
      "PhiMny/min"
    ],
    "DATA": [
      [
        "1",
        "201",
        "I",
        "Positive",
        "cLCB1",
        "-",
        "OK",
        "3964.3236",
        "2662.9898",
        "6185.3591",
        "6185.3591",
        "0.6409",
        "2.3227"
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "TEST",
    "TABLE_TYPE": "PSC_FLEXURE",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Positive/Negative",
      "LComName",
      "Type",
      "CHK",
      "Muy",
      "Mcr",
      "Mny",
      "PhiMny",
      "Ratio",
      "PhiMny/min"
    ],
    "PARTS": [
      "PartI"
    ],
    "POS_NEG": [
      "Positive"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 21. `TABLE` · `PSC_SHEAR` — Check Shear Strength（抗剪強度檢核）<a id="table-psc_shear"></a>

> **功能** 查詢抗剪強度檢核結果。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 58333287089689](https://support.midasuser.com/hc/en-us/articles/58333287089689)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string |  | Optional |
| 2 | [General] 表格類型 · 抗剪強度檢核: "PSC_SHEAR" · 抗剪強度檢核（虛擬梁）: "PSC_SHEAR_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 4 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 4.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 4.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 4.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 4.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 5 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 5.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 5.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 6 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 7 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 7.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 7.2 | └ [General] 指定 ID 範圍（例如 '1to160'） | `"TO"` | string | - | Optional |
| 8 | [General] 單元部位 | `"PARTS"` | array | ["All"] | Optional |
| 9 | [General] 最大/最小 | `"MAX_MIN"` | array | ["All"] | Optional |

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
          "description": "Check Shear Strength - Result Table Type",
          "enum": [
            "PSC_SHEAR",
            "PSC_SHEAR_VBEAM"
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
              "Elem",
              "Part",
              "Max/Min",
              "LComName",
              "Type",
              "CHK",
              "Vu",
              "Mu",
              "Vn",
              "Phi",
              "Vc",
              "Vs",
              "Vp",
              "PhiVn",
              "de",
              "dv",
              "ex",
              "theta",
              "beta",
              "Avs",
              "Ast",
              "Al",
              "bv",
              "Avs_min",
              "Avs_req",
              "Al_min",
              "bv_min",
              "Vri",
              "Vui",
              "Interface_Shear"
            ]
          }
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Element No. Input",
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
              "PartJ"
            ]
          },
          "default": [
            "All"
          ]
        },
        "MAX_MIN": {
          "type": "array",
          "description": "Maximum or Minimum Shear",
          "items": {
            "type": "string",
            "enum": [
              "Max",
              "Min"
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

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- `test` — `Index`, `Elem`, `Part`, `Max/Min`, `LComName`, `Type`, `CHK`, `Vu`, `Mu`, `Vn`, `Phi`, `Vc`, `Vs`, `Vp`, `PhiVn`, `de`, `dv`, `ex`, `theta`, `beta`, `Avs`, `Ast`, `Al`, `bv`, `Avs_min`, `Avs_req`, `Al_min`, `bv_min`, `Vri`, `Vui`

### Request / Response JSON

**請求 — PSC_SHEAR**

```json
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_SHEAR",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Max/Min",
      "LComName",
      "Type",
      "CHK",
      "Vu",
      "Mu",
      "Vn",
      "Phi",
      "Vc",
      "Vs",
      "Vp",
      "PhiVn",
      "de",
      "dv",
      "ex",
      "theta",
      "beta",
      "Avs",
      "Ast",
      "Al",
      "bv",
      "Avs_min",
      "Avs_req",
      "Al_min",
      "bv_min",
      "Vri",
      "Vui",
      "Interface_Shear"
    ],
    "PARTS": [
      "PartI"
    ],
    "MAX_MIN": [
      "Max"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        46,
        47
      ]
    }
  }
}
```

**請求 — PSC_SHEAR_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_SHEAR_VBEAM",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Max/Min",
      "LComName",
      "Type",
      "CHK",
      "Vu",
      "Mu",
      "Vn",
      "Phi",
      "Vc",
      "Vs",
      "Vp",
      "PhiVn",
      "de",
      "dv",
      "ex",
      "theta",
      "beta",
      "Avs",
      "Ast",
      "Al",
      "bv",
      "Avs_min",
      "Avs_req",
      "Al_min",
      "bv_min",
      "Vri",
      "Vui",
      "Interface_Shear"
    ],
    "PARTS": [
      "PartI"
    ],
    "MAX_MIN": [
      "Max"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        201
      ]
    }
  }
}
```

**回應 — PSC_SHEAR**

```json
{
  "test": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Max/Min",
      "LComName",
      "Type",
      "CHK",
      "Vu",
      "Mu",
      "Vn",
      "Phi",
      "Vc",
      "Vs",
      "Vp",
      "PhiVn",
      "de",
      "dv",
      "ex",
      "theta",
      "beta",
      "Avs",
      "Ast",
      "Al",
      "bv",
      "Avs_min",
      "Avs_req",
      "Al_min",
      "bv_min",
      "Vri",
      "Vui"
    ],
    "DATA": [
      [
        "1",
        "46",
        "I[1]",
        "Max",
        "gLCB14",
        "-",
        "NG",
        "129.2448",
        "-7963.3324",
        "80.4168",
        "0.9000",
        "80.4168",
        "0.0000",
        "0.0000",
        "72.3751",
        "0.2540",
        "1.1521",
        "0.0060",
        "50.0000",
        "0.8727",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0125",
        "-",
        "-"
      ],
      [
        "2",
        "47",
        "I[2]",
        "Max",
        "gLCB12",
        "FX-MAX",
        "OK",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "-",
        "-"
      ]
    ]
  }
}
```

**回應 — PSC_SHEAR_VBEAM**

```json
{
  "test": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Max/Min",
      "LComName",
      "Type",
      "CHK",
      "Vu",
      "Mu",
      "Vn",
      "Phi",
      "Vc",
      "Vs",
      "Vp",
      "PhiVn",
      "de",
      "dv",
      "ex",
      "theta",
      "beta",
      "Avs",
      "Ast",
      "Al",
      "bv",
      "Avs_min",
      "Avs_req",
      "Al_min",
      "bv_min",
      "Vri",
      "Vui"
    ],
    "DATA": [
      [
        "1",
        "201",
        "I",
        "Max",
        "cLCB1",
        "-",
        "OK",
        "-844.2907",
        "3964.3236",
        "2058.3947",
        "0.9000",
        "1957.2526",
        "0.0000",
        "101.1422",
        "1852.5553",
        "2.0500",
        "2.2853",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.3400",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0455",
        "-",
        "-"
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_SHEAR",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Max/Min",
      "LComName",
      "Type",
      "CHK",
      "Vu",
      "Mu",
      "Vn",
      "Phi",
      "Vc",
      "Vs",
      "Vp",
      "PhiVn",
      "de",
      "dv",
      "ex",
      "theta",
      "beta",
      "Avs",
      "Ast",
      "Al",
      "bv",
      "Avs_min",
      "Avs_req",
      "Al_min",
      "bv_min",
      "Vri",
      "Vui",
      "Interface_Shear"
    ],
    "PARTS": [
      "PartI"
    ],
    "MAX_MIN": [
      "Max"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        46,
        47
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

## 22. `TABLE` · `PSC_SHEAR_TORSION` — Check Combined Shear and Torsion Strength（剪扭組合強度檢核）<a id="table-psc_shear_torsion"></a>

> **功能** 查詢剪扭組合強度檢核結果。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/TABLE
```

### Active Methods

`POST`

### Specifications

**原文** [英文 58332864321305](https://support.midasuser.com/hc/en-us/articles/58332864321305)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 表格名稱 | `"TABLE_NAME"` | string |  | Optional |
| 2 | [General] 表格類型 · 剪扭組合強度檢核: "PSC_SHEAR_TORSION" · 剪扭組合強度檢核（虛擬梁）: "PSC_SHEAR_TORSION_VBEAM" | `"TABLE_TYPE"` | string | - | **Required** |
| 3 | [General] 導出路徑 | `"EXPORT_PATH"` | string | - | Optional |
| 4 | [一般] 單位設置 | `"UNIT"` | object | System | Optional |
| 4.1 | └ [General] 力單位 | `"FORCE"` | string | - | Optional |
| 4.2 | └ [General] 長度/距離單位 | `"DIST"` | string | - | Optional |
| 4.3 | └ [General] 熱量單位 | `"HEAT"` | string | - | Optional |
| 4.4 | └ [General] 溫度單位 | `"TEMP"` | string | - | Optional |
| 5 | [一般] 數字格式 | `"STYLES"` | object | System | Optional |
| 5.1 | └ 數字格式 · Default · Fixed · Scientific · General | `"FORMAT"` | string | - | Optional |
| 5.2 | └ [General] 小數位數 · 範圍: 0~15 | `"PLACE"` | integer | - | Optional |
| 6 | [General] 成分 | `"COMPONENTS"` | array | - | Optional |
| 7 | [General] 節點/單元選擇 | `"NODE_ELEMS"` | object | - | Optional |
| 7.1 | └ [General] 逐個指定 ID | `"KEYS"` | array | - | Optional |
| 7.2 | └ [General] 指定 ID 範圍（例如 '1to160'） | `"TO"` | string | - | Optional |
| 8 | [General] 單元部位 | `"PARTS"` | array | ["All"] | Optional |
| 9 | [General] 最大/最小 | `"MAX_MIN"` | array | ["All"] | Optional |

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
          "description": "Check Combined Shear and Torsion Strength - Result Table Type",
          "enum": [
            "PSC_SHEAR_TORSION",
            "PSC_SHEAR_TORSION_VBEAM"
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
              "Elem",
              "Part",
              "Max/Min",
              "LComName",
              "Type",
              "CHK",
              "Vu",
              "Mu",
              "Tu",
              "Vn",
              "Tn",
              "Phi",
              "Phi_t",
              "Vc",
              "Vs",
              "Vp",
              "PhiVn",
              "Phi_tTn",
              "de",
              "dv",
              "ex",
              "theta",
              "beta",
              "Avs",
              "Ast",
              "Al",
              "bv",
              "Avs_min",
              "Avs_req",
              "Al_min",
              "bv_min",
              "At",
              "At_req"
            ]
          }
        },
        "NODE_ELEMS": {
          "type": "object",
          "description": "Element No. Input",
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
              "PartJ"
            ]
          },
          "default": [
            "All"
          ]
        },
        "MAX_MIN": {
          "type": "array",
          "description": "Shear Max/Min or Torsion Max",
          "items": {
            "type": "string",
            "enum": [
              "V-Max",
              "V-Min",
              "T-Max"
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

### Response HEAD

官方回應範例的表名和 `HEAD` 列順序。

- **PSC_SHEAR_TORSION** — `test` — `Index`, `Elem`, `Part`, `Max/Min`, `LComName`, `Type`, `CHK`, `Vu`, `Mu`, `Tu`, `Vn`, `Tn`, `Phi`, `Phi_t`, `Vc`, `Vs`, `Vp`, `PhiVn`, `de`, `dv`, `ex`, `theta`, `beta`, `Avs`, `Ast`, `Al`, `bv`, `Avs_min`, `Avs_req`, `Al_min`, `bv_min`, `At`, `At_req`
- **PSC_SHEAR_TORSION_VBEAM** — `test` — `Index`, `Elem`, `Part`, `Max/Min`, `LComName`, `Type`, `CHK`, `Vu`, `Mu`, `Tu`, `Vn`, `Tn`, `Phi`, `Phi_t`, `Vc`, `Vs`, `Vp`, `PhiVn`, `Phi_tTn`, `de`, `dv`, `ex`, `theta`, `beta`, `Avs`, `Ast`, `Al`, `bv`, `Avs_min`, `Avs_req`, `Al_min`, `bv_min`, `At`, `At_req`

### Request / Response JSON

**請求 — PSC_SHEAR_TORSION**

```json
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_SHEAR_TORSION",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Max/Min",
      "LComName",
      "Type",
      "CHK",
      "Vu",
      "Mu",
      "Tu",
      "Vn",
      "Tn",
      "Phi",
      "Phi_t",
      "Vc",
      "Vs",
      "Vp",
      "PhiVn",
      "Phi_tTn",
      "de",
      "dv",
      "ex",
      "theta",
      "beta",
      "Avs",
      "Ast",
      "Al",
      "bv",
      "Avs_min",
      "Avs_req",
      "Al_min",
      "bv_min",
      "At",
      "At_req"
    ],
    "PARTS": [
      "PartI"
    ],
    "MAX_MIN": [
      "V-Max"
    ]
  }
}
```

**請求 — PSC_SHEAR_TORSION_VBEAM**

```json
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_SHEAR_TORSION_VBEAM",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Max/Min",
      "LComName",
      "Type",
      "CHK",
      "Vu",
      "Mu",
      "Tu",
      "Vn",
      "Tn",
      "Phi",
      "Phi_t",
      "Vc",
      "Vs",
      "Vp",
      "PhiVn",
      "Phi_tTn",
      "de",
      "dv",
      "ex",
      "theta",
      "beta",
      "Avs",
      "Ast",
      "Al",
      "bv",
      "Avs_min",
      "Avs_req",
      "Al_min",
      "bv_min",
      "At",
      "At_req"
    ],
    "PARTS": [
      "PartI"
    ],
    "MAX_MIN": [
      "V-Max"
    ]
  }
}
```

**回應 — PSC_SHEAR_TORSION**

```json
{
  "test": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Max/Min",
      "LComName",
      "Type",
      "CHK",
      "Vu",
      "Mu",
      "Tu",
      "Vn",
      "Tn",
      "Phi",
      "Phi_t",
      "Vc",
      "Vs",
      "Vp",
      "PhiVn",
      "de",
      "dv",
      "ex",
      "theta",
      "beta",
      "Avs",
      "Ast",
      "Al",
      "bv",
      "Avs_min",
      "Avs_req",
      "Al_min",
      "bv_min",
      "At",
      "At_req"
    ],
    "DATA": [
      [
        "1",
        "46",
        "I[1]",
        "V-Max",
        "gLCB14",
        "-",
        "OK",
        "129.2448",
        "-7963.3324",
        "-0.1000",
        "80.4168",
        "0.0000",
        "0.9000",
        "0.9000",
        "80.4168",
        "0.0000",
        "0.0000",
        "72.3751",
        "0.2540",
        "1.1521",
        "0.0060",
        "50.0000",
        "0.8727",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0125",
        "0.0000",
        "0.0000"
      ],
      [
        "2",
        "47",
        "I[2]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "3",
        "48",
        "I[3]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "4",
        "49",
        "I[4]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "5",
        "50",
        "I[5]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "6",
        "51",
        "I[6]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "7",
        "148",
        "I[104]",
        "V-Max",
        "gLCB14",
        "-",
        "OK",
        "162.7951",
        "-7943.7234",
        "-0.0737",
        "80.4168",
        "0.0000",
        "0.9000",
        "0.9000",
        "80.4168",
        "0.0000",
        "0.0000",
        "72.3751",
        "0.2540",
        "1.1521",
        "0.0060",
        "50.0000",
        "0.8727",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0157",
        "0.0000",
        "0.0000"
      ],
      [
        "8",
        "149",
        "I[105]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "9",
        "150",
        "I[106]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "10",
        "151",
        "I[107]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "11",
        "152",
        "I[108]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "12",
        "153",
        "I[109]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "13",
        "250",
        "I[207]",
        "V-Max",
        "gLCB14",
        "-",
        "OK",
        "153.1010",
        "-7968.8293",
        "-0.0387",
        "80.4168",
        "0.0000",
        "0.9000",
        "0.9000",
        "80.4168",
        "0.0000",
        "0.0000",
        "72.3751",
        "0.2540",
        "1.1521",
        "0.0060",
        "50.0000",
        "0.8727",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0148",
        "0.0000",
        "0.0000"
      ],
      [
        "14",
        "251",
        "I[208]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "15",
        "252",
        "I[209]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "16",
        "253",
        "I[210]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "17",
        "254",
        "I[211]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "18",
        "255",
        "I[212]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "19",
        "352",
        "I[310]",
        "V-Max",
        "gLCB14",
        "-",
        "OK",
        "132.3113",
        "-7967.0353",
        "0.0133",
        "80.4168",
        "0.0000",
        "0.9000",
        "0.9000",
        "80.4168",
        "0.0000",
        "0.0000",
        "72.3751",
        "0.2540",
        "1.1521",
        "0.0060",
        "50.0000",
        "0.8727",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0128",
        "0.0000",
        "0.0000"
      ],
      [
        "20",
        "353",
        "I[311]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "21",
        "354",
        "I[312]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "22",
        "355",
        "I[313]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "23",
        "356",
        "I[314]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "24",
        "357",
        "I[315]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "25",
        "454",
        "I[413]",
        "V-Max",
        "gLCB14",
        "-",
        "OK",
        "91.8793",
        "-7931.2428",
        "0.0497",
        "80.4168",
        "0.0000",
        "0.9000",
        "0.9000",
        "80.4168",
        "0.0000",
        "0.0000",
        "72.3751",
        "0.2540",
        "1.1521",
        "0.0060",
        "50.0000",
        "0.8727",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0089",
        "0.0000",
        "0.0000"
      ],
      [
        "26",
        "455",
        "I[414]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "27",
        "456",
        "I[415]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "28",
        "457",
        "I[416]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "29",
        "458",
        "I[417]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "30",
        "459",
        "I[418]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "31",
        "556",
        "I[516]",
        "V-Max",
        "gLCB14",
        "-",
        "OK",
        "32.8478",
        "-7950.1354",
        "0.0822",
        "80.4168",
        "0.0000",
        "0.9000",
        "0.9000",
        "80.4168",
        "0.0000",
        "0.0000",
        "72.3751",
        "0.2540",
        "1.1521",
        "0.0060",
        "50.0000",
        "0.8727",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0032",
        "0.0000",
        "0.0000"
      ],
      [
        "32",
        "557",
        "I[517]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "33",
        "558",
        "I[518]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "34",
        "559",
        "I[519]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "35",
        "560",
        "I[520]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "36",
        "561",
        "I[521]",
        "V-Max",
        "gLCB13",
        "MZ-MIN",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "442.2925",
        "0.0000",
        "0.9000",
        "0.9000",
        "442.2925",
        "0.0000",
        "0.0000",
        "398.0633",
        "0.0000",
        "1.1521",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "37",
        "659",
        "I[2487]",
        "V-Max",
        "gLCB14",
        "-",
        "OK",
        "802.7569",
        "-77.8886",
        "0.1793",
        "80.4168",
        "0.0000",
        "0.9000",
        "0.9000",
        "80.4168",
        "0.0000",
        "0.0000",
        "72.3751",
        "0.0000",
        "1.1521",
        "0.0060",
        "50.0000",
        "0.8727",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.1524",
        "0.0000",
        "0.0000",
        "-",
        "0.0774",
        "0.0000",
        "0.0000"
      ],
      [
        "38",
        "2404",
        "I[2554]",
        "V-Max",
        "gLCB16",
        "-",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "2219.8917",
        "0.0000",
        "0.9000",
        "0.9000",
        "4439.7834",
        "0.0000",
        "0.0000",
        "1997.9025",
        "0.0000",
        "2.1600",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.8160",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "39",
        "2405",
        "I[2555]",
        "V-Max",
        "gLCB16",
        "-",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "2219.8917",
        "0.0000",
        "0.9000",
        "0.9000",
        "4439.7834",
        "0.0000",
        "0.0000",
        "1997.9025",
        "0.0000",
        "2.1600",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.8160",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "40",
        "2406",
        "I[2556]",
        "V-Max",
        "gLCB16",
        "-",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "2219.8917",
        "0.0000",
        "0.9000",
        "0.9000",
        "4439.7834",
        "0.0000",
        "0.0000",
        "1997.9025",
        "0.0000",
        "2.1600",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.8160",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ],
      [
        "41",
        "2407",
        "I[2557]",
        "V-Max",
        "gLCB16",
        "-",
        "OK",
        "0.0000",
        "0.0000",
        "0.0000",
        "2219.8917",
        "0.0000",
        "0.9000",
        "0.9000",
        "4439.7834",
        "0.0000",
        "0.0000",
        "1997.9025",
        "0.0000",
        "2.1600",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.8160",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.0000"
      ]
    ]
  }
}
```

**回應 — PSC_SHEAR_TORSION_VBEAM**

```json
{
  "test": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": [
      "Index",
      "Elem",
      "Part",
      "Max/Min",
      "LComName",
      "Type",
      "CHK",
      "Vu",
      "Mu",
      "Tu",
      "Vn",
      "Tn",
      "Phi",
      "Phi_t",
      "Vc",
      "Vs",
      "Vp",
      "PhiVn",
      "Phi_tTn",
      "de",
      "dv",
      "ex",
      "theta",
      "beta",
      "Avs",
      "Ast",
      "Al",
      "bv",
      "Avs_min",
      "Avs_req",
      "Al_min",
      "bv_min",
      "At",
      "At_req"
    ],
    "DATA": [
      [
        "1",
        "201",
        "I",
        "V-Max",
        "cLCB1",
        "-",
        "OK",
        "-844.2907",
        "3964.3236",
        "0.0000",
        "2058.3947",
        "0.0000",
        "0.9000",
        "0.9000",
        "1957.2526",
        "0.0000",
        "101.1422",
        "1852.5553",
        "0.0000",
        "2.0500",
        "2.2853",
        "0.0000",
        "29.0000",
        "4.8000",
        "0.0000",
        "0.0000",
        "0.0000",
        "0.3400",
        "0.0000",
        "0.0000",
        "-",
        "0.0455",
        "0.0000",
        "0.0000"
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/TABLE"

payload = json.loads(r'''
{
  "Argument": {
    "TABLE_NAME": "test",
    "TABLE_TYPE": "PSC_SHEAR_TORSION",
    "COMPONENTS": [
      "Elem",
      "Part",
      "Max/Min",
      "LComName",
      "Type",
      "CHK",
      "Vu",
      "Mu",
      "Tu",
      "Vn",
      "Tn",
      "Phi",
      "Phi_t",
      "Vc",
      "Vs",
      "Vp",
      "PhiVn",
      "Phi_tTn",
      "de",
      "dv",
      "ex",
      "theta",
      "beta",
      "Avs",
      "Ast",
      "Al",
      "bv",
      "Avs_min",
      "Avs_req",
      "Al_min",
      "bv_min",
      "At",
      "At_req"
    ],
    "PARTS": [
      "PartI"
    ],
    "MAX_MIN": [
      "V-Max"
    ]
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 23. `REPORT` — Excel Report（Excel 報告）<a id="report"></a>

> **功能** 將 PSC 設計結果導出為 Excel 報告。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/REPORT
```

### Active Methods

`POST`

### Specifications

**原文** [英文 64738145948953](https://support.midasuser.com/hc/en-us/articles/64738145948953)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] Argument 物件 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] Excel 報告導出檔案夾路徑。為空時使用項目檔案所在目錄。 | `"EXPORT_PATH"` | string |  | Optional |
| 2 | [General] Excel 報告輸出檔案名（不含擴展名）。為空時使用項目檔案名。 | `"OUTPUT_NAME"` | string |  | Optional |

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
      "required": [],
      "additionalProperties": false,
      "properties": {
        "EXPORT_PATH": {
          "type": "string",
          "description": "Excel report export folder path. If empty, the project file directory is used.",
          "default": ""
        },
        "OUTPUT_NAME": {
          "type": "string",
          "description": "Excel report output file name without extension. If empty, the project file name is used.",
          "default": ""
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
    "OUTPUT_NAME": "PSC_Design_Report_AASHTO-LRFD24"
  }
}
```

**回應**

```json
{
  "PSC_EXCEL_RESPONSE": {
    "SUCCESS": true,
    "FILE_PATH": "C:\\MIDAS\\Report\\PSC_Design_Report_AASHTO-LRFD24.xlsx",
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/REPORT"

payload = json.loads(r'''
{
  "Argument": {
    "EXPORT_PATH": "C:\\MIDAS\\Report\\",
    "OUTPUT_NAME": "PSC_Design_Report_AASHTO-LRFD24"
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 24. `MEMB-VBEAM` — PSC Segment Assignment - Virtual Beam（PSC 構件分配 - 虛擬梁）<a id="memb-vbeam"></a>

> **功能** 將 PSC 設計用虛擬梁分配為構件。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/MEMB-VBEAM
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 57945521269145](https://support.midasuser.com/hc/en-us/articles/57945521269145)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 單元列表 | `"AELEM"` | array | - | **Required** |
| 2 | [General] 允許單個單元構成構件 | `"ELEM_MEMBER"` | boolean | false | Optional |
| 3 | [General] 接縫類型 · 樹脂: 0 · 水泥: 1 | `"JOINT_TYPE"` | integer | 0 | Optional |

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
            "ELEM_MEMBER": {
              "type": "boolean",
              "description": "Allow Single Element Member",
              "default": false
            },
            "JOINT_TYPE": {
              "type": "integer",
              "description": "Joint Type",
              "enum": [
                0,
                1
              ],
              "default": 0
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

- `PSCMEMB`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "1": {
      "AELEM": [
        201
      ],
      "ELEM_MEMBER": true,
      "JOINT_TYPE": 1
    }
  }
}
```

**回應**

```json
{
  "PSCMEMB": {
    "1": {
      "AELEM": [
        201
      ],
      "ELEM_MEMBER": true,
      "JOINT_TYPE": 1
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/MEMB-VBEAM"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "AELEM": [
        201
      ],
      "ELEM_MEMBER": true,
      "JOINT_TYPE": 1
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```

### 舊版韓文原文<a id="memb-vbeam-previous-ko"></a>

**原文** [韓文 57945562325273](https://support.midasuser.com/hc/ko/articles/57945562325273)

**原文 Active Methods** `POST` · `GET` · `PUT` · `DELETE`

> ⚠️ 舊版表格中有 ELEM_TYPE 行。最新表格和請求範例使用虛擬梁的 URI。兩個 JSON Schema 相同。

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 單元列表 | `"AELEM"` | Array [integer] | - | **Required** |
| 2 | [General] 單元類型 · 單元: "0" · 虛擬梁: "1" | `"ELEM_TYPE"` | integer | 0 | **Required** |
| 3 | [General] 允許單個單元構成構件 | `"ELEM_MEMBER"` | boolean | false | Optional |
| 4 | [General] 接縫類型 · 樹脂: "0" · 水泥: "1" | `"JOINT_TYPE"` | integer | 0 | **Required** |

**JSON Schema**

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
            "ELEM_MEMBER": {
              "type": "boolean",
              "description": "Allow Single Element Member",
              "default": false
            },
            "JOINT_TYPE": {
              "type": "integer",
              "description": "Joint Type",
              "enum": [
                0,
                1
              ],
              "default": 0
            }
          }
        }
      }
    }
  }
}
```


---

## 25. `INFS-VBEAM` — Interface shear - Virtual Beam（結合面抗剪 - 虛擬梁）<a id="infs-vbeam"></a>

> **功能** 輸入虛擬梁的結合面抗剪檢核條件。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/INFS-VBEAM
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 57945623457561](https://support.midasuser.com/hc/en-us/articles/57945623457561)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 以 ID 字符串為鍵的物件，每個條目表示一根虛擬梁（例如 "1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] SURFACE_CLASSIFICATION_I | `"SURFACE_CLASSIFICATION_I"` | object | - | Optional |
| 1.1 | └ [General] 表面類别 · 粗糙化（現澆板）: 0 · 整體澆築: 1 · 人工粗糙化（輕骨料混凝土）: 2 · 人工粗糙化（普通混凝土）: 3 · 未人工粗糙化: 4 · 錨固: 5 | `"SURFACE_CLASSIFICATION"` | integer | 0 | Optional |
| 1.2 | └ [General] 參與剪力傳遞的結合面斷面寬度 Bvi · 最小值: 0 | `"BVI"` | number | 0 | Optional |
| 1.3 | └ [General] 穿過結合面剪切面的鋼筋斷面面積 Avf · 最小值: 0 | `"AVF"` | number | 0 | Optional |
| 1.4 | └ [General] 穿過結合面剪切面的鋼筋降伏強度 Fy · 最小值: 0 | `"FY"` | number | 0 | Optional |
| 2 | [General] SURFACE_CLASSIFICATION_J | `"SURFACE_CLASSIFICATION_J"` | object | - | Optional |
| 2.1 | └ [General] 表面類别 · 粗糙化（現澆板）: 0 · 整體澆築: 1 · 人工粗糙化（輕骨料混凝土）: 2 · 人工粗糙化（普通混凝土）: 3 · 未人工粗糙化: 4 · 錨固: 5 | `"SURFACE_CLASSIFICATION"` | integer | 0 | Optional |
| 2.2 | └ [General] 參與剪力傳遞的結合面斷面寬度 Bvi · 最小值: 0 | `"BVI"` | number | 0 | Optional |
| 2.3 | └ [General] 穿過結合面剪切面的鋼筋斷面面積 Avf · 最小值: 0 | `"AVF"` | number | 0 | Optional |
| 2.4 | └ [General] 穿過結合面剪切面的鋼筋降伏強度 Fy · 最小值: 0 | `"FY"` | number | 0 | Optional |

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
      "description": "Object keyed by ID strings, where each entry represents a virtual beam (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "SURFACE_CLASSIFICATION_I": {
              "type": "object",
              "description": "SURFACE_CLASSIFICATION_I",
              "additionalProperties": false,
              "properties": {
                "SURFACE_CLASSIFICATION": {
                  "type": "integer",
                  "description": "Surface Classification",
                  "enum": [
                    0,
                    1,
                    2,
                    3,
                    4,
                    5
                  ],
                  "default": 0
                },
                "BVI": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Width of the interfacial cross-section engaged in shear transfer",
                  "default": 0
                },
                "AVF": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Cross-sectional area of reinforcement crossing the interfacial shear plane",
                  "default": 0
                },
                "FY": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Yield strength of reinforcement crossing the interfacial shear plane",
                  "default": 0
                }
              }
            },
            "SURFACE_CLASSIFICATION_J": {
              "type": "object",
              "description": "SURFACE_CLASSIFICATION_J",
              "additionalProperties": false,
              "properties": {
                "SURFACE_CLASSIFICATION": {
                  "type": "integer",
                  "description": "Surface Classification",
                  "enum": [
                    0,
                    1,
                    2,
                    3,
                    4,
                    5
                  ],
                  "default": 0
                },
                "BVI": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Width of the interfacial cross-section engaged in shear transfer",
                  "default": 0
                },
                "AVF": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Cross-sectional area of reinforcement crossing the interfacial shear plane",
                  "default": 0
                },
                "FY": {
                  "type": "number",
                  "minimum": 0,
                  "default": 0,
                  "description": "Yield strength of reinforcement crossing the interfacial shear plane"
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

- `INFS`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "201": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 1,
        "BVI": 0.6,
        "AVF": 0.000516,
        "FY": 413685
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 2,
        "BVI": 0.6,
        "AVF": 0.000387,
        "FY": 413685
      }
    }
  }
}
```

**回應**

```json
{
  "INFS": {
    "201": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 1,
        "BVI": 0.6,
        "AVF": 0.000516,
        "FY": 413685.0
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 2,
        "BVI": 0.6,
        "AVF": 0.000387,
        "FY": 413685.0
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/INFS-VBEAM"

payload = json.loads(r'''
{
  "Assign": {
    "201": {
      "SURFACE_CLASSIFICATION_I": {
        "SURFACE_CLASSIFICATION": 1,
        "BVI": 0.6,
        "AVF": 0.000516,
        "FY": 413685
      },
      "SURFACE_CLASSIFICATION_J": {
        "SURFACE_CLASSIFICATION": 2,
        "BVI": 0.6,
        "AVF": 0.000387,
        "FY": 413685
      }
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```

### 舊版韓文原文<a id="infs-vbeam-previous-ko"></a>

**原文** [韓文 57945623305113](https://support.midasuser.com/hc/ko/articles/57945623305113)

**原文 Active Methods** `POST` · `GET` · `PUT` · `DELETE`

> ⚠️ 舊版 Schema 將 INTERFACE_SHEAR 和 SURFACE_CLASSIFICATION 指定為必填。英文 Schema 不設該必填列表，並明確兩端 AVF·BVI·FY 的預設值為 0。

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 以 ID 字符串為鍵的物件，每個條目代表一個單元（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] SURFACE_CLASSIFICATION_I | `"SURFACE_CLASSIFICATION_I"` | object | - | Optional |
| 1.1 | └ [General] 表面類别 · 粗糙化（現澆板）: "0" · 整體澆築: "1" · 人工粗糙化（輕骨料混凝土）: "2" · 人工粗糙化（普通混凝土）: "3" · 未人工粗糙化: "4" · 錨固: "5" | `"SURFACE_CLASSIFICATION"` | integer | 0 | Optional |
| 1.2 | └ [General] Bvi 約束: · 取值範圍: >= 0 | `"BVI"` | number | - | Optional |
| 1.3 | └ [General] Avf 約束: · 取值範圍: >= 0 | `"AVF"` | number | - | Optional |
| 1.4 | └ [General] Fy 約束: · 取值範圍: >= 0 | `"FY"` | number | - | Optional |
| 2 | [General] SURFACE_CLASSIFICATION_J | `"SURFACE_CLASSIFICATION_J"` | object | - | Optional |
| 2.1 | └ [General] 表面類别 · 粗糙化（現澆板）: "0" · 整體澆築: "1" · 人工粗糙化（輕骨料混凝土）: "2" · 人工粗糙化（普通混凝土）: "3" · 未人工粗糙化: "4" · 錨固: "5" | `"SURFACE_CLASSIFICATION"` | integer | 0 | Optional |
| 2.2 | └ [General] Bvi 約束: · 取值範圍: >= 0 | `"BVI"` | number | - | Optional |
| 2.3 | └ [General] Avf 約束: · 取值範圍: >= 0 | `"AVF"` | number | - | Optional |
| 2.4 | └ [General] Fy 約束: · 取值範圍: >= 0 | `"FY"` | number | - | Optional |

**JSON Schema**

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
      "description": "Object keyed by ID strings, where each entry represents an element (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "INTERFACE_SHEAR",
            "SURFACE_CLASSIFICATION"
          ],
          "additionalProperties": false,
          "properties": {
            "SURFACE_CLASSIFICATION_I": {
              "type": "object",
              "description": "SURFACE_CLASSIFICATION_I",
              "additionalProperties": false,
              "x-ui": {
                "label": "SURFACE_CLASSIFICATION_I",
                "order": 3
              },
              "properties": {
                "SURFACE_CLASSIFICATION": {
                  "type": "integer",
                  "description": "Surface Classification",
                  "enum": [
                    0,
                    1,
                    2,
                    3,
                    4,
                    5
                  ],
                  "default": 0,
                  "x-ui": {
                    "component": "RadioGroup",
                    "label": "Surface Classification",
                    "order": 1
                  },
                  "x-enum-labels": {
                    "0": "Roughened (CIP slab)",
                    "1": "Monolithically",
                    "2": "Intentionally roughened (LWC)",
                    "3": "Intentionally roughened (NWC)",
                    "4": "Not intentionally roughened",
                    "5": "Anchored"
                  }
                },
                "BVI": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Width of the interfacial cross-section engaged in shear transfer",
                  "x-ui": {
                    "label": "Bvi",
                    "order": 1
                  }
                },
                "AVF": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Cross-sectional area of reinforcement crossing the interfacial shear plane",
                  "x-ui": {
                    "label": "Avf",
                    "order": 2
                  }
                },
                "FY": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Yield strength of reinforcement crossing the interfacial shear plane",
                  "x-ui": {
                    "label": "Fy",
                    "order": 3
                  }
                }
              }
            },
            "SURFACE_CLASSIFICATION_J": {
              "type": "object",
              "description": "SURFACE_CLASSIFICATION_J",
              "additionalProperties": false,
              "x-ui": {
                "label": "SURFACE_CLASSIFICATION_J",
                "order": 3
              },
              "properties": {
                "SURFACE_CLASSIFICATION": {
                  "type": "integer",
                  "description": "Surface Classification",
                  "enum": [
                    0,
                    1,
                    2,
                    3,
                    4,
                    5
                  ],
                  "default": 0,
                  "x-ui": {
                    "component": "RadioGroup",
                    "label": "Surface Classification",
                    "order": 1
                  },
                  "x-enum-labels": {
                    "0": "Roughened (CIP slab)",
                    "1": "Monolithically",
                    "2": "Intentionally roughened (LWC)",
                    "3": "Intentionally roughened (NWC)",
                    "4": "Not intentionally roughened",
                    "5": "Anchored"
                  }
                },
                "BVI": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Width of the interfacial cross-section engaged in shear transfer",
                  "x-ui": {
                    "label": "Bvi",
                    "order": 1
                  }
                },
                "AVF": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Cross-sectional area of reinforcement crossing the interfacial shear plane",
                  "x-ui": {
                    "label": "Avf",
                    "order": 2
                  }
                },
                "FY": {
                  "type": "number",
                  "minimum": 0,
                  "description": "Yield strength of reinforcement crossing the interfacial shear plane",
                  "x-ui": {
                    "label": "Fy",
                    "order": 3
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


---

## 26. `RPSC-VBEAM` — Longitudinal Rebar-Reinforcements - Virtual Beam（縱向鋼筋-配筋 - 虛擬梁）<a id="rpsc-vbeam"></a>

> **功能** 輸入虛擬梁的縱向鋼筋配筋資訊。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/RPSC-VBEAM
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 64738154715545](https://support.midasuser.com/hc/en-us/articles/64738154715545)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是虛擬斷面 ID（例如 "1"）。僅當模型中有虛擬梁且其 PSC 設計規範支持虛擬梁時可用。 | `"Assign"` | object | - | **Required** |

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
      "description": "Keyed object (dictionary). Each property name is a virtual section ID (e.g., \"1\"). Available only when the model has virtual beams and its PSC design code supports virtual beams.",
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
    "201": {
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
    "201": {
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/RPSC-VBEAM"

payload = json.loads(r'''
{
  "Assign": {
    "201": {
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

## 27. `DIDP-VBEAM` — Design Position - Virtual Beam（設計位置 - 虛擬梁）<a id="didp-vbeam"></a>

> **功能** 指定虛擬梁的 PSC 設計位置。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/DIDP-VBEAM
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 58078226966169](https://support.midasuser.com/hc/en-us/articles/58078226966169)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 以 ID 字符串為鍵的物件，每個條目表示一根虛擬梁（例如 "1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 彎矩類型 · 無: 0 · I: 1 · J: 2 · I & J: 3 | `"MOMENT_TYPE"` | integer | - | **Required** |
| 2 | [General] 剪力類型 · 無: 0 · I: 1 · J: 2 · I & J: 3 | `"SHEAR_TYPE"` | integer | - | **Required** |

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
      "description": "Object keyed by ID strings, where each entry represents a virtual beam (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "MOMENT_TYPE",
            "SHEAR_TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "MOMENT_TYPE": {
              "type": "integer",
              "description": "Moment Type",
              "enum": [
                0,
                1,
                2,
                3
              ]
            },
            "SHEAR_TYPE": {
              "type": "integer",
              "description": "Shear Type",
              "enum": [
                0,
                1,
                2,
                3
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

- `DIDP`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "201": {
      "MOMENT_TYPE": 2,
      "SHEAR_TYPE": 1
    }
  }
}
```

**回應**

```json
{
  "DIDP": {
    "201": {
      "MOMENT_TYPE": 2,
      "SHEAR_TYPE": 1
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/DIDP-VBEAM"

payload = json.loads(r'''
{
  "Assign": {
    "201": {
      "MOMENT_TYPE": 2,
      "SHEAR_TYPE": 1
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 28. `DIOP-VBEAM` — Output Position - Virtual Beam（輸出位置 - 虛擬梁）<a id="diop-vbeam"></a>

> **功能** 指定虛擬梁 PSC 設計結果的輸出位置。

### Input URI

```
{base url}/DESIGN/PSC/AASHTO-LRFD24/DIOP-VBEAM
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [英文 58094307410457](https://support.midasuser.com/hc/en-us/articles/58094307410457)

**Keyed Object Entry**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 以 ID 字符串為鍵的物件，每個條目表示一根虛擬梁（例如 "1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 抗彎強度 | `"MOMENT_STRENGTH"` | object | - | **Required** |
| 1.1 | └ [General] 正彎矩 · 無: 0 · I: 1 · J: 2 · I & J: 3 | `"POSITIVE_MOMENT"` | integer | - | **Required** |
| 1.2 | └ [General] 負彎矩 · 無: 0 · I: 1 · J: 2 · I & J: 3 | `"NEGATIVE_MOMENT"` | integer | - | **Required** |
| 2 | [General] 剪力類型 · 無: 0 · I: 1 · J: 2 · I & J: 3 | `"SHEAR_TYPE"` | integer | - | **Required** |
| 3 | [General] 扭矩類型 · 無: 0 · I: 1 · J: 2 · I & J: 3 | `"TORSION_TYPE"` | integer | - | **Required** |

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
      "description": "Object keyed by ID strings, where each entry represents a virtual beam (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [
            "MOMENT_STRENGTH",
            "SHEAR_TYPE",
            "TORSION_TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "MOMENT_STRENGTH": {
              "type": "object",
              "description": "Moment Strength",
              "additionalProperties": false,
              "required": [
                "POSITIVE_MOMENT",
                "NEGATIVE_MOMENT"
              ],
              "properties": {
                "POSITIVE_MOMENT": {
                  "type": "integer",
                  "description": "Positive Moment",
                  "enum": [
                    0,
                    1,
                    2,
                    3
                  ]
                },
                "NEGATIVE_MOMENT": {
                  "type": "integer",
                  "description": "Negative Moment",
                  "enum": [
                    0,
                    1,
                    2,
                    3
                  ]
                }
              }
            },
            "SHEAR_TYPE": {
              "type": "integer",
              "description": "Shear Type",
              "enum": [
                0,
                1,
                2,
                3
              ]
            },
            "TORSION_TYPE": {
              "type": "integer",
              "description": "Torsion Type",
              "enum": [
                0,
                1,
                2,
                3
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

- `DIOP`

### Request / Response JSON

**請求**

```json
{
  "Assign": {
    "46": {
      "SHEAR_TYPE": 0,
      "TORSION_TYPE": 0,
      "MOMENT_STRENGTH": {
        "POSITIVE_MOMENT": 3,
        "NEGATIVE_MOMENT": 3
      }
    }
  }
}
```

**回應**

```json
{
  "DIOP": {
    "46": {
      "MOMENT_STRENGTH": {
        "POSITIVE_MOMENT": 3,
        "NEGATIVE_MOMENT": 3
      },
      "SHEAR_TYPE": 0,
      "TORSION_TYPE": 0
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
URI = f"{BASE_URL}/DESIGN/PSC/AASHTO-LRFD24/DIOP-VBEAM"

payload = json.loads(r'''
{
  "Assign": {
    "46": {
      "SHEAR_TYPE": 0,
      "TORSION_TYPE": 0,
      "MOMENT_STRENGTH": {
        "POSITIVE_MOMENT": 3,
        "NEGATIVE_MOMENT": 3
      }
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```
