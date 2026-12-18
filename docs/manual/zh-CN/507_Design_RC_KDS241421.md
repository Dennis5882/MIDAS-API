# 507. Design Code – RC KDS 24 14 21:2021（桥梁钢筋混凝土设计）

> **非官方参考译文**，原文为 [507_Design_RC_KDS241421.md](../507_Design_RC_KDS241421.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

> **示例 Base URL (MIDAS Civil NX)** `https://moa-engineers.midasit.com:443/civil`  
> **认证请求头** `MAPI-Key: <발급된 키>`  
> **官方子目录** [KDS 24 14 21:2021 RC 设计](https://support.midasuser.com/hc/ko/articles/64738414827033)

涵盖桥梁 RC 构件的设计规范与荷载组合、构件分配、钢筋输入及设计执行。涵盖 **19 个**独立 URI 和正文 **19 节**。通用 URI 前缀为 `{base url}/DESIGN/RC/KDS-24-14-21-2021/<CODE>`。选择规范时使用 `{base url}/DESIGN/RC/DRC`。

---

## Endpoint 列表（19 节）<a id="endpoints"></a>

| No. | Endpoint | 功能 | Active Methods |
| --- | --- | --- | --- |
| 0 | [`DRC`](#drc) | 将桥梁 RC 设计规范设置为 KDS 24 14 21:2021 或进行查询。 | GET · PUT · DELETE |
| 1 | [`OPE_MEMB`](#ope_memb) | 将设计对象单元自动分配为 RC 构件。 | POST |
| 2 | [`DCTL`](#dctl) | 定义框架的设计条件。 | GET · PUT · DELETE |
| 3 | [`DCO`](#dco) | 设置桥梁 RC 设计规范的选项。 | GET · PUT · DELETE |
| 4 | [`KFAC`](#kfac) | 指定各构件的计算长度系数 K。 | POST · GET · PUT · DELETE |
| 5 | [`LTSR`](#ltsr) | 设置各构件的长细比限值。 | POST · GET · PUT · DELETE |
| 6 | [`LCMT`](#lcmt) | 设置设计所用的荷载组合类型。 | GET · PUT · DELETE |
| 7 | [`LCTB`](#lctb) | 查询参与非线性荷载工况的荷载及系数。 | GET · DELETE |
| 8 | [`MEMB`](#memb) | 管理 RC 设计对象单元的构件分配。 | POST · GET · PUT · DELETE |
| 9 | [`RCPL`](#rcpl) | 将板单元分配给 RC 设计用构件。 | POST · GET · PUT · DELETE |
| 10 | [`MBTP`](#mbtp) | 修改指定单元的构件类型。 | POST · GET · PUT · DELETE |
| 11 | [`MATD`](#matd) | 修改 RC 设计使用的混凝土和钢筋材料。 | GET · PUT · DELETE |
| 12 | [`CMFT`](#cmft) | 指定各构件的弯矩系数 Cm。 | POST · GET · PUT · DELETE |
| 13 | [`FMAG`](#fmag) | 指定各构件的弯矩放大系数 B1/δb 和 B2/δs。 | POST · GET · PUT · DELETE |
| 14 | [`SLTC`](#sltc) | 指定短期·长期荷载工况。 | GET · PUT · DELETE |
| 15 | [`LENG`](#leng) | 指定各构件的自由长度 L 和 Lb。 | POST · GET · PUT · DELETE |
| 16 | [`REBT`](#rebt) | 输入柱的一般截面钢筋。 | POST · GET · PUT · DELETE |
| 17 | [`RIBC`](#ribc) | 输入梁和柱截面的钢筋数据。 | GET · PUT · DELETE |
| 18 | [`PERFORM-DESIGN`](#perform-design) | 执行桥梁 RC 构件的设计。 | POST |

---

## 0. `DRC` — Design Code (KDS 24 14 21 : 2021)（设计规范）<a id="drc"></a>

> **功能** 将桥梁 RC 设计规范设置为 KDS 24 14 21:2021 或进行查询。

其他规范的 DRC 请参阅 [502 章 KDS 41](.././502_Design_RC_KDS41202022.md#design-rc-drc) 和 [504 章 AASHTO LRFD](.././504_Design_RC_AASHTO_LRFD.md#design-rc-drc)。

### Input URI

```
{base url}/DESIGN/RC/DRC
```

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738309723033](https://support.midasuser.com/hc/ko/articles/64738309723033)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 键控对象（字典）。每个属性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] RC 设计规范 · KDS 24 14 21 : 2021 | `"DGNCODE"` | string | KDS 24 14 21 : 2021 | **Required** |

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
              "default": "KDS 24 14 21 : 2021",
              "enum": [
                "KDS 24 14 21 : 2021"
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

官方响应示例的顶层 Key。

- `DRC`

> ⚠️ 官方响应示例的顶层 Key 为 `DRC`。KDS 41 20:2022 与 LRFD24/20 的官方示例使用 `DCON`。

### Request / Response JSON

**请求**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "KDS 24 14 21 : 2021"
    }
  }
}
```

**响应**

```json
{
  "DRC": {
    "1": {
      "DGNCODE": "KDS 24 14 21 : 2021"
    }
  }
}
```

### Python 示例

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
      "DGNCODE": "KDS 24 14 21 : 2021"
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 1. `OPE_MEMB` — Auto Member Assignment（自动构件分配）<a id="ope_memb"></a>

> **功能** 将设计对象单元自动分配为 RC 构件。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/OPE_MEMB
```

### Active Methods

`POST`

### Specifications

**原文** [韩文 64738338914329](https://support.midasuser.com/hc/ko/articles/64738338914329)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] Argument 对象 | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 分配类型 · 手动: "MANUAL" · 自动: "AUTO" | `"ASSIGN_TYPE"` | string | - | **Required** |
| 2 | [General] 选择类型 · 全部: "ALL" · 按选择: "SELECTION" | `"SELECTION_TYPE"` | string | SELECTION | Optional |
| 3 | [General] 单元列表 | `"ELEM_LIST"` | array | - | Optional |
| 4 | [General] 允许单个单元构成构件 | `"ALLOW_SINGLE"` | boolean | - | **Required** |

### JSON Schema

```json
{
  "type": "object",
  "description": "Member Assignment (Add/Replace) request schema (POST /DESIGN/RC/KDS-24-14-21-2021/OPE_MEMB)",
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

官方响应示例的顶层 Key。

- `MEMB`

### Request / Response JSON

**请求 — 自动，所选单元**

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

**请求 — 自动，全部单元**

```json
{
  "Argument": {
    "ASSIGN_TYPE": "AUTO",
    "SELECTION_TYPE": "ALL",
    "ALLOW_SINGLE": true
  }
}
```

**响应**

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

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/OPE_MEMB"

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

## 2. `DCTL` — Definition of Frame（框架定义）<a id="dctl"></a>

> **功能** 定义框架的设计条件。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/DCTL
```

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738329174425](https://support.midasuser.com/hc/ko/articles/64738329174425)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 键控对象（字典）。每个属性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 框架 X 方向 · Unbraced \| Sway："Unbraced Sway" · Braced \| Non-sway："Braced Non-sway" | `"FRAMEX"` | string | Unbraced Sway | Optional |
| 2 | [General] 框架 Y 方向 · Unbraced \| Sway："Unbraced Sway" · Braced \| Non-sway："Braced Non-sway" | `"FRAMEY"` | string | Unbraced Sway | Optional |
| 3 | [General] 设计类型 · 3-D："3D" · X-Z 平面："XZ" · Y-Z 平面："YZ" · X-Y 平面："XY" | `"DT"` | string | 3D | Optional |
| 4 | [General] 自动计算计算长度系数 | `"bAUTOKF"` | boolean | false | Optional |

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

官方响应示例的顶层 Key。

- `DCTL`

### Request / Response JSON

**请求**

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

**响应**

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

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/DCTL"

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

## 3. `DCO` — Design Code Option（设计规范选项）<a id="dco"></a>

> **功能** 设置桥梁 RC 设计规范的选项。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/DCO
```

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738299867033](https://support.midasuser.com/hc/ko/articles/64738299867033)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 单条设置记录：唯一可接受的键为 "1"。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] RC 设计规范 · KDS 24 14 21 : 2021 | `"DGNCODE"` | string | - | **Required** |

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
                "KDS 24 14 21 : 2021"
              ]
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

官方响应示例的顶层 Key。

- `DCO`

### Request / Response JSON

**请求**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "KDS 24 14 21 : 2021"
    }
  }
}
```

**响应**

```json
{
  "DCO": {
    "1": {
      "DGNCODE": "KDS 24 14 21 : 2021"
    }
  }
}
```

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/DCO"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "DGNCODE": "KDS 24 14 21 : 2021"
    }
  }
}
''')
response = requests.put(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 4. `KFAC` — Effective Length Factor (K)（计算长度系数）<a id="kfac"></a>

> **功能** 指定各构件的计算长度系数 K。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/KFAC
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738314048281](https://support.midasuser.com/hc/ko/articles/64738314048281)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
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

官方响应示例的顶层 Key。

- `KFAC`

### Request / Response JSON

**请求**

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

**响应**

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

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/KFAC"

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

## 5. `LTSR` — Limiting Slenderness Ratio（长细比限值）<a id="ltsr"></a>

> **功能** 设置各构件的长细比限值。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/LTSR
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738314188057](https://support.midasuser.com/hc/ko/articles/64738314188057)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 键控对象（字典）。每个属性名是单元 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 受压 | `"COMP"` | number | 200 | Optional |
| 2 | [General] 受拉 | `"TENS"` | number | 300 | Optional |
| 3 | [General] 不验算 | `"bNOTCHECK"` | boolean | false | Optional |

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

官方响应示例的顶层 Key。

- `LTSR`

### Request / Response JSON

**请求**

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

**响应**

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

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/LTSR"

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

## 6. `LCMT` — Load Combination Type（荷载组合类型）<a id="lcmt"></a>

> **功能** 设置设计所用的荷载组合类型。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/LCMT
```

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738323036057](https://support.midasuser.com/hc/ko/articles/64738323036057)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 单条设置记录：唯一可接受的键为 "1"。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 荷载组合 | `"LOAD_COMBINATIONS"` | array [object] | - | **Required** |
| 1.1 | └ [一般] 荷载组合 | `"NAME"` | string | - | **Required** |
| 1.2 | └ [一般] 极限状态 · 承载能力极限状态: "ULTIMATE" · 极端极限状态: "EXTREME" · 正常使用极限状态: "SERVICE" · 无（荷载组合列表）: "NONE" | `"LIMIT_STATE"` | string | - | **Required** |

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
          "title": "Load Combination Type",
          "type": "object",
          "required": [
            "LOAD_COMBINATIONS"
          ],
          "additionalProperties": false,
          "properties": {
            "LOAD_COMBINATIONS": {
              "type": "array",
              "minItems": 1,
              "description": "Concrete Design tab: load combinations to put into a limit state list. Combinations not listed keep their current list",
              "items": {
                "type": "object",
                "required": [
                  "NAME",
                  "LIMIT_STATE"
                ],
                "additionalProperties": false,
                "properties": {
                  "NAME": {
                    "type": "string",
                    "minLength": 1,
                    "description": "Name of an existing concrete load combination (Load Combination List)"
                  },
                  "LIMIT_STATE": {
                    "type": "string",
                    "description": "Limit state list the combination goes to. NONE removes it from all three lists",
                    "enum": [
                      "ULTIMATE",
                      "EXTREME",
                      "SERVICE",
                      "NONE"
                    ]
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

官方响应示例的顶层 Key。

- `LCMT`

### Request / Response JSON

**请求**

```json
{
  "Assign": {
    "1": {
      "LOAD_COMBINATIONS": [
        {
          "NAME": "cLCB1",
          "LIMIT_STATE": "ULTIMATE"
        },
        {
          "NAME": "cLCB2",
          "LIMIT_STATE": "EXTREME"
        },
        {
          "NAME": "cLCB3",
          "LIMIT_STATE": "SERVICE"
        }
      ]
    }
  }
}
```

**响应**

```json
{
  "LCMT": {
    "1": {
      "LOAD_COMBINATIONS": [
        {
          "NAME": "cLCB1",
          "LIMIT_STATE": "ULTIMATE"
        },
        {
          "NAME": "cLCB2",
          "LIMIT_STATE": "EXTREME"
        },
        {
          "NAME": "cLCB3",
          "LIMIT_STATE": "SERVICE"
        }
      ]
    }
  }
}
```

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/LCMT"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "LOAD_COMBINATIONS": [
        {
          "NAME": "cLCB1",
          "LIMIT_STATE": "ULTIMATE"
        },
        {
          "NAME": "cLCB2",
          "LIMIT_STATE": "EXTREME"
        },
        {
          "NAME": "cLCB3",
          "LIMIT_STATE": "SERVICE"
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

## 7. `LCTB` — Load Contribution for Nonlinear Load Case（非线性荷载工况的荷载贡献）<a id="lctb"></a>

> **功能** 查询参与非线性荷载工况的荷载及系数。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/LCTB
```

### Active Methods

`GET` · `DELETE`

### Specifications

**原文** [韩文 64738300405657](https://support.midasuser.com/hc/ko/articles/64738300405657)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 键控对象（字典）。每个属性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 荷载贡献名称 | `"NAME"` | string | - | **Required** |
| 2 | [General] 说明 | `"DESC"` | string |  | Optional |
| 3 | [General] 荷载贡献项 | `"BASE_ITEM"` | array [object] | - | **Required** |
| 3.1 | └ [General] 系数 | `"FACTOR"` | number | - | **Required** |
| 3.2 | └ [General] 荷载工况名称 | `"LOAD_CASE_NAME"` | string | - | **Required** |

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

官方响应示例的顶层 Key。

- `LCTB`

> ⚠️ 官方 Active Methods 列出了 GET 和 DELETE。带有 `Assign` 请求体的官方请求示例未标明方法。

### Request / Response JSON

**请求**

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

**响应**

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

### Python 示例

使用官方 Active Methods 中的 GET 进行查询。

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/LCTB"

response = requests.get(URI, headers=HEADERS)
response.raise_for_status()
print(response.json())
```


---

## 8. `MEMB` — Member Assignment（构件分配）<a id="memb"></a>

> **功能** 管理 RC 设计对象单元的构件分配。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/MEMB
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738314609689](https://support.midasuser.com/hc/ko/articles/64738314609689)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 键控对象（字典）。每个属性名是 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 单元列表 | `"AELEM"` | array | - | **Required** |
| 2 | [General] 反转局部方向 | `"bREVERSE"` | boolean | false | Optional |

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

官方响应示例的顶层 Key。

- `MEMB`

### Request / Response JSON

**请求**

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

**响应**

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

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/MEMB"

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

## 9. `RCPL` — Member Assignment (Plate)（构件分配（板））<a id="rcpl"></a>

> **功能** 将板单元分配给 RC 设计用构件。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/RCPL
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738323461145](https://support.midasuser.com/hc/ko/articles/64738323461145)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 键控对象（字典）。每个属性名是板设计构件 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 名称 | `"NAME"` | string | - | **Required** |
| 2 | [一般] 单元 | `"ELEM_LIST"` | array | - | **Required** |
| 3 | [一般] 设计类型 · 梁: "BEAM" · 墙: "WALL" | `"PLATE_MEMB"` | string | BEAM | Optional |
| 4 | [一般] 轴 · 局部: "LOCAL" · UCS: "UCS" | `"AXIS_TYPE"` | string | LOCAL | Optional |
| 5 | [当 AXIS_TYPE = "UCS" 时] UCS | `"UCS_NAME"` | string | - | **Required** |
| 6 | [当 AXIS_TYPE = "UCS" 时] 内力 · 单元: "ELEMENT" · 节点平均: "AVG. NODAL" | `"ANA_TYPE"` | string | ELEMENT | Optional |
| 7 | [当 AXIS_TYPE = "UCS" 时] 仅激活节点平均 (Avg.Nodal Active Only) | `"ACTIVE_ONLY"` | boolean | false | Optional |
| 8 | [当 AXIS_TYPE = "UCS" 时] 方向 · X 向 (Mxx): "X" · Y 向 (Myy): "Y" | `"DIR"` | string | X | Optional |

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
      "description": "Keyed object (dictionary). Each property name is a plate design member ID string (e.g., \"1\").",
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "title": "Member Assignment (Plate)",
          "type": "object",
          "required": [
            "NAME",
            "ELEM_LIST"
          ],
          "additionalProperties": false,
          "properties": {
            "NAME": {
              "type": "string",
              "minLength": 1,
              "description": "Design member name, unique across records (case-insensitive)"
            },
            "ELEM_LIST": {
              "type": "array",
              "minItems": 1,
              "items": {
                "type": "integer",
                "minimum": 1
              },
              "description": "Plate (or plane-stress) elements of this design member, all with one material and one thickness. Replaces the stored set"
            },
            "PLATE_MEMB": {
              "type": "string",
              "default": "BEAM",
              "description": "Design Type",
              "enum": [
                "BEAM",
                "WALL"
              ]
            },
            "AXIS_TYPE": {
              "type": "string",
              "default": "LOCAL",
              "description": "Plate Force Option: axis system of the design direction",
              "enum": [
                "LOCAL",
                "UCS"
              ]
            },
            "UCS_NAME": {
              "type": "string",
              "description": "Name of an existing Named UCS. Required when AXIS_TYPE is UCS"
            },
            "ANA_TYPE": {
              "type": "string",
              "default": "ELEMENT",
              "description": "Plate Force Option: result values used for design",
              "enum": [
                "ELEMENT",
                "AVG. NODAL"
              ]
            },
            "ACTIVE_ONLY": {
              "type": "boolean",
              "default": false,
              "description": "Avg.Nodal Active Only (used only when ANA_TYPE is AVG. NODAL)"
            },
            "DIR": {
              "type": "string",
              "default": "X",
              "description": "Design direction of the rebar. One element has at most one record per direction",
              "enum": [
                "X",
                "Y"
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

官方响应示例的顶层 Key。

- `RCPL`

### Request / Response JSON

**请求**

```json
{
  "Assign": {
    "1": {
      "NAME": "SDB",
      "ELEM_LIST": [
        8,
        9
      ],
      "PLATE_MEMB": "BEAM",
      "AXIS_TYPE": "LOCAL",
      "ANA_TYPE": "ELEMENT",
      "DIR": "X"
    },
    "2": {
      "NAME": "SDB-Y",
      "ELEM_LIST": [
        8,
        9
      ],
      "PLATE_MEMB": "BEAM",
      "AXIS_TYPE": "LOCAL",
      "ANA_TYPE": "AVG. NODAL",
      "ACTIVE_ONLY": true,
      "DIR": "Y"
    }
  }
}
```

**响应**

```json
{
  "RCPL": {
    "1": {
      "NAME": "SDB",
      "ELEM_LIST": [
        8,
        9
      ],
      "PLATE_MEMB": "BEAM",
      "AXIS_TYPE": "LOCAL",
      "ANA_TYPE": "ELEMENT",
      "ACTIVE_ONLY": false,
      "DIR": "X"
    },
    "2": {
      "NAME": "SDB-Y",
      "ELEM_LIST": [
        8,
        9
      ],
      "PLATE_MEMB": "BEAM",
      "AXIS_TYPE": "LOCAL",
      "ANA_TYPE": "AVG. NODAL",
      "ACTIVE_ONLY": true,
      "DIR": "Y"
    }
  }
}
```

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/RCPL"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "NAME": "SDB",
      "ELEM_LIST": [
        8,
        9
      ],
      "PLATE_MEMB": "BEAM",
      "AXIS_TYPE": "LOCAL",
      "ANA_TYPE": "ELEMENT",
      "DIR": "X"
    },
    "2": {
      "NAME": "SDB-Y",
      "ELEM_LIST": [
        8,
        9
      ],
      "PLATE_MEMB": "BEAM",
      "AXIS_TYPE": "LOCAL",
      "ANA_TYPE": "AVG. NODAL",
      "ACTIVE_ONLY": true,
      "DIR": "Y"
    }
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```


---

## 10. `MBTP` — Modify Member Type（修改构件类型）<a id="mbtp"></a>

> **功能** 修改指定单元的构件类型。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/MBTP
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738300815385](https://support.midasuser.com/hc/ko/articles/64738300815385)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 构件类型 · 梁: "BEAM" · 柱: "COLUMN" · 支撑: "BRACE" | `"TYPE"` | string | - | **Required** |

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

官方响应示例的顶层 Key。

- `MBTP`

### Request / Response JSON

**请求**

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

**响应**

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

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/MBTP"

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

## 11. `MATD` — Modify RC Materials（修改 RC 材料）<a id="matd"></a>

> **功能** 修改 RC 设计使用的混凝土和钢筋材料。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/MATD
```

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738300984857](https://support.midasuser.com/hc/ko/articles/64738300984857)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 键控对象（字典）。每个属性名是混凝土材料 ID 字符串（例："1"）：设计类型为混凝土的现有材料 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 设计用混凝土材料 | `"CONCRETE"` | object | - | **Required** |
| 1.1 | └ [一般] 规范 · 无（用户定义）: "None" · 材料数据库规范: "Standard" | `"CODE"` | string | - | **Required** |
| 1.2 | └ [一般] 标准规范 · KSCE-LSD15(RC) · KS01-Civil(RC) · KS-Civil(RC) · KS19(RC) · KS01(RC) · KS(RC) | `"STANDARD_CODE"` | string | - | Optional |
| 1.3 | └ [General] 等级 | `"GRADE"` | string | - | Optional |
| 1.4 | └ [当 CODE = "None (user-defined)" 时] 名称 | `"NAME"` | string | - | **Required** |
| 1.5 | └ [当 CODE = "None (user-defined)" 时] 规定抗压强度 (fc\|fck) · 最小值: 0 | `"FC"` | number | - | **Required** |
| 1.3 | └ [当 STANDARD_CODE = "KSCE-LSD15(RC)" 时] 等级 · C15 · C18 · C21 · C24 · C27 · C30 · C35 · C40 · C45 · C50 · C55 · C60 · C65 · C70 · C75 · C80 · C85 · C90 · C95 | `"GRADE"` | string | - | Optional |
| 1.3 | └ [当 STANDARD_CODE in ["KS01-Civil(RC)", "KS19(RC)", "KS01(RC)"] 时] 等级 · C15 · C18 · C21 · C24 · C27 · C30 · C35 · C40 · C45 · C49 · C50 · C55 · C60 · C65 · C70 · C75 · C80 · C85 · C90 · C95 | `"GRADE"` | string | - | Optional |
| 1.3 | └ [当 STANDARD_CODE in ["KS-Civil(RC)", "KS(RC)"] 时] 等级 · C150 · C180 · C210 · C240 · C270 · C300 · C350 · C400 · C450 · C500 · C550 · C600 · C650 · C700 | `"GRADE"` | string | - | Optional |
| 2 | [一般] 设计用钢筋材料 | `"REBAR"` | object | - | **Required** |
| 2.1 | └ [一般] 规范 · 无（用户定义）: "None" · 材料数据库规范: "Standard" | `"CODE"` | string | - | **Required** |
| 2.2 | └ [一般] 标准规范 · KSCE-LSD15(RC) · KS01-Civil(RC) · KS-Civil(RC) · KS19(RC) · KS01(RC) · KS(RC) | `"STANDARD_CODE"` | string | - | Optional |
| 2.3 | └ [一般] 主筋等级 | `"MAIN_REBAR_GRADE"` | string | - | Optional |
| 2.4 | └ [一般] 次要钢筋等级 | `"SUB_REBAR_GRADE"` | string | - | Optional |
| 2.5 | └ [当 CODE = "None (user-defined)" 时] 主筋名称 | `"MAIN_REBAR_NAME"` | string | - | **Required** |
| 2.6 | └ [当 CODE = "None (user-defined)" 时] 次要钢筋名称 | `"SUB_REBAR_NAME"` | string | - | **Required** |
| 2.7 | └ [当 CODE = "None (user-defined)" 时] Fy · 最小值: 0 | `"FY"` | number | - | **Required** |
| 2.8 | └ [当 CODE = "None (user-defined)" 时] Fys · 最小值: 0 | `"FYS"` | number | - | **Required** |
| 2.3 | └ [当 STANDARD_CODE in ["KSCE-LSD15(RC)", "KS01-Civil(RC)", "KS01(RC)"] 时] 主筋等级 · SD240 · SD300 · SD350 · SD400 · SD500 · SD600 | `"MAIN_REBAR_GRADE"` | string | - | Optional |
| 2.4 | └ [当 STANDARD_CODE in ["KSCE-LSD15(RC)", "KS01-Civil(RC)", "KS01(RC)"] 时] 次要钢筋等级 · SD240 · SD300 · SD350 · SD400 · SD500 · SD600 | `"SUB_REBAR_GRADE"` | string | - | Optional |
| 2.3 | └ [当 STANDARD_CODE in ["KS-Civil(RC)", "KS(RC)"] 时] 主筋等级 · SD24 · SD30 · SD35 · SD40 · SD50 | `"MAIN_REBAR_GRADE"` | string | - | Optional |
| 2.4 | └ [当 STANDARD_CODE in ["KS-Civil(RC)", "KS(RC)"] 时] 次要钢筋等级 · SD24 · SD30 · SD35 · SD40 · SD50 | `"SUB_REBAR_GRADE"` | string | - | Optional |
| 2.3 | └ [当 STANDARD_CODE = "KS19(RC)" 时] 主筋等级 · SD300 · SD400 · SD500 · SD600 · SD700 · SD400S · SD500S · SD600S | `"MAIN_REBAR_GRADE"` | string | - | Optional |
| 2.4 | └ [当 STANDARD_CODE = "KS19(RC)" 时] 次要钢筋等级 · SD300 · SD400 · SD500 · SD600 · SD700 · SD400S · SD500S · SD600S | `"SUB_REBAR_GRADE"` | string | - | Optional |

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
      "description": "Keyed object (dictionary). Each property name is a concrete material ID string (e.g., \"1\"): an existing material whose design type is concrete",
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
              "description": "Concrete material for design",
              "required": [
                "CODE"
              ],
              "additionalProperties": false,
              "properties": {
                "CODE": {
                  "type": "string",
                  "enum": [
                    "None",
                    "Standard"
                  ],
                  "description": "Concrete code kind: \"Standard\" = a Korean material DB code given in STANDARD_CODE; \"None\" = user-defined concrete"
                },
                "STANDARD_CODE": {
                  "type": "string",
                  "enum": [
                    "KSCE-LSD15(RC)",
                    "KS01-Civil(RC)",
                    "KS-Civil(RC)",
                    "KS19(RC)",
                    "KS01(RC)",
                    "KS(RC)"
                  ],
                  "description": "Korean material DB code of the concrete. Required when CODE is Standard"
                },
                "GRADE": {
                  "type": "string",
                  "description": "Concrete grade of STANDARD_CODE (list depends on the code). Required when CODE is Standard; fck is then taken from the DB"
                },
                "NAME": {
                  "type": "string",
                  "minLength": 1,
                  "description": "User-defined concrete name. Required when CODE is None (the Grade field becomes Name in the dialog)"
                },
                "FC": {
                  "type": "number",
                  "exclusiveMinimum": 0,
                  "description": "Specified compressive strength fck, model stress unit, > 0. Required when CODE is None; ignored when CODE is Standard (the grade value is used)"
                }
              }
            },
            "REBAR": {
              "type": "object",
              "description": "Rebar material for design",
              "required": [
                "CODE"
              ],
              "additionalProperties": false,
              "properties": {
                "CODE": {
                  "type": "string",
                  "enum": [
                    "None",
                    "Standard"
                  ],
                  "description": "Rebar code kind: \"Standard\" = a Korean material DB code given in STANDARD_CODE; \"None\" = user-defined rebar"
                },
                "STANDARD_CODE": {
                  "type": "string",
                  "enum": [
                    "KSCE-LSD15(RC)",
                    "KS01-Civil(RC)",
                    "KS-Civil(RC)",
                    "KS19(RC)",
                    "KS01(RC)",
                    "KS(RC)"
                  ],
                  "description": "Korean material DB code of the rebar. Required when CODE is Standard"
                },
                "MAIN_REBAR_GRADE": {
                  "type": "string",
                  "description": "Main rebar grade of STANDARD_CODE. Required when CODE is Standard; fy is then taken from the DB"
                },
                "SUB_REBAR_GRADE": {
                  "type": "string",
                  "description": "Sub-rebar (shear rebar) grade of STANDARD_CODE. Required when CODE is Standard; fys is then taken from the DB"
                },
                "MAIN_REBAR_NAME": {
                  "type": "string",
                  "minLength": 1,
                  "description": "User-defined main rebar name. Required when CODE is None"
                },
                "SUB_REBAR_NAME": {
                  "type": "string",
                  "minLength": 1,
                  "description": "User-defined sub-rebar name. Required when CODE is None"
                },
                "FY": {
                  "type": "number",
                  "exclusiveMinimum": 0,
                  "description": "Main rebar yield strength fy, model stress unit, > 0. Required when CODE is None; ignored when CODE is Standard"
                },
                "FYS": {
                  "type": "number",
                  "exclusiveMinimum": 0,
                  "description": "Sub-rebar yield strength fys, model stress unit, > 0. Required when CODE is None; ignored when CODE is Standard"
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

官方响应示例的顶层 Key。

- `MATD`

### Request / Response JSON

**请求**

```json
{
  "Assign": {
    "1": {
      "CONCRETE": {
        "CODE": "Standard",
        "STANDARD_CODE": "KS19(RC)",
        "GRADE": "C30"
      },
      "REBAR": {
        "CODE": "Standard",
        "STANDARD_CODE": "KS19(RC)",
        "MAIN_REBAR_GRADE": "SD400",
        "SUB_REBAR_GRADE": "SD400"
      }
    }
  }
}
```

**响应**

```json
{
  "MATD": {
    "1": {
      "CONCRETE": {
        "CODE": "Standard",
        "STANDARD_CODE": "KS19(RC)",
        "GRADE": "C30",
        "FC": 30000
      },
      "REBAR": {
        "CODE": "Standard",
        "STANDARD_CODE": "KS19(RC)",
        "MAIN_REBAR_GRADE": "SD400",
        "SUB_REBAR_GRADE": "SD400",
        "FY": 400000,
        "FYS": 400000
      }
    }
  }
}
```

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/MATD"

payload = json.loads(r'''
{
  "Assign": {
    "1": {
      "CONCRETE": {
        "CODE": "Standard",
        "STANDARD_CODE": "KS19(RC)",
        "GRADE": "C30"
      },
      "REBAR": {
        "CODE": "Standard",
        "STANDARD_CODE": "KS19(RC)",
        "MAIN_REBAR_GRADE": "SD400",
        "SUB_REBAR_GRADE": "SD400"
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

## 12. `CMFT` — Moment Factor (Cm)（弯矩系数）<a id="cmft"></a>

> **功能** 指定各构件的弯矩系数 Cm。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/CMFT
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738323971737](https://support.midasuser.com/hc/ko/articles/64738323971737)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 键控对象（字典）。每个属性名是单元 ID 字符串（例："1"）。Element Type = Element。虚拟梁使用 /DESIGN/RC/KDS-24-14-21-2021/CMFT-VBEAM。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] Cmy · 范围: 0~1 | `"CMY"` | number | 0 | Optional |
| 2 | [General] Cmz · 范围: 0~1 | `"CMZ"` | number | 0 | Optional |
| 3 | [General] 由程序计算 | `"OPT_AUTO"` | boolean | false | Optional |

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
      "description": "Keyed object (dictionary). Each property name is an element ID string (e.g., \"1\"). Element Type = Element. Virtual beams use /DESIGN/RC/KDS-24-14-21-2021/CMFT-VBEAM.",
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

官方响应示例的顶层 Key。

- `CMFT`

### Request / Response JSON

**请求**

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

**响应**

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

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/CMFT"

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

## 13. `FMAG` — Moment Magnifier (B1/Delta_b, B2/Delta_s)（弯矩放大系数）<a id="fmag"></a>

> **功能** 指定各构件的弯矩放大系数 B1/δb 和 B2/δs。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/FMAG
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738301246745](https://support.midasuser.com/hc/ko/articles/64738301246745)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 键控对象（字典）。每个属性名是单元 ID 字符串（例："1"）。Element Type = Element。虚拟梁使用 /DESIGN/RC/KDS-24-14-21-2021/FMAG-VBEAM。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] B1y\|Delta_by · 范围: 1~100 | `"B1Y_DELTA_BY"` | number | 1 | Optional |
| 2 | [General] B1z\|Delta_bz · 范围: 1~100 | `"B1Z_DELTA_BZ"` | number | 1 | Optional |
| 3 | [General] B2y\|Delta_sy · 范围: 1~100 | `"B2Y_DELTA_SY"` | number | 1 | Optional |
| 4 | [General] B2z\|Delta_sz · 范围: 1~100 | `"B2Z_DELTA_SZ"` | number | 1 | Optional |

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
      "description": "Keyed object (dictionary). Each property name is an element ID string (e.g., \"1\"). Element Type = Element. Virtual beams use /DESIGN/RC/KDS-24-14-21-2021/FMAG-VBEAM.",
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

官方响应示例的顶层 Key。

- `FMAG`

### Request / Response JSON

**请求**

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

**响应**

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

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/FMAG"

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

## 14. `SLTC` — Short/Long term Load Case（短期/长期荷载工况）<a id="sltc"></a>

> **功能** 指定短期·长期荷载工况。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/SLTC
```

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738301388313](https://support.midasuser.com/hc/ko/articles/64738301388313)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 单条设置记录：唯一可接受的键为 "1"。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 长期 | `"LONG_TERM_LOADS"` | array [object] | - | Optional |
| 1.1 | └ [General] 荷载工况 | `"LOAD_CASE_NAME"` | string | - | **Required** |
| 2 | [General] 短期 | `"SHORT_TERM_LOADS"` | array [object] | - | Optional |
| 2.1 | └ [General] 荷载工况 | `"LOAD_CASE_NAME"` | string | - | **Required** |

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

官方响应示例的顶层 Key。

- `SLTC`

### Request / Response JSON

**请求**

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

**响应**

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

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/SLTC"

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

## 15. `LENG` — Unbraced Length (L, Lb)（自由长度）<a id="leng"></a>

> **功能** 指定各构件的自由长度 L 和 Lb。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/LENG
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738331110681](https://support.midasuser.com/hc/ko/articles/64738331110681)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 键控对象（字典）。每个属性名是 ID 字符串（例："1"）。Element Type = Element。虚拟梁使用 /DESIGN/RC/KDS-24-14-21-2021/LENG-VBEAM。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] Ly · 最小值: 0 | `"LY"` | number | 0 | Optional |
| 2 | [General] Lz · 最小值: 0 | `"LZ"` | number | 0 | Optional |
| 3 | [General] Lb · 最小值: 0 | `"LB"` | number | 0 | Optional |
| 4 | [General] 不考虑 | `"bNOTUSE"` | boolean | false | Optional |
| 3 | [当 bNOTUSE = true 时] Lb · 0 · 最小值: 0 | `"LB"` | number | 0 | Optional |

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
      "description": "Keyed object (dictionary). Each property name is an ID string (e.g., \"1\"). Element Type = Element. Virtual beams use /DESIGN/RC/KDS-24-14-21-2021/LENG-VBEAM.",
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

官方响应示例的顶层 Key。

- `LENG`

### Request / Response JSON

**请求**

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

**响应**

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

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/LENG"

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

## 16. `REBT` — Column General Section Rebar（柱一般截面钢筋）<a id="rebt"></a>

> **功能** 输入柱的一般截面钢筋。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/REBT
```

### Active Methods

`POST` · `GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738324659225](https://support.midasuser.com/hc/ko/articles/64738324659225)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 键控对象（字典）。每个属性名是一般截面的截面 ID 字符串（例："4"）。写入截面时会删除使用该截面的单元的构件级钢筋（RBTE） | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 原点类型 · 形心: "CENTROID" · 左下: "LEFT BOTTOM" | `"ORIGIN_TYPE"` | string | CENTROID | Optional |
| 2 | [一般] I 端和 J 端采用相同钢筋数据（主筋） | `"SAME_IJ_MAIN"` | boolean | true | Optional |
| 3 | [一般] 主筋 (I) | `"MAIN_BAR_I"` | array [object] | - | Optional |
| 3.1 | └ [General] 编号 · 最小值: 1 | `"NUM"` | integer | - | Optional |
| 3.2 | └ [General] 钢筋 | `"NAME"` | string | - | Optional |
| 3.3 | └ [General] y | `"Y"` | number | - | Optional |
| 3.4 | └ [General] z | `"Z"` | number | - | Optional |
| 4 | [一般] 主筋 (J) | `"MAIN_BAR_J"` | array [object] | - | Optional |
| 4.1 | └ [General] 编号 · 最小值: 1 | `"NUM"` | integer | - | Optional |
| 4.2 | └ [General] 钢筋 | `"NAME"` | string | - | Optional |
| 4.3 | └ [General] y | `"Y"` | number | - | Optional |
| 4.4 | └ [General] z | `"Z"` | number | - | Optional |
| 5 | [一般] I 端和 J 端采用相同钢筋数据（抗剪钢筋） | `"SAME_IJ_SHEAR"` | boolean | true | Optional |
| 6 | [一般] 抗剪钢筋 (I) | `"SHEAR_BAR_I"` | object | - | Optional |
| 6.1 | └ [General] 钢筋 | `"NAME"` | string | - | Optional |
| 6.2 | └ [一般] Y 向数量 · 最小值: 0 | `"LEG_Y"` | integer | - | Optional |
| 6.3 | └ [一般] Z 向数量 · 最小值: 0 | `"LEG_Z"` | integer | - | Optional |
| 6.4 | └ [一般] X 向间距 · 最小值: 0 | `"DIST"` | number | - | Optional |
| 7 | [一般] 抗剪钢筋 (J) | `"SHEAR_BAR_J"` | object | - | Optional |
| 7.1 | └ [General] 钢筋 | `"NAME"` | string | - | Optional |
| 7.2 | └ [一般] Y 向数量 · 最小值: 0 | `"LEG_Y"` | integer | - | Optional |
| 7.3 | └ [一般] Z 向数量 · 最小值: 0 | `"LEG_Z"` | integer | - | Optional |
| 7.4 | └ [一般] X 向间距 · 最小值: 0 | `"DIST"` | number | - | Optional |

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
            "SAME_IJ_MAIN": {
              "type": "boolean",
              "default": true,
              "description": "Apply same rebar data to both I and J-end (Main Rebar tab). When true the J-end main bars are copied from the I end on save, so MAIN_BAR_J is discarded"
            },
            "MAIN_BAR_I": {
              "type": "array",
              "description": "I-end main bars (Main Rebar tab, I). Omitting the array leaves the stored bars unchanged; when present, entries are merged by NUM. At least one bar must remain. Collection items are paired with the stored items by request position and missing properties are filled in from them, so read the record with GET, edit it and send every property of every item back. A bar cannot be removed with PUT: to remove bars, DELETE the record and POST the bars to keep",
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
            "MAIN_BAR_J": {
              "type": "array",
              "description": "J-end main bars (Main Rebar tab, J). Used only when SAME_IJ_MAIN is false; then at least one bar must remain. Same item rule as MAIN_BAR_I: send every property of every item. A bar cannot be removed with PUT: to remove bars, DELETE the record and POST the bars to keep",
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
            "SAME_IJ_SHEAR": {
              "type": "boolean",
              "default": true,
              "description": "Apply same rebar data to both I and J-end (Shear Rebar tab). When true SHEAR_BAR_J is copied from SHEAR_BAR_I on save"
            },
            "SHEAR_BAR_I": {
              "type": "object",
              "additionalProperties": false,
              "description": "I-end shear (stirrup) bar (Shear Rebar tab, I). Omitted leaves the stored value unchanged",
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
            },
            "SHEAR_BAR_J": {
              "type": "object",
              "additionalProperties": false,
              "description": "J-end shear (stirrup) bar (Shear Rebar tab, J). Omitted leaves the stored value unchanged. Overwritten from SHEAR_BAR_I when SAME_IJ_SHEAR is true",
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

官方响应示例的顶层 Key。

- `REBT`

### Request / Response JSON

**请求**

```json
{
  "Assign": {
    "4": {
      "ORIGIN_TYPE": "CENTROID",
      "SAME_IJ_MAIN": true,
      "MAIN_BAR_I": [
        {
          "NUM": 1,
          "NAME": "D25",
          "Y": 220,
          "Z": 220
        },
        {
          "NUM": 2,
          "NAME": "D25",
          "Y": -220,
          "Z": 220
        },
        {
          "NUM": 3,
          "NAME": "D25",
          "Y": -220,
          "Z": -220
        },
        {
          "NUM": 4,
          "NAME": "D25",
          "Y": 220,
          "Z": -220
        }
      ],
      "SAME_IJ_SHEAR": true,
      "SHEAR_BAR_I": {
        "NAME": "D13",
        "LEG_Y": 2,
        "LEG_Z": 2,
        "DIST": 150
      }
    }
  }
}
```

**响应**

```json
{
  "REBT": {
    "4": {
      "ORIGIN_TYPE": "CENTROID",
      "SAME_IJ_MAIN": true,
      "MAIN_BAR_I": [
        {
          "NUM": 1,
          "NAME": "D25",
          "Y": 220,
          "Z": 220
        },
        {
          "NUM": 2,
          "NAME": "D25",
          "Y": -220,
          "Z": 220
        },
        {
          "NUM": 3,
          "NAME": "D25",
          "Y": -220,
          "Z": -220
        },
        {
          "NUM": 4,
          "NAME": "D25",
          "Y": 220,
          "Z": -220
        }
      ],
      "MAIN_BAR_J": [
        {
          "NUM": 1,
          "NAME": "D25",
          "Y": 220,
          "Z": 220
        },
        {
          "NUM": 2,
          "NAME": "D25",
          "Y": -220,
          "Z": 220
        },
        {
          "NUM": 3,
          "NAME": "D25",
          "Y": -220,
          "Z": -220
        },
        {
          "NUM": 4,
          "NAME": "D25",
          "Y": 220,
          "Z": -220
        }
      ],
      "SAME_IJ_SHEAR": true,
      "SHEAR_BAR_I": {
        "NAME": "D13",
        "LEG_Y": 2,
        "LEG_Z": 2,
        "DIST": 150
      },
      "SHEAR_BAR_J": {
        "NAME": "D13",
        "LEG_Y": 2,
        "LEG_Z": 2,
        "DIST": 150
      }
    }
  }
}
```

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/REBT"

payload = json.loads(r'''
{
  "Assign": {
    "4": {
      "ORIGIN_TYPE": "CENTROID",
      "SAME_IJ_MAIN": true,
      "MAIN_BAR_I": [
        {
          "NUM": 1,
          "NAME": "D25",
          "Y": 220,
          "Z": 220
        },
        {
          "NUM": 2,
          "NAME": "D25",
          "Y": -220,
          "Z": 220
        },
        {
          "NUM": 3,
          "NAME": "D25",
          "Y": -220,
          "Z": -220
        },
        {
          "NUM": 4,
          "NAME": "D25",
          "Y": 220,
          "Z": -220
        }
      ],
      "SAME_IJ_SHEAR": true,
      "SHEAR_BAR_I": {
        "NAME": "D13",
        "LEG_Y": 2,
        "LEG_Z": 2,
        "DIST": 150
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

## 17. `RIBC` — Rebar Input (Beam, Column Section)（钢筋输入（梁、柱截面））<a id="ribc"></a>

> **功能** 输入梁和柱截面的钢筋数据。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/RIBC
```

### Active Methods

`GET` · `PUT` · `DELETE`

### Specifications

**原文** [韩文 64738316031641](https://support.midasuser.com/hc/ko/articles/64738316031641)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 键控对象（字典）。每个属性名是设计截面 ID 字符串（例："1"）。 | `"Assign"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [General] 构件类型 · 梁截面: "BEAM" · 柱截面: "COLUMN" | `"MEMBTYPE"` | string | - | **Required** |
| 2 | [一般] 裂缝验算 · 干燥: 0 · 潮湿: 1 · 腐蚀: 2 · 严重腐蚀: 3 | `"ENVTYPE"` | integer | - | Optional |
| 3 | [当 MEMBTYPE = "Beam Section" 时] 梁截面 | `"BEAM"` ¹⁾ | object | - | **Required** |
| 4 | [当 MEMBTYPE = "Column Section" 时] 柱截面 | `"COLM"` ²⁾ | object | - | **Required** |

**梁截面 ¹⁾**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 与 i 端相同 (I, M, J) | `"OPTION_IMJSAME"` | boolean | false | Optional |
| 2 | 主筋 | `"vMAIN"` | array [object] | - | Optional |
| 2.1 | └ 位置 · i 端: "I" · 中部: "M" · j 端: "J" | `"SECTOR"` | string | - | **Required** |
| 2.2 | └ 上部 | `"POS_TOP_LAYERS"` | array [object] | - | Optional |
| 2.2.1 | 　　└ 层 · 范围: 1~10 | `"LAYER"` | integer | - | **Required** |
| 2.2.2 | 　　└ 根数 · 最小值: 1 | `"BAR_NUM"` | integer | - | **Required** |
| 2.2.3 | 　　└ 规格1 | `"BAR_NAME1"` | string | - | **Required** |
| 2.2.4 | 　　└ 规格2 | `"BAR_NAME2"` | string |  | Optional |
| 2.2.5 | 　　└ Dt · 最小值: 0 | `"dD"` | number | - | **Required** |
| 2.3 | └ 下部 | `"POS_BOT_LAYERS"` | array [object] | - | Optional |
| 2.3.1 | 　　└ 层 · 范围: 1~10 | `"LAYER"` | integer | - | **Required** |
| 2.3.2 | 　　└ 根数 · 最小值: 1 | `"BAR_NUM"` | integer | - | **Required** |
| 2.3.3 | 　　└ 规格1 | `"BAR_NAME1"` | string | - | **Required** |
| 2.3.4 | 　　└ 规格2 | `"BAR_NAME2"` | string |  | Optional |
| 2.3.5 | 　　└ Db · 最小值: 0 | `"dD"` | number | - | **Required** |
| 3 | 箍筋 | `"vSUB_BAR"` | array [object] | - | Optional |
| 3.1 | └ 位置 · i 端: "I" · 中部: "M" · j 端: "J" | `"SECTOR"` | string | - | **Required** |
| 3.2 | └ 规格 | `"SUB_BARNAME"` | string | - | **Required** |
| 3.3 | └ 间距 · 最小值: 0 | `"dSUB_BARDIST"` | number | - | **Required** |
| 3.4 | └ 数量 · 范围: 2~99 | `"dSUB_BARNUM"` | number | - | **Required** |
| 3.5 | └ 角度 | `"dSUB_BARANGLE"` | number | - | Optional |

**柱截面 ²⁾**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 钢筋数据 | `"vLAYER"` | array [object] | - | Optional |
| 1.1 | └ 层 · 范围: 1~5 | `"INDEX"` | integer | - | **Required** |
| 1.2 | └ Dc · 最小值: 0 | `"dDc"` | number | - | **Required** |
| 1.3 | └ 位置 | `"vPOSITION"` | array [object] | - | **Required** |
| 1.3.1 | 　　└ 位置 · Pos1: "P1" · Pos2: "P2" · Pos3: "P3" | `"POSITION"` | string | - | **Required** |
| 1.3.2 | 　　└ 等分数 N · 最小值: 0 | `"BAR_NUM"` | integer | - | **Required** |
| 1.3.3 | 　　└ 规格1 | `"BAR_NAME1"` | string | - | **Required** |
| 1.3.4 | 　　└ 规格2 | `"BAR_NAME2"` | string |  | Optional |
| 2 | 箍筋类型 | `"SUB_BAR"` | object | - | Optional |
| 2.1 | └ 箍筋/螺旋箍筋规格 | `"SUBBAR_NAME"` | string | - | **Required** |
| 2.2 | └ 间距 · 最小值: 0 | `"SUBBAR_DIST"` | number | - | **Required** |
| 2.3 | └ 数量 · 范围: 2~99 | `"SUBBAR_NUM"` | number | - | Optional |
| 2.4 | └ y 向数量 · 范围: 2~99 | `"SUBBAR_NUM_Y"` | number | - | Optional |
| 2.5 | └ z 向数量 · 范围: 2~99 | `"SUBBAR_NUM_Z"` | number | - | Optional |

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
          "title": "Rebar Input",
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
              "description": "Crack Checking exposure condition (beam section). Omitted keeps the stored value",
              "enum": [
                0,
                1,
                2,
                3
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

官方响应示例的顶层 Key。

- `RIBC`

### Request / Response JSON

**请求**

```json
{
  "Assign": {
    "2": {
      "MEMBTYPE": "BEAM",
      "ENVTYPE": 2,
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

**响应**

```json
{
  "RIBC": {
    "2": {
      "MEMBTYPE": "BEAM",
      "ENVTYPE": 2,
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

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/RIBC"

payload = json.loads(r'''
{
  "Assign": {
    "2": {
      "MEMBTYPE": "BEAM",
      "ENVTYPE": 2,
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

## 18. `PERFORM-DESIGN` — Perform Design（执行设计）<a id="perform-design"></a>

> **功能** 执行桥梁 RC 构件的设计。

### Input URI

```
{base url}/DESIGN/RC/KDS-24-14-21-2021/PERFORM-DESIGN
```

### Active Methods

`POST`

### Specifications

**原文** [韩文 64738331596057](https://support.midasuser.com/hc/ko/articles/64738331596057)

**Keyed Object Entry**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 执行设计：将单元连同 UMD Select Position 对话框中的选项一并交给外部设计程序 UMD（midas UMD）。需要分析结果、已安装的 UMD 及 LSD 选项许可证。设计结果保留在 UMD 中（无 Civil 结果表格） | `"Argument"` | object | - | **Required** |

**Item (Value Object Schema)**

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [一般] 单元 | `"ELEMS"` | object | - | Optional |
| 1.1 | └ [General] 逐个指定 ID | `"KEYS"` | array | - | Optional |
| 1.2 | └ [General] 指定 ID 范围 | `"TO"` | string | - | Optional |
| 2 | [一般] 抗震性能 | `"SEISMIC"` | boolean | false | Optional |
| 3 | [当 SEISMIC = true 时] 选择 RC 设计 · COLUMN | `"RC_TYPE"` | string | BEAM | **Required** |
| 4 | [当 SEISMIC = true 时] 自动设计 | `"RC_AUTO"` | boolean | false | Optional |
| 5 | [当 SEISMIC = true 时] I | `"POS_I"` | boolean | true | Optional |
| 6 | [当 SEISMIC = true 时] 中部 | `"POS_M"` | boolean | false | Optional |
| 7 | [当 SEISMIC = true 时] J | `"POS_J"` | boolean | true | Optional |
| 8 | [当 SEISMIC = true 时] UMD 模式 · 列表: "LIST" · 最优: "OPTIMUM" · 编辑: "EDIT" | `"UMD_MODE"` | string | LIST | Optional |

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
      "description": "Perform Design: hands the elements over to the external design program UMD (midas UMD) with the options of the UMD Select Position dialog. Needs analysis results, an installed UMD and the LSD option licence. Design results stay in UMD (no Civil result table)",
      "properties": {
        "ELEMS": {
          "type": "object",
          "description": "Element selection (the elements selected before Perform Design). Omitted = connect UMD only (nothing is handed over).",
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
        "SEISMIC": {
          "type": "boolean",
          "default": false,
          "description": "Seismic Performance. Columns only (RC_TYPE COLUMN or RC_AUTO); needs the seismic performance option licence"
        },
        "RC_TYPE": {
          "type": "string",
          "default": "BEAM",
          "description": "Select RC Design: member type the elements are designed as. Ignored when RC_AUTO is true; must be COLUMN when SEISMIC is true",
          "enum": [
            "BEAM",
            "COLUMN",
            "WALL"
          ]
        },
        "RC_AUTO": {
          "type": "boolean",
          "default": false,
          "description": "Auto Design: beam, column and wall together, UMD classifies the members"
        },
        "POS_I": {
          "type": "boolean",
          "default": true,
          "description": "Design Position I"
        },
        "POS_M": {
          "type": "boolean",
          "default": false,
          "description": "Design Position Mid. No effect for a column (RC_TYPE COLUMN without RC_AUTO)"
        },
        "POS_J": {
          "type": "boolean",
          "default": true,
          "description": "Design Position J"
        },
        "UMD_MODE": {
          "type": "string",
          "default": "LIST",
          "description": "UMD Mode: view UMD switches to after the hand-off",
          "enum": [
            "LIST",
            "OPTIMUM",
            "EDIT"
          ]
        }
      }
    }
  }
}
```

### Response HEAD

官方响应示例的顶层 Key。

- `message`

### Request / Response JSON

**请求**

```json
{
  "Argument": {
    "ELEMS": {
      "KEYS": [
        1,
        2,
        3,
        4
      ]
    },
    "SEISMIC": false,
    "RC_TYPE": "BEAM",
    "RC_AUTO": false,
    "POS_I": true,
    "POS_M": true,
    "POS_J": true,
    "UMD_MODE": "LIST"
  }
}
```

**响应**

```json
{
  "message": "success"
}
```

### Python 示例

```python
import json
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/RC/KDS-24-14-21-2021/PERFORM-DESIGN"

payload = json.loads(r'''
{
  "Argument": {
    "ELEMS": {
      "KEYS": [
        1,
        2,
        3,
        4
      ]
    },
    "SEISMIC": false,
    "RC_TYPE": "BEAM",
    "RC_AUTO": false,
    "POS_I": true,
    "POS_M": true,
    "POS_J": true,
    "UMD_MODE": "LIST"
  }
}
''')
response = requests.post(URI, headers=HEADERS, json=payload)
response.raise_for_status()
print(response.json())
```
