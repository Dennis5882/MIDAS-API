# 501. Design Code – STEEL KDS 41 30:2022（钢结构设计）

> **非官方参考译文**，原文为 [501_Design_Steel_KDS41302022.md](../501_Design_Steel_KDS41302022.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

> **适用产品：** MIDAS Gen NX · MIDAS Civil NX **Base URL：**
> ```
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> ```
> **认证请求头：** `MAPI-Key: <발급된 키>` **出处：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

本章涵盖**钢结构（Steel）设计规范 KDS 41 30:2022** 中与设计输入·执行·结果相关的 **28 个端点**（使用通用前缀 `KDS-41-30-2022/<CODE>` 的端点 27 个 + 钢结构设计规范选择端点 `DSTL` 1 个）。除 `DSTL` 外的 27 个端点共用以下通用 URI 前缀。

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/<CODE>
```

其中 `<CODE>` 为各端点代码（`DCO`、`LENG`、`MEMB`、`CODE-ANAL` 等）。

> ⚠️ **2026-09-06 新增反映：** `DESIGN/STEEL/DSTL`（选择当前钢结构设计规范）的原文创建日期为 2026-05-04，早已存在，但在定期检查（2026-09-06）中确认该文章与手册首页一同更新（2026-09-04）时才发现。由于它是不使用 `KDS-41-30-2022` 前缀的独立 URI，因此在不影响编号体系的前提下以 `## 0.` 添加。RC 侧对应端点为 [第 502 章 `DESIGN/RC/DRC`](.././502_Design_RC_KDS41202022.md#design-rc-drc)。

> **通用约定 — 请求包装：**
> - **设置（config）·构件（member）端点**在顶层放置 `"Assign"` 对象，并在其中以目标 ID（单元·构件·材料 ID 等）作为**字符串键**来承载各条记录。GET 响应的顶层键会变为对应端点代码（例：`DCO`、`LENG`），以相同结构返回。
> - **执行/结果（action）端点**是在顶层放置 `"Argument"` 对象而非 `"Assign"` 的仅限 POST 的操作。

> **3 种方法模式：**
> 1. **Config-singleton**（例：`DCO`、`DCTL`、`LLRF`、`SRDF`、`SMODI`、`MEMB`）— 每个模型只有一个全局/集合设置，**没有 POST**。记录在首次查询时隐式创建，或通过 **PUT** 设置/修改。（`LCTB` 是仅支持 `GET`·`DELETE` 的派生信息。）
> 2. **Member-CRUD**（例：`HCBM`、`LENG`、`KFAC`、`LTSR`、`SLRS`、`SERV`、`EQCT`、`ULCT`、`SUEQ`、`CRCM`、`CMFT`、`FMAG`、`CBFT`、`MBTP`、`MLLR`）— 支持基于构件/ID 键的**完整 CRUD**（POST·GET·PUT·DELETE）。
> 3. **POST-action**（`CODE-ANAL`、`CODE-TABLE`、`CODE-REPORT`、`DREULT`、`TABLE`、`OCHECK`）— 作为执行验算·结果表·报告·图像输出等**操作，仅支持 POST**。

> ⚠️ **各端点的 Active Methods 不同。** 请严格遵循下面各节的 **Active Methods**。（例：`DCO`/`DCTL`/`LLRF`/`SMODI`/`MEMB` = GET·PUT·DELETE，`LCTB` = GET·DELETE，`SRDF` = GET·DELETE·PUT，6 个 action 端点 = POST。）

---

## Endpoint 列表<a id="endpoints"></a>

### 第 1 组. 设计规范·常规设置

| No. | Endpoint | 功能 | Active Methods |
|-----|----------|------|----------------|
| 0 | [`DESIGN/STEEL/DSTL`](#design-steel-dstl) | Design Code（钢结构设计规范选择，不使用 `KDS-41-30-2022` 前缀） | GET · PUT · DELETE |
| 1 | [`.../DCO`](#design-steel-kds-41-30-2022-dco) | Design Code Option（设计规范选项） | GET · PUT · DELETE |
| 2 | [`.../DCTL`](#design-steel-kds-41-30-2022-dctl) | Definition of Frame（框架定义） | GET · PUT · DELETE |
| 3 | [`.../LLRF`](#design-steel-kds-41-30-2022-llrf) | Live Load Reduction Factor（活荷载折减系数） | GET · PUT · DELETE |
| 4 | [`.../LCTB`](#design-steel-kds-41-30-2022-lctb) | Load Contribution for Nonlinear Load Case（非线性荷载工况荷载贡献） | GET · DELETE |
| 5 | [`.../SRDF`](#design-steel-kds-41-30-2022-srdf) | Strength Reduction Factors（强度折减系数 φ） | GET · DELETE · PUT |
| 6 | [`.../SERV`](#design-steel-kds-41-30-2022-serv) | Serviceability Parameters（正常使用参数） | POST · GET · PUT · DELETE |
| 7 | [`.../EQCT`](#design-steel-kds-41-30-2022-eqct) | Seismic Load Combination Type（地震荷载组合类型） | POST · GET · PUT · DELETE |
| 8 | [`.../ULCT`](#design-steel-kds-41-30-2022-ulct) | Underground Load Combination Type（地下荷载组合类型） | POST · GET · PUT · DELETE |
| 9 | [`.../SUEQ`](#design-steel-kds-41-30-2022-sueq) | Scale up Factor for Earthquake（地震放大系数） | POST · GET · PUT · DELETE |
| 10 | [`.../CRCM`](#design-steel-kds-41-30-2022-crcm) | Combined Ratio Calculation Method for Circular Section（圆形截面组合比计算方法） | POST · GET · PUT · DELETE |

### 第 2 组. 各构件设计参数

| No. | Endpoint | 功能 | Active Methods |
|-----|----------|------|----------------|
| 11 | [`.../HCBM`](#design-steel-kds-41-30-2022-hcbm) | Haunched Beam Assignment（加腋梁指定） | POST · GET · PUT · DELETE |
| 12 | [`.../LENG`](#design-steel-kds-41-30-2022-leng) | Unbraced Length（无支撑长度 L, Lb） | POST · GET · PUT · DELETE |
| 13 | [`.../KFAC`](#design-steel-kds-41-30-2022-kfac) | Effective Length Factor（计算长度系数 K） | POST · GET · PUT · DELETE |
| 14 | [`.../LTSR`](#design-steel-kds-41-30-2022-ltsr) | Limiting Slenderness Ratio（长细比限值） | POST · GET · PUT · DELETE |
| 15 | [`.../CMFT`](#design-steel-kds-41-30-2022-cmft) | Equivalent Moment Correction Factor（等效弯矩修正系数 Cm） | POST · GET · PUT · DELETE |
| 16 | [`.../FMAG`](#design-steel-kds-41-30-2022-fmag) | Moment Magnifier（弯矩放大系数 B1/Δb, B2/Δs） | POST · GET · PUT · DELETE |
| 17 | [`.../CBFT`](#design-steel-kds-41-30-2022-cbft) | Bending Coefficient（弯曲系数 Cb） | POST · GET · PUT · DELETE |
| 18 | [`.../MBTP`](#design-steel-kds-41-30-2022-mbtp) | Modify Member Type（修改构件类型） | POST · GET · PUT · DELETE |
| 19 | [`.../SLRS`](#design-steel-kds-41-30-2022-slrs) | Seismic Load Resisting System by Member（各构件抗震体系） | POST · GET · PUT · DELETE |
| 20 | [`.../MLLR`](#design-steel-kds-41-30-2022-mllr) | Modify Live Load Reduction Factor（修改活荷载折减系数） | POST · GET · PUT · DELETE |
| 21 | [`.../MEMB`](#design-steel-kds-41-30-2022-memb) | Member Assignment（设计构件指定） | GET · PUT · DELETE |

### 第 3 组. 材料

| No. | Endpoint | 功能 | Active Methods |
|-----|----------|------|----------------|
| 22 | [`.../SMODI`](#design-steel-kds-41-30-2022-smodi) | Modify Steel Material（修改钢材材料） | GET · PUT · DELETE |

### 第 4 组. 设计执行·结果（仅限 POST）

| No. | Endpoint | 功能 | Active Methods |
|-----|----------|------|----------------|
| 23 | [`.../CODE-ANAL`](#design-steel-kds-41-30-2022-code-anal) | Steel Code Check Perform（执行钢结构规范验算） | POST |
| 24 | [`.../CODE-TABLE`](#design-steel-kds-41-30-2022-code-table) | Steel Code Check Table（钢结构规范验算表） | POST |
| 25 | [`.../CODE-REPORT`](#design-steel-kds-41-30-2022-code-report) | Steel Code Check Report（钢结构规范验算报告） | POST |
| 26 | [`.../DREULT`](#design-steel-kds-41-30-2022-dreult) | Steel Design Result（钢结构设计结果图像） | POST |
| 27 | [`.../TABLE`](#design-steel-kds-41-30-2022-table) | Steel Member Design Forces（钢构件设计内力） | POST |
| 28 | [`.../OCHECK`](#design-steel-kds-41-30-2022-ocheck) | Steel Optimal Design（钢结构优化设计） | POST |

---

## 0. `DESIGN/STEEL/DSTL` — Design Code（钢结构设计规范选择）<a id="design-steel-dstl"></a>

> **功能：** 选择当前项目所适用的**钢结构设计规范**。与本章其余 27 个端点（`KDS-41-30-2022/<CODE>`）不同，这是 URI 不使用 `KDS-41-30-2022` 前缀的独立上级选择端点。

### Input URI

```
{base url}/DESIGN/STEEL/DSTL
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
            "DGNCODE"
          ],
          "additionalProperties": false,
          "properties": {
            "DGNCODE": {
              "type": "string",
              "description": "Design Code",
              "enum": [
                "KDS 41 30 : 2022"
              ]
            }
          }
        }
      }
    }
  }
}
```

> ⚠️ **2026-09-28 反映官方修订 — 删除关键字。** 2026-09-06 时原文将 `"maxProperties"` 误写为 `"maxroperties"`，但经 2026-09-28 修订，原文 Schema（英文·韩文均是）中 `maxProperties` 关键字本身已消失。按照官方基准，上面的 Schema 中也删除了该行。但仅凭官方文档无法判断这是有意删除还是漏改。结构相同的第 502 章 `DESIGN/RC/DRC` 仍使用 `"maxProperties"`。

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根对象] 键控对象（字典）。每个属性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 设计规范 · KDS 41 30 : 2022："KDS 41 30 : 2022" | `"DGNCODE"` | String (enum) | — | **Required** |

### Request / Response JSON

**PUT 请求体**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "KDS 41 30 : 2022"
    }
  }
}
```

**GET Response Body**

```json
{
  "DSTL": {
    "1": {
      "DGNCODE": "KDS 41 30 : 2022"
    }
  }
}
```

> **参考：** GET 响应的顶层键与端点名相同，为 `"DSTL"`。作用相同的第 502 章 `DESIGN/RC/DRC` 的响应键为与端点名不同的 `"DCON"`，二者规则不同，请注意。另外，第 115 章 [`/db/DSTL`](.././115_DB_Design.md#db-dstl) 虽然名称相同，但是 URI·Schema 不同的另一个旧命名空间端点。

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/DSTL"

# 강재 설계 코드 선택 (PUT): KDS 41 30:2022
payload = {"Assign": {"1": {"DGNCODE": "KDS 41 30 : 2022"}}}
print("PUT:", requests.put(URI, headers=HEADERS, json=payload).json())
print("GET:", requests.get(URI, headers=HEADERS).json())
```

---

## 1. `DESIGN/STEEL/KDS-41-30-2022/DCO` — Design Code Option（设计规范选项）<a id="design-steel-kds-41-30-2022-dco"></a>

> **功能：** 设置钢结构设计规范（KDS 41 30:2022）以及侧向支撑·挠度验算·抗震特殊规定·圆形截面组合比方法等全局设计选项。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/DCO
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
          "title": "Steel Design Code",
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
                "KDS 41 30 : 2022"
              ]
            },
            "LAT_BRACE": {
              "type": "boolean",
              "description": "All Beams/Girders are Laterally Braced",
              "default": false
            },
            "DEFL_CHK": {
              "type": "boolean",
              "description": "Check Beam/Column Deflection",
              "default": true
            },
            "SEISMIC": {
              "type": "boolean",
              "description": "Apply Special Provisions for Seismic Design",
              "default": false
            },
            "COMB_RATIO": {
              "type": "integer",
              "description": "Combined Ratio Method for Circular Section",
              "default": 0,
              "oneOf": [
                {
                  "title": "SRSS (Square root of sum of square)",
                  "const": 0
                },
                {
                  "title": "Linear Sum",
                  "const": 1
                }
              ]
            },
            "SEIS_SYS": {
              "type": "string",
              "description": "Seismic Load Resisting System",
              "enum": [
                "Special Moment Frames",
                "Intermediate Moment Frames",
                "Ordinary Moment Frames",
                "Special Concentrically Braced Frames",
                "Ordinary Concentrically Braced Frames",
                "Eccentrically Braced Frames",
                "Buckling-Restrained Braced Frames",
                "Special Plate Shear Walls"
              ],
              "default": "Special Moment Frames"
            },
            "COL_WEAK": {
              "type": "boolean",
              "description": "Consider strong column-weak beam on last floor",
              "default": true
            },
            "UNDGR_LD": {
              "type": "boolean",
              "description": "Use Under Ground Load Combination Type for Under Ground Members",
              "default": true
            }
          }
        }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 键控对象（字典）。每个属性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 设计规范 · KDS 41 30 : 2022："KDS 41 30 : 2022" | `"DGNCODE"` | String (enum) | — | **Required** |
| 3 | [General] 所有梁/主梁均有侧向支撑 | `"LAT_BRACE"` | Boolean | `false` | Optional |
| 4 | [General] 验算梁/柱挠度 | `"DEFL_CHK"` | Boolean | `true` | Optional |
| 5 | [General] 应用抗震设计特殊规定 | `"SEISMIC"` | Boolean | `false` | Optional |
| 6 | [General] 圆形截面组合比方法 · SRSS（平方和开平方）："0" · 线性求和："1" | `"COMB_RATIO"` | Integer | `0` | Optional |
| 7 | [当 "SEISMIC" 为 true 时] 体系 · 特殊弯矩框架："Special Moment Frames" · 中等弯矩框架："Intermediate Moment Frames" · 普通弯矩框架："Ordinary Moment Frames" · 特殊中心支撑框架："Special Concentrically Braced Frames" · 普通中心支撑框架："Ordinary Concentrically Braced Frames" · 偏心支撑框架："Eccentrically Braced Frames" · 屈曲约束支撑框架："Buckling-Restrained Braced Frames" · 特殊钢板剪力墙："Special Plate Shear Walls" | `"SEIS_SYS"` | String (enum) | `"Special Moment Frames"` | **Required** |
| 8 | [当 "SEISMIC" 为 true 时] 顶层考虑强柱弱梁 | `"COL_WEAK"` | Boolean | `true` | Optional |
| 9 | [General] 地下构件使用地下荷载组合类型 | `"UNDGR_LD"` | Boolean | `true` | Optional |

### Request / Response JSON

**PUT 请求体**

```json
{
  "Assign": {
    "1": {
      "DGNCODE": "KDS 41 30 : 2022",
      "LAT_BRACE": false,
      "DEFL_CHK": true,
      "SEISMIC": true,
      "COMB_RATIO": 1,
      "SEIS_SYS": "Special Moment Frames",
      "COL_WEAK": true,
      "UNDGR_LD": true
    }
  }
}
```

**GET Response Body**

```json
{
  "DCO": {
    "1": {
      "DGNCODE": "KDS 41 30 : 2022",
      "LAT_BRACE": false,
      "DEFL_CHK": true,
      "SEISMIC": true,
      "COMB_RATIO": 1,
      "UNDGR_LD": true,
      "SEIS_SYS": "Special Moment Frames",
      "COL_WEAK": true
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/DCO"

# 1) 설정 (PUT)
payload = {
  "Assign": {
    "1": {
      "DGNCODE": "KDS 41 30 : 2022",
      "LAT_BRACE": false,
      "DEFL_CHK": true,
      "SEISMIC": true,
      "COMB_RATIO": 1,
      "SEIS_SYS": "Special Moment Frames",
      "COL_WEAK": true,
      "UNDGR_LD": true
    }
  }
}
res = requests.put(URI, headers=HEADERS, json=payload)
print("PUT:", res.status_code, res.json())

# 2) 조회 (GET)
print("GET:", requests.get(URI, headers=HEADERS).json())

# 3) 삭제 (DELETE) — 필요 시
# requests.delete(URI, headers=HEADERS)
```

---

## 2. `DESIGN/STEEL/KDS-41-30-2022/DCTL` — Definition of Frame（框架定义）<a id="design-steel-kds-41-30-2022-dctl"></a>

> **功能：** 定义设计框架在 X/Y 方向是否有侧向支撑（Sway/Non-sway）、计算长度系数自动计算、设计类型（3D/平面）。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/DCTL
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 键控对象（字典）。每个属性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 框架 X 方向 · Unbraced \| Sway："Unbraced Sway" · Braced \| Non-sway："Braced Non-sway" | `"FRAMEX"` | String (oneOf) | `"Braced Non-sway"` | Optional |
| 3 | [General] 框架 Y 方向 · Unbraced \| Sway："Unbraced Sway" · Braced \| Non-sway："Braced Non-sway" | `"FRAMEY"` | String (oneOf) | `"Braced Non-sway"` | Optional |
| 4 | [General] 自动计算计算长度系数 | `"bAUTOKF"` | Boolean | `false` | Optional |
| 5 | [General] 设计类型 · 3-D："3D" · X-Z 平面："XZ" · Y-Z 平面："YZ" · X-Y 平面："XY" | `"DT"` | String (oneOf) | `"3D"` | Optional |

### Request / Response JSON

**PUT 请求体**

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

**GET Response Body**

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

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/DCTL"

# 1) 설정 (PUT)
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
res = requests.put(URI, headers=HEADERS, json=payload)
print("PUT:", res.status_code, res.json())

# 2) 조회 (GET)
print("GET:", requests.get(URI, headers=HEADERS).json())

# 3) 삭제 (DELETE) — 필요 시
# requests.delete(URI, headers=HEADERS)
```

---

## 3. `DESIGN/STEEL/KDS-41-30-2022/LLRF` — Live Load Reduction Factor（活荷载折减系数）<a id="design-steel-kds-41-30-2022-llrf"></a>

> **功能：** 设置按楼层·平面范围的活荷载折减系数表及适用分量（轴力/弯矩/剪力）。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/LLRF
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
                      0.75,
                      0.7,
                      0.65,
                      0.6,
                      0.55,
                      0.5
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
                      0.75,
                      0.7,
                      0.65,
                      0.6,
                      0.55,
                      0.5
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 键控对象（字典）。每个属性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | 计算规则 · 按一般设计规范："0" · 按中国标准："1" | `"CALC_RULE"` | Integer | `0` | Optional |
| 3 | [General] 适用分量 · 全部内力："ALL" · 轴力："AXIAL" · 弯矩："MOMENTS" · 剪力："SHEAR" | `"APPLIED_COMP"` | Array[String] | `["AXIAL"]` | Optional |
| 4 | [General] 活荷载工况名称 | `"LIVE_LOAD_CASES"` | Array[String] | — | Optional |
| 5 | [General] 折减数据表 | `"REDUCTION_DATA"` | Array[Object] | — | **Required** |
| 5.1 | [General] 楼层 | `"STORY"` | String | — | **Required** |
| 5.2 | [General] X Min | `"XMIN"` | Number | `0` | Optional |
| 5.3 | [General] X Max | `"XMAX"` | Number | `0` | Optional |
| 5.4 | [General] Y Min | `"YMIN"` | Number | `0` | Optional |
| 5.5 | [General] Y Max | `"YMAX"` | Number | `0` | Optional |
| 5.6 | [当 "CALC_RULE" 为 0 时] 最大值(Rmax) · 1："1" · 0.95："0.95" · 0.9："0.9" · 0.85："0.85" · 0.8："0.8" · 0.75："0.75" · 0.7："0.7" · 0.65："0.65" · 0.6："0.6" · 0.55："0.55" · 0.5："0.5" | `"RANGE_MAX"` | Number | `1` | Optional |
| 5.7 | [当 "CALC_RULE" 为 0 时] 最小值(Rmin) · 1："1" · 0.95："0.95" · 0.9："0.9" · 0.85："0.85" · 0.8："0.8" · 0.75："0.75" · 0.7："0.7" · 0.65："0.65" · 0.6："0.6" · 0.55："0.55" · 0.5："0.5" | `"RANGE_MIN"` | Number | `0.5` | Optional |

### Request / Response JSON

**PUT 请求体**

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

**GET Response Body**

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

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/LLRF"

# 1) 설정 (PUT)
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
res = requests.put(URI, headers=HEADERS, json=payload)
print("PUT:", res.status_code, res.json())

# 2) 조회 (GET)
print("GET:", requests.get(URI, headers=HEADERS).json())

# 3) 삭제 (DELETE) — 필요 시
# requests.delete(URI, headers=HEADERS)
```

---

## 4. `DESIGN/STEEL/KDS-41-30-2022/LCTB` — Load Contribution for Nonlinear Load Case（非线性荷载工况荷载贡献）<a id="design-steel-kds-41-30-2022-lctb"></a>

> **功能：** 查询/删除针对非线性分析荷载工况的荷载贡献（Load Contribution）定义。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/LCTB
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 键控对象（字典）。每个属性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 荷载贡献名称 | `"NAME"` | String | — | **Required** |
| 3 | [General] 说明 | `"DESC"` | String | `""` | Optional |
| 4 | [General] 荷载贡献项 | `"BASE_ITEM"` | Array[Object] | — | **Required** |
| 4.1 | [General] 系数 | `"FACTOR"` | Number | — | **Required** |
| 4.2 | [General] 荷载工况名称 | `"LOAD_CASE_NAME"` | String | — | **Required** |

### Request / Response JSON

**GET Response Body**（LCTB 仅限查询·删除）

```json
{
  "LCTB": {
    "2": {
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
    "3": {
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
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/LCTB"

# LCTB는 GET / DELETE만 지원 (조회 및 삭제)
res = requests.get(URI, headers=HEADERS)
print("GET:", res.status_code, res.json())

# 전체 삭제
# requests.delete(URI, headers=HEADERS)
```

---

## 5. `DESIGN/STEEL/KDS-41-30-2022/SRDF` — Strength Reduction Factors（强度折减系数 φ）<a id="design-steel-kds-41-30-2022-srdf"></a>

> **功能：** 设置受拉/受压/受弯/受剪的强度折减系数（φ）值。φ_t2（净截面断裂）固定为 0.75（read-only）。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/SRDF
```

### Active Methods

`GET` · `DELETE` · `PUT`

### JSON Schema

```json
{
  "type": "object",
  "required": [
    "Assign"
  ],
  "additionalProperties": false,
  "description": "Strength Reduction Factors settings (shared structure: T_DSTL_D). Supported methods: GET, PUT. Checklist Text (view-only).",
  "properties": {
    "Assign": {
      "type": "object",
      "description": "Object keyed by ID strings (e.g., \"1\"), where each entry represents an element.",
      "additionalProperties": false,
      "minProperties": 1,
      "maxProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "PHI_T1": {
              "type": "number",
              "description": "For Yielding in Gross Section (phi_t1)",
              "default": 0.9
            },
            "PHI_T2": {
              "type": "number",
              "description": "For Fracture in Net Section (phi_t2) - read-only fixed value",
              "const": 0.75,
              "default": 0.75,
              "readOnly": true
            },
            "PHI_C": {
              "type": "number",
              "description": "For Compression Members (phi_c)",
              "default": 0.9
            },
            "PHI_B": {
              "type": "number",
              "description": "For Flexural Members (phi_b)",
              "default": 0.9
            },
            "PHI_V": {
              "type": "number",
              "description": "For Shear (phi_v)",
              "default": 0.9
            }
          }
        }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 毛截面屈服 (phi_t1) | `"PHI_T1"` | Number | `0.9` | Optional |
| 3 | [General] 净截面断裂 (phi_t2) - 只读固定值 | `"PHI_T2"` | Number (const 0.75) | `0.75` | Optional |
| 4 | [General] 受压构件 (phi_c) | `"PHI_C"` | Number | `0.9` | Optional |
| 5 | [General] 受弯构件 (phi_b) | `"PHI_B"` | Number | `0.9` | Optional |
| 6 | [General] 受剪 (phi_v) | `"PHI_V"` | Number | `0.9` | Optional |

### Request / Response JSON

**PUT 请求体**

```json
{
  "Assign": {
    "1": {
      "PHI_T1": 0.75,
      "PHI_T2": 0.75,
      "PHI_C": 0.25,
      "PHI_B": 0.45,
      "PHI_V": 0.85
    }
  }
}
```

**GET Response Body**

```json
{
  "SRDF": {
    "1": {
      "PHI_T1": 0.75,
      "PHI_T2": 0.75,
      "PHI_C": 0.25,
      "PHI_B": 0.45,
      "PHI_V": 0.85
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/SRDF"

# 1) 설정 (PUT)
payload = {
  "Assign": {
    "1": {
      "PHI_T1": 0.75,
      "PHI_T2": 0.75,
      "PHI_C": 0.25,
      "PHI_B": 0.45,
      "PHI_V": 0.85
    }
  }
}
res = requests.put(URI, headers=HEADERS, json=payload)
print("PUT:", res.status_code, res.json())

# 2) 조회 (GET)
print("GET:", requests.get(URI, headers=HEADERS).json())

# 3) 삭제 (DELETE) — 필요 시
# requests.delete(URI, headers=HEADERS)
```

---

## 6. `DESIGN/STEEL/KDS-41-30-2022/SERV` — Serviceability Parameters（正常使用参数）<a id="design-steel-kds-41-30-2022-serv"></a>

> **功能：** 设置各构件的挠度控制值（Deflection Control）和挠度放大系数（DAF）。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/SERV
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
            "DEFLECT_CONTROL": {
              "type": "number",
              "description": "Deflection Control",
              "default": 300
            },
            "DAF": {
              "type": "number",
              "description": "Deflection Amplification Factor",
              "default": 1
            }
          }
        }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 挠度控制 | `"DEFLECT_CONTROL"` | Number | `300` | Optional |
| 3 | [General] 挠度放大系数 | `"DAF"` | Number | `1` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "915": {
      "DEFLECT_CONTROL": 400,
      "DAF": 2
    },
    "934": {
      "DAF": 2
    },
    "1057": {
      "DEFLECT_CONTROL": 500
    }
  }
}
```

**GET Response Body**

```json
{
  "SERV": {
    "915": {
      "DEFLECT_CONTROL": 400,
      "DAF": 2
    },
    "934": {
      "DAF": 2
    },
    "1057": {
      "DEFLECT_CONTROL": 500
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/SERV"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "915": {
      "DEFLECT_CONTROL": 400,
      "DAF": 2
    },
    "934": {
      "DAF": 2
    },
    "1057": {
      "DEFLECT_CONTROL": 500
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 7. `DESIGN/STEEL/KDS-41-30-2022/EQCT` — Seismic Load Combination Type（地震荷载组合类型）<a id="design-steel-kds-41-30-2022-eqct"></a>

> **功能：** 按构件指定特殊地震荷载（Special Seismic Loads）或竖向地震作用（Vertical Seismic Forces）适用类型。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/EQCT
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 指定构件类型 · 特殊地震荷载："Special Seismic Loads" · 竖向地震作用："Vertical Seismic Forces" | `"TYPE"` | String (oneOf) | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1066": {
      "TYPE": "Special Seismic Loads"
    },
    "1068": {
      "TYPE": "Vertical Seismic Forces"
    }
  }
}
```

**GET Response Body**

```json
{
  "EQCT": {
    "1066": {
      "TYPE": "Special Seismic Loads"
    },
    "1068": {
      "TYPE": "Vertical Seismic Forces"
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/EQCT"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "1066": {
      "TYPE": "Special Seismic Loads"
    },
    "1068": {
      "TYPE": "Vertical Seismic Forces"
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 8. `DESIGN/STEEL/KDS-41-30-2022/ULCT` — Underground Load Combination Type（地下荷载组合类型）<a id="design-steel-kds-41-30-2022-ulct"></a>

> **功能：** 按构件指定是否适用地下荷载组合（Underground Loads）。
>
> **ULCT 在官方文档中出现两种地址**（2026-12-07 更新。此前为三种，`/db/ULCT` 文章正文的 Input URI `db/LTSR` 已于 2026-12-07 更正为 `db/ULCT`）。
>
> | 位置 | 记载的地址 |
> | --- | --- |
> | 官方目录 Design 第 8 行链接的 [文章 `49513792356505` ↗](https://support.midasuser.com/hc/en-us/articles/49513792356505) | `/db/ULCT` |
> | 本节原文文章 `57424449702681` | `DESIGN/STEEL/KDS-41-30-2022/ULCT` |
>
> 本节直接使用其原文文章明确记载的 `DESIGN/STEEL/KDS-41-30-2022/ULCT`。上一行针对的是另一篇 `/db/` 文章，详见 [第 115 章第 14 节 `/db/ULCT`](.././115_DB_Design.md#db-ulct)。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/ULCT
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
  "description": "Underground Load Combination settings. Checklist Text (view-only).",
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
            "bUNDERLOADTYPE": {
              "type": "boolean",
              "description": "Assign Member: true for Underground Loads, false for None-underground Loads",
              "oneOf": [
                {
                  "title": "For Underground Loads",
                  "const": true
                },
                {
                  "title": "For None-underground Loads",
                  "const": false
                }
              ],
              "default": false
            }
          }
        }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元。 | `"Assign"` | Object | — | **Required** |
| 2 | 分配构件 · 地下荷载用 : true · 非地下荷载用 : false | `"bUNDERLOADTYPE"` | Boolean (oneOf) | `false` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "885": {
      "bUNDERLOADTYPE": true
    },
    "888": {
      "bUNDERLOADTYPE": false
    }
  }
}
```

**GET Response Body**

```json
{
  "ULCT": {
    "885": {
      "bUNDERLOADTYPE": true
    },
    "888": {
      "bUNDERLOADTYPE": false
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/ULCT"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "885": {
      "bUNDERLOADTYPE": true
    },
    "888": {
      "bUNDERLOADTYPE": false
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 9. `DESIGN/STEEL/KDS-41-30-2022/SUEQ` — Scale up Factor for Earthquake（地震放大系数）<a id="design-steel-kds-41-30-2022-sueq"></a>

> **功能：** 按构件设置荷载工况/荷载组合的轴力·弯矩·剪力地震放大系数。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/SUEQ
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 荷载工况 - 轴力放大系数 | `"LC_AXIAL"` | Number | `1` | Optional |
| 3 | [General] 荷载工况 - 弯矩放大系数 | `"LC_MOMENT"` | Number | `1` | Optional |
| 4 | [General] 荷载工况 - 剪力放大系数 | `"LC_SHEAR"` | Number | `1` | Optional |
| 5 | [General] 荷载组合 - 轴力放大系数 | `"LCOM_AXIAL"` | Number | `1` | Optional |
| 6 | [General] 荷载组合 - 弯矩放大系数 | `"LCOM_MOMENT"` | Number | `1` | Optional |
| 7 | [General] 荷载组合 - 剪力放大系数 | `"LCOM_SHEAR"` | Number | `1` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "915": {
      "LC_AXIAL": 1.2,
      "LC_MOMENT": 1.2,
      "LC_SHEAR": 1.2,
      "LCOM_AXIAL": 1.2,
      "LCOM_MOMENT": 1.2,
      "LCOM_SHEAR": 1.2
    },
    "934": {
      "LC_SHEAR": 1.2,
      "LCOM_AXIAL": 1.2,
      "LCOM_MOMENT": 1.2,
      "LCOM_SHEAR": 1.2
    }
  }
}
```

**GET Response Body**

```json
{
  "SUEQ": {
    "915": {
      "LC_AXIAL": 1.2,
      "LC_MOMENT": 1.2,
      "LC_SHEAR": 1.2,
      "LCOM_AXIAL": 1.2,
      "LCOM_MOMENT": 1.2,
      "LCOM_SHEAR": 1.2
    },
    "934": {
      "LC_SHEAR": 1.2,
      "LCOM_AXIAL": 1.2,
      "LCOM_MOMENT": 1.2,
      "LCOM_SHEAR": 1.2
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/SUEQ"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "915": {
      "LC_AXIAL": 1.2,
      "LC_MOMENT": 1.2,
      "LC_SHEAR": 1.2,
      "LCOM_AXIAL": 1.2,
      "LCOM_MOMENT": 1.2,
      "LCOM_SHEAR": 1.2
    },
    "934": {
      "LC_SHEAR": 1.2,
      "LCOM_AXIAL": 1.2,
      "LCOM_MOMENT": 1.2,
      "LCOM_SHEAR": 1.2
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 10. `DESIGN/STEEL/KDS-41-30-2022/CRCM` — Combined Ratio Calculation Method for Circular Section（圆形截面组合比计算方法）<a id="design-steel-kds-41-30-2022-crcm"></a>

> **功能：** 按构件设置圆形（管形）截面的组合强度计算方法（SRSS / Linear Sum）。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/CRCM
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
          "title": "Combined Strength Method",
          "type": "object",
          "required": [
            "METHOD"
          ],
          "additionalProperties": false,
          "properties": {
            "METHOD": {
              "type": "string",
              "description": "Combined Strength Method",
              "oneOf": [
                {
                  "title": "SRSS",
                  "const": "SRSS"
                },
                {
                  "title": "Linear Sum",
                  "const": "Linear Sum"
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 组合强度方法 · SRSS："SRSS" · 线性求和："Linear Sum" | `"METHOD"` | String (oneOf) | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1058": {
      "METHOD": "Linear Sum"
    },
    "1059": {
      "METHOD": "SRSS"
    }
  }
}
```

**GET Response Body**

```json
{
  "CRCM": {
    "1058": {
      "METHOD": "Linear Sum"
    },
    "1059": {
      "METHOD": "SRSS"
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/CRCM"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "1058": {
      "METHOD": "Linear Sum"
    },
    "1059": {
      "METHOD": "SRSS"
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 11. `DESIGN/STEEL/KDS-41-30-2022/HCBM` — Haunched Beam Assignment（加腋梁指定）<a id="design-steel-kds-41-30-2022-hcbm"></a>

> **功能：** 将单元分组为 Part A/B/C，定义加腋梁（Haunched Beam）设计构件。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/HCBM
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
          "required": [
            "NAME",
            "PART_A",
            "PART_B",
            "PART_C",
            "POS_TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "NAME": {
              "type": "string",
              "description": "Haunch Name"
            },
            "PART_A": {
              "type": "object",
              "description": "Element No. Input for Part A (Use only one method)",
              "additionalProperties": false,
              "required": [
                "INPUT_METHOD"
              ],
              "properties": {
                "INPUT_METHOD": {
                  "type": "string",
                  "description": "Select input method for Part A",
                  "oneOf": [
                    {
                      "title": "Specify each Element ID",
                      "const": "KEYS"
                    },
                    {
                      "title": "Specify ID range",
                      "const": "TO"
                    }
                  ]
                },
                "KEYS": {
                  "type": "array",
                  "items": {
                    "type": "integer"
                  },
                  "minItems": 1,
                  "description": "Specify each Element ID"
                },
                "TO": {
                  "type": "string",
                  "description": "Specify ID range (e.g. \"101 to 105\")"
                }
              }
            },
            "PART_B": {
              "type": "object",
              "description": "Element No. Input for Part B (Use only one method)",
              "additionalProperties": false,
              "required": [
                "INPUT_METHOD"
              ],
              "properties": {
                "INPUT_METHOD": {
                  "type": "string",
                  "description": "Select input method for Part B",
                  "oneOf": [
                    {
                      "title": "Specify each Element ID",
                      "const": "KEYS"
                    },
                    {
                      "title": "Specify ID range",
                      "const": "TO"
                    }
                  ]
                },
                "KEYS": {
                  "type": "array",
                  "items": {
                    "type": "integer"
                  },
                  "minItems": 1,
                  "description": "Specify each Element ID"
                },
                "TO": {
                  "type": "string",
                  "description": "Specify ID range (e.g. \"101 to 105\")"
                }
              }
            },
            "PART_C": {
              "type": "object",
              "description": "Element No. Input for Part C (Use only one method)",
              "additionalProperties": false,
              "required": [
                "INPUT_METHOD"
              ],
              "properties": {
                "INPUT_METHOD": {
                  "type": "string",
                  "description": "Select input method for Part C",
                  "oneOf": [
                    {
                      "title": "Specify each Element ID",
                      "const": "KEYS"
                    },
                    {
                      "title": "Specify ID range",
                      "const": "TO"
                    }
                  ]
                },
                "KEYS": {
                  "type": "array",
                  "items": {
                    "type": "integer"
                  },
                  "minItems": 1,
                  "description": "Specify each Element ID"
                },
                "TO": {
                  "type": "string",
                  "description": "Specify ID range (e.g. \"101 to 105\")"
                }
              }
            },
            "POS_TYPE": {
              "type": "integer",
              "description": "Design Position Type",
              "oneOf": [
                {
                  "title": "Part 1/2",
                  "const": 0
                },
                {
                  "title": "User",
                  "const": 1
                }
              ]
            },
            "L1": {
              "type": "number",
              "description": "User defined L1 distance",
              "default": 1
            },
            "L2": {
              "type": "number",
              "description": "User defined L2 distance",
              "default": 1
            }
          }
        }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 键控对象（字典）。每个属性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 加腋名称 | `"NAME"` | String | — | **Required** |
| 3 | [General] Part A 单元号输入（只使用一种方法） | `"PART_A"` | Object | — | **Required** |
| 3.1 | [General] 选择 Part B 的输入方法 · 逐个指定单元 ID："KEYS" · 指定 ID 范围："TO" | `"INPUT_METHOD"` | String (oneOf) | — | **Required** |
| 3.2 | [当 "INPUT_METHOD" 为 KEYS 时] 逐个指定单元 ID 约束: · 项数: 最小 1 | `"KEYS"` | Array[Integer] | — | Optional |
| 3.3 | [当 "INPUT_METHOD" 为 TO 时] 指定 ID 范围（例："101 to 105"） | `"TO"` | String | — | Optional |
| 4 | [General] Part B 单元号输入（只使用一种方法） | `"PART_B"` | Object | — | **Required** |
| 5 | [General] Part C 单元号输入（只使用一种方法） | `"PART_C"` | Object | — | **Required** |
| 6 | [General] 设计位置类型 · Part 1/2："0" · 用户："1" | `"POS_TYPE"` | Integer (oneOf) | — | **Required** |
| 7 | [当 "POS_TYPE" 为 1 时] 用户定义 L1 距离 | `"L1"` | Number | `1` | Optional |
| 8 | [当 "POS_TYPE" 为 1 时] 用户定义 L2 距离 | `"L2"` | Number | `1` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1": {
      "NAME": "h1",
      "POS_TYPE": 0,
      "L1": 0.5,
      "L2": 0.5,
      "PART_A": {
        "INPUT_METHOD": "KEYS",
        "KEYS": [
          1065
        ]
      },
      "PART_B": {
        "INPUT_METHOD": "TO",
        "TO": "1066to1071"
      },
      "PART_C": {
        "INPUT_METHOD": "KEYS",
        "KEYS": [
          1072
        ]
      }
    }
  }
}
```

**GET Response Body**

```json
{
  "HCBM": {
    "1": {
      "NAME": "h1",
      "PART_A": {
        "INPUT_METHOD": "KEYS",
        "KEYS": [
          1065
        ]
      },
      "PART_B": {
        "INPUT_METHOD": "TO",
        "TO": "1066to1071"
      },
      "PART_C": {
        "INPUT_METHOD": "KEYS",
        "KEYS": [
          1072
        ]
      },
      "POS_TYPE": 0,
      "L1": 0.5,
      "L2": 0.5
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/HCBM"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "1": {
      "NAME": "h1",
      "POS_TYPE": 0,
      "L1": 0.5,
      "L2": 0.5,
      "PART_A": {
        "INPUT_METHOD": "KEYS",
        "KEYS": [
          1065
        ]
      },
      "PART_B": {
        "INPUT_METHOD": "TO",
        "TO": "1066to1071"
      },
      "PART_C": {
        "INPUT_METHOD": "KEYS",
        "KEYS": [
          1072
        ]
      }
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 12. `DESIGN/STEEL/KDS-41-30-2022/LENG` — Unbraced Length（无支撑长度 L, Lb）<a id="design-steel-kds-41-30-2022-leng"></a>

> **功能：** 设置各构件的无支撑长度（Ly, Lz）、侧向无支撑长度（Lb）、扭转无支撑长度（Lt）。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/LENG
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 键控对象（字典）。每个属性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 无支撑长度 Ly | `"LY"` | Number | `0` | Optional |
| 3 | [General] 无支撑长度 Lz | `"LZ"` | Number | `0` | Optional |
| 4 | [General] 侧向无支撑长度 | `"LB"` | Number | `0` | Optional |
| 5 | [General] 不考虑侧向无支撑长度 | `"bNOTUSE"` | Boolean | `false` | Optional |
| 6 | [General] 扭转无支撑长度 | `"LT"` | Number | `0` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "888": {
      "LY": 1,
      "LZ": 1,
      "LB": 1,
      "bNOTUSE": true,
      "LT": 1
    },
    "891": {
      "LY": 1,
      "LZ": 1,
      "LB": 2
    }
  }
}
```

**GET Response Body**

```json
{
  "LENG": {
    "888": {
      "LY": 1,
      "LZ": 1,
      "LB": 1,
      "bNOTUSE": true,
      "LT": 1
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
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/LENG"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "888": {
      "LY": 1,
      "LZ": 1,
      "LB": 1,
      "bNOTUSE": true,
      "LT": 1
    },
    "891": {
      "LY": 1,
      "LZ": 1,
      "LB": 2
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 13. `DESIGN/STEEL/KDS-41-30-2022/KFAC` — Effective Length Factor（计算长度系数 K）<a id="design-steel-kds-41-30-2022-kfac"></a>

> **功能：** 设置各构件的计算长度系数 Ky、Kz、Kt。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/KFAC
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元 | `"Assign"` | Object | — | **Required** |
| 2 | [General] Ky | `"Ky"` | Number | `1` | Optional |
| 3 | [General] Kz | `"Kz"` | Number | `1` | Optional |
| 4 | [General] Kt | `"Kt"` | Number | `1` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "859": {
      "Ky": 1
    },
    "860": {
      "Ky": 2,
      "Kz": 2
    },
    "902": {
      "Kz": 3,
      "Kt": 3
    }
  }
}
```

**GET Response Body**

```json
{
  "KFAC": {
    "859": {
      "Ky": 1
    },
    "860": {
      "Ky": 2,
      "Kz": 2
    },
    "902": {
      "Kz": 3,
      "Kt": 3
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/KFAC"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "859": {
      "Ky": 1
    },
    "860": {
      "Ky": 2,
      "Kz": 2
    },
    "902": {
      "Kz": 3,
      "Kt": 3
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 14. `DESIGN/STEEL/KDS-41-30-2022/LTSR` — Limiting Slenderness Ratio（长细比限值）<a id="design-steel-kds-41-30-2022-ltsr"></a>

> **功能：** 设置各构件的受压/受拉长细比限值。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/LTSR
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 不验算长细比 | `"bNOTCHECK"` | Boolean | `false` | Optional |
| 3 | [General] 受压长细比限值 | `"COMP"` | Number | — | **Required** |
| 4 | [General] 受拉长细比限值 | `"TENS"` | Number | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1067": {
      "COMP": 300,
      "TENS": 200
    },
    "1068": {
      "COMP": 300,
      "TENS": 200
    }
  }
}
```

**GET Response Body**

```json
{
  "LTSR": {
    "1067": {
      "COMP": 300,
      "TENS": 200
    },
    "1068": {
      "COMP": 300,
      "TENS": 200
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/LTSR"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "1067": {
      "COMP": 300,
      "TENS": 200
    },
    "1068": {
      "COMP": 300,
      "TENS": 200
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 15. `DESIGN/STEEL/KDS-41-30-2022/CMFT` — Equivalent Moment Correction Factor（等效弯矩修正系数 Cm）<a id="design-steel-kds-41-30-2022-cmft"></a>

> **功能：** 将各构件的等效弯矩修正系数 CMy、CMz 设置为自动计算或用户值。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/CMFT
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 自动计算 | `"OPT_AUTO"` | Boolean | `false` | Optional |
| 3 | [General] CMy | `"CMY"` | Number | `0` | Optional |
| 4 | [General] CMz | `"CMZ"` | Number | `0` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "1067": {
      "OPT_AUTO": true
    },
    "1069": {
      "CMY": 0.7,
      "CMZ": 0.6
    },
    "1070": {
      "CMY": 0.72,
      "CMZ": 0.85
    }
  }
}
```

**GET Response Body**

```json
{
  "CMFT": {
    "1067": {
      "OPT_AUTO": true
    },
    "1069": {
      "CMY": 0.7,
      "CMZ": 0.6
    },
    "1070": {
      "CMY": 0.72,
      "CMZ": 0.85
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/CMFT"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "1067": {
      "OPT_AUTO": true
    },
    "1069": {
      "CMY": 0.7,
      "CMZ": 0.6
    },
    "1070": {
      "CMY": 0.72,
      "CMZ": 0.85
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 16. `DESIGN/STEEL/KDS-41-30-2022/FMAG` — Moment Magnifier（弯矩放大系数 B1/Δb, B2/Δs）<a id="design-steel-kds-41-30-2022-fmag"></a>

> **功能：** 设置各构件的 1 阶/2 阶弯矩放大系数（B1y·B1z、B2y·B2z）。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/FMAG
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] B1y - Delta by（一阶弯矩 Y） | `"B1Y_DELTA_BY"` | Number | `1` | Optional |
| 3 | [General] B1z - Delta bz（一阶弯矩 Z） | `"B1Z_DELTA_BZ"` | Number | `1` | Optional |
| 4 | [General] B2y - Delta sy（二阶弯矩 Y） | `"B2Y_DELTA_SY"` | Number | `1` | Optional |
| 5 | [General] B2z - Delta sz（二阶弯矩 Z） | `"B2Z_DELTA_SZ"` | Number | `1` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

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
    }
  }
}
```

**GET Response Body**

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
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/FMAG"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "915": {
      "B1Y_DELTA_BY": 1.1,
      "B1Z_DELTA_BZ": 1.2
    },
    "1058": {
      "B2Y_DELTA_SY": 1.3,
      "B2Z_DELTA_SZ": 1.4
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 17. `DESIGN/STEEL/KDS-41-30-2022/CBFT` — Bending Coefficient（弯曲系数 Cb）<a id="design-steel-kds-41-30-2022-cbft"></a>

> **功能：** 将各构件的侧向屈曲弯曲系数 Cb 设置为自动计算或用户值。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/CBFT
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
            "AUTO_CAL": {
              "type": "boolean",
              "description": "Auto Calculate by Program",
              "default": false
            },
            "VALUE": {
              "type": "number",
              "description": "Bending Coefficient (Cb) Value",
              "default": 1
            }
          }
        }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 由程序自动计算 | `"AUTO_CAL"` | Boolean | `false` | Optional |
| 3 | [当 "AUTO_CAL" 为 false 时] 弯曲系数 (Cb) 值 | `"VALUE"` | Number | `1` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "915": {
      "AUTO_CAL": true
    },
    "1058": {
      "AUTO_CAL": false,
      "VALUE": 1.2
    },
    "1059": {
      "AUTO_CAL": false,
      "VALUE": 1.25
    }
  }
}
```

**GET Response Body**

```json
{
  "CBFT": {
    "915": {
      "AUTO_CAL": true
    },
    "1058": {
      "AUTO_CAL": false,
      "VALUE": 1.2
    },
    "1059": {
      "AUTO_CAL": false,
      "VALUE": 1.25
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/CBFT"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "915": {
      "AUTO_CAL": true
    },
    "1058": {
      "AUTO_CAL": false,
      "VALUE": 1.2
    },
    "1059": {
      "AUTO_CAL": false,
      "VALUE": 1.25
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 18. `DESIGN/STEEL/KDS-41-30-2022/MBTP` — Modify Member Type（修改构件类型）<a id="design-steel-kds-41-30-2022-mbtp"></a>

> **功能：** 更改单元的设计构件类型（Column/Beam/Brace）。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/MBTP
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 构件类型 · 柱："COLUMN" · 梁："BEAM" · 支撑："BRACE" | `"TYPE"` | String (oneOf) | — | **Required** |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "934": {
      "TYPE": "BRACE"
    },
    "1058": {
      "TYPE": "COLUMN"
    },
    "1066": {
      "TYPE": "BEAM"
    }
  }
}
```

**GET Response Body**

```json
{
  "MBTP": {
    "934": {
      "TYPE": "BRACE"
    },
    "1058": {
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
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/MBTP"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "934": {
      "TYPE": "BRACE"
    },
    "1058": {
      "TYPE": "COLUMN"
    },
    "1066": {
      "TYPE": "BEAM"
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 19. `DESIGN/STEEL/KDS-41-30-2022/SLRS` — Seismic Load Resisting System by Member（各构件抗震体系）<a id="design-steel-kds-41-30-2022-slrs"></a>

> **功能：** 设置各构件的抗震框架类型（支撑框架/偏心支撑/屈曲约束支撑/特殊剪力墙）及验算选项。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/SLRS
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
            "FRAME_TYPE"
          ],
          "additionalProperties": false,
          "properties": {
            "FRAME_TYPE": {
              "type": "string",
              "description": "Seismic Load Resisting System Frame Type",
              "oneOf": [
                {
                  "title": "Special Concentrically Braced Frames",
                  "const": "Special Concentrically Braced Frames"
                },
                {
                  "title": "Ordinary Concentrically Braced Frames",
                  "const": "Ordinary Concentrically Braced Frames"
                },
                {
                  "title": "Eccentrically Braced Frames",
                  "const": "Eccentrically Braced Frames"
                },
                {
                  "title": "Buckling Restrained Braced Frames",
                  "const": "Buckling Restrained Braced Frames"
                },
                {
                  "title": "Special Plate Shear Walls",
                  "const": "Special Plate Shear Walls"
                }
              ]
            },
            "CHECK_OPTION": {
              "type": "boolean",
              "description": "Check for Brace Slenderness Ratio / Check for Links (not supported for Buckling-Restrained Braced Frames and Special Plate Shear Walls)",
              "default": true
            }
          },
          "allOf": [
            {
              "if": {
                "properties": {
                  "FRAME_TYPE": {
                    "enum": [
                      "Buckling Restrained Braced Frames",
                      "Special Plate Shear Walls"
                    ]
                  }
                },
                "required": [
                  "FRAME_TYPE"
                ]
              },
              "then": {
                "properties": {
                  "CHECK_OPTION": {
                    "const": false
                  }
                }
              }
            }
          ]
        }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 抗震体系框架类型 · 特殊中心支撑框架："Special Concentrically Braced Frames" · 普通中心支撑框架："Ordinary Concentrically Braced Frames" · 偏心支撑框架："Eccentrically Braced Frames" · 屈曲约束支撑框架："Buckling Restrained Braced Frames" · 特殊钢板剪力墙："Special Plate Shear Walls" | `"FRAME_TYPE"` | String (oneOf) | — | **Required** |
| 3 | [General] 验算支撑长细比 / 验算耗能梁段（不支持屈曲约束支撑框架和特殊钢板剪力墙） | `"CHECK_OPTION"` | Boolean | `true` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "915": {
      "FRAME_TYPE": "Special Concentrically Braced Frames",
      "CHECK_OPTION": true
    },
    "934": {
      "FRAME_TYPE": "Ordinary Concentrically Braced Frames",
      "CHECK_OPTION": false
    },
    "1058": {
      "FRAME_TYPE": "Buckling Restrained Braced Frames"
    }
  }
}
```

**GET Response Body**

```json
{
  "SLRS": {
    "915": {
      "FRAME_TYPE": "Special Concentrically Braced Frames",
      "CHECK_OPTION": true
    },
    "934": {
      "FRAME_TYPE": "Ordinary Concentrically Braced Frames",
      "CHECK_OPTION": false
    },
    "1058": {
      "FRAME_TYPE": "Buckling Restrained Braced Frames"
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/SLRS"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "915": {
      "FRAME_TYPE": "Special Concentrically Braced Frames",
      "CHECK_OPTION": true
    },
    "934": {
      "FRAME_TYPE": "Ordinary Concentrically Braced Frames",
      "CHECK_OPTION": false
    },
    "1058": {
      "FRAME_TYPE": "Buckling Restrained Braced Frames"
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 20. `DESIGN/STEEL/KDS-41-30-2022/MLLR` — Modify Live Load Reduction Factor（修改活荷载折减系数）<a id="design-steel-kds-41-30-2022-mllr"></a>

> **功能：** 逐个修改各构件的活荷载折减系数（0.3~1.0）及适用分量（轴力/弯矩/剪力）。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/MLLR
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 以 ID 字符串（例："1"）为键的对象，每个条目表示一个单元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 折减系数 约束: · 取值范围: >= 0.3, <= 1 | `"FACTOR"` | Number | `1` | Optional |
| 3 | [General] 适用分量 | `"COMPONENTS"` | Object | — | Optional |
| 3.1 | [General] 轴力 | `"AXIAL"` | Boolean | `false` | Optional |
| 3.2 | [General] 弯矩 | `"MOMENT"` | Boolean | `false` | Optional |
| 3.3 | [General] 剪力 | `"SHEAR"` | Boolean | `false` | Optional |

### Request / Response JSON

**POST / PUT Request Body**

```json
{
  "Assign": {
    "922": {
      "COMPONENTS": {
        "AXIAL": false,
        "MOMENT": true,
        "SHEAR": false
      }
    },
    "934": {
      "FACTOR": 0.9,
      "COMPONENTS": {
        "AXIAL": true,
        "SHEAR": false
      }
    }
  }
}
```

**GET Response Body**

```json
{
  "MLLR": {
    "922": {
      "COMPONENTS": {
        "AXIAL": false,
        "MOMENT": true,
        "SHEAR": false
      }
    },
    "934": {
      "FACTOR": 0.9,
      "COMPONENTS": {
        "AXIAL": true,
        "SHEAR": false
      }
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/MLLR"

# 1) 생성/설정 (POST)
payload = {
  "Assign": {
    "922": {
      "COMPONENTS": {
        "AXIAL": false,
        "MOMENT": true,
        "SHEAR": false
      }
    },
    "934": {
      "FACTOR": 0.9,
      "COMPONENTS": {
        "AXIAL": true,
        "SHEAR": false
      }
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code, res.json())

# 2) 조회 (GET) / 수정 (PUT) / 삭제 (DELETE)
print("GET:", requests.get(URI, headers=HEADERS).json())
# requests.put(URI, headers=HEADERS, json=payload)
# requests.delete(URI, headers=HEADERS)
```

---

## 21. `DESIGN/STEEL/KDS-41-30-2022/MEMB` — Member Assignment（设计构件指定）<a id="design-steel-kds-41-30-2022-memb"></a>

> **功能：** 将单元列表指定给设计构件 ID，并指定是否反转局部方向。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/MEMB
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 键控对象（字典）。每个属性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 单元列表 | `"AELEM"` | Array[Integer] | — | **Required** |
| 3 | [General] 反转局部方向 | `"bREVERSE"` | Boolean | `false` | Optional |

### Request / Response JSON

**PUT 请求体**

```json
{
  "Assign": {
    "1": {
      "AELEM": [
        933,
        934
      ],
      "bREVERSE": false
    },
    "2": {
      "AELEM": [
        906,
        891
      ],
      "bREVERSE": true
    }
  }
}
```

**GET Response Body**

```json
{
  "MEMB": {
    "1": {
      "AELEM": [
        933,
        934
      ],
      "bREVERSE": false
    },
    "2": {
      "AELEM": [
        906,
        891
      ],
      "bREVERSE": true
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/MEMB"

# 1) 설정 (PUT)
payload = {
  "Assign": {
    "1": {
      "AELEM": [
        933,
        934
      ],
      "bREVERSE": false
    },
    "2": {
      "AELEM": [
        906,
        891
      ],
      "bREVERSE": true
    }
  }
}
res = requests.put(URI, headers=HEADERS, json=payload)
print("PUT:", res.status_code, res.json())

# 2) 조회 (GET)
print("GET:", requests.get(URI, headers=HEADERS).json())

# 3) 삭제 (DELETE) — 필요 시
# requests.delete(URI, headers=HEADERS)
```

---

## 22. `DESIGN/STEEL/KDS-41-30-2022/SMODI` — Modify Steel Material（修改钢材材料）<a id="design-steel-kds-41-30-2022-smodi"></a>

> **功能：** 按材料 ID 将钢材材料修改为基于标准规范（KS22(S)）或用户定义（None）。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/SMODI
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
      "additionalProperties": false,
      "minProperties": 1,
      "patternProperties": {
        "^[0-9]+$": {
          "type": "object",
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
                {
                  "const": "SS550",
                  "title": "SS550"
                },
                {
                  "const": "SM275",
                  "title": "SM275"
                },
                {
                  "const": "SM355",
                  "title": "SM355"
                },
                {
                  "const": "SM420",
                  "title": "SM420"
                },
                {
                  "const": "SM460",
                  "title": "SM460"
                },
                {
                  "const": "SM275TMC",
                  "title": "SM275TMC"
                },
                {
                  "const": "SM355TMC",
                  "title": "SM355TMC"
                },
                {
                  "const": "SM420TMC",
                  "title": "SM420TMC"
                },
                {
                  "const": "SM460TMC",
                  "title": "SM460TMC"
                },
                {
                  "const": "SMA275A",
                  "title": "SMA275A"
                },
                {
                  "const": "SMA275B",
                  "title": "SMA275B"
                },
                {
                  "const": "SMA275C",
                  "title": "SMA275C"
                },
                {
                  "const": "SMA355A",
                  "title": "SMA355A"
                },
                {
                  "const": "SMA355B",
                  "title": "SMA355B"
                },
                {
                  "const": "SMA355C",
                  "title": "SMA355C"
                },
                {
                  "const": "SMA460",
                  "title": "SMA460"
                },
                {
                  "const": "HSM500",
                  "title": "HSM500"
                },
                {
                  "const": "SN275A",
                  "title": "SN275A"
                },
                {
                  "const": "SN275B",
                  "title": "SN275B"
                },
                {
                  "const": "SN275C",
                  "title": "SN275C"
                },
                {
                  "const": "SN355",
                  "title": "SN355"
                },
                {
                  "const": "SN460",
                  "title": "SN460"
                },
                {
                  "const": "SHN275",
                  "title": "SHN275"
                },
                {
                  "const": "SHN355",
                  "title": "SHN355"
                },
                {
                  "const": "SHN420",
                  "title": "SHN420"
                },
                {
                  "const": "SHN460",
                  "title": "SHN460"
                },
                {
                  "const": "HSB380",
                  "title": "HSB380"
                },
                {
                  "const": "HSB460",
                  "title": "HSB460"
                },
                {
                  "const": "HSB690",
                  "title": "HSB690"
                },
                {
                  "const": "HSA650",
                  "title": "HSA650"
                },
                {
                  "const": "SGT275",
                  "title": "SGT275"
                },
                {
                  "const": "SGT355",
                  "title": "SGT355"
                },
                {
                  "const": "SGT410",
                  "title": "SGT410"
                },
                {
                  "const": "SGT450",
                  "title": "SGT450"
                },
                {
                  "const": "SGT550",
                  "title": "SGT550"
                },
                {
                  "const": "SRT275",
                  "title": "SRT275"
                },
                {
                  "const": "SRT355",
                  "title": "SRT355"
                },
                {
                  "const": "SRT410",
                  "title": "SRT410"
                },
                {
                  "const": "SRT450",
                  "title": "SRT450"
                },
                {
                  "const": "SRT550",
                  "title": "SRT550"
                },
                {
                  "const": "SNT275",
                  "title": "SNT275"
                },
                {
                  "const": "SNT355",
                  "title": "SNT355"
                },
                {
                  "const": "SNT460",
                  "title": "SNT460"
                },
                {
                  "const": "SHT410",
                  "title": "SHT410"
                },
                {
                  "const": "SHT460",
                  "title": "SHT460"
                },
                {
                  "const": "SNRT295E",
                  "title": "SNRT295E"
                },
                {
                  "const": "SNRT390E",
                  "title": "SNRT390E"
                },
                {
                  "const": "SNRT275A",
                  "title": "SNRT275A"
                },
                {
                  "const": "SNRT355A",
                  "title": "SNRT355A"
                },
                {
                  "const": "SSC275",
                  "title": "SSC275"
                },
                {
                  "const": "SWH275",
                  "title": "SWH275"
                },
                {
                  "const": "SWH355",
                  "title": "SWH355"
                },
                {
                  "const": "SWH420",
                  "title": "SWH420"
                },
                {
                  "const": "SWH460",
                  "title": "SWH460"
                },
                {
                  "const": "SF490",
                  "title": "SF490"
                },
                {
                  "const": "SF540",
                  "title": "SF540"
                },
                {
                  "const": "SDP1",
                  "title": "SDP1"
                },
                {
                  "const": "SDP2",
                  "title": "SDP2"
                },
                {
                  "const": "SDP3",
                  "title": "SDP3"
                },
                {
                  "const": "SWPC1",
                  "title": "SWPC1"
                },
                {
                  "const": "SWPD1",
                  "title": "SWPD1"
                },
                {
                  "const": "SWPC",
                  "title": "SWPC"
                },
                {
                  "const": "SWPD",
                  "title": "SWPD"
                }
              ]
            },
            "NAME": {
              "type": "string",
              "description": "User-defined steel material name when CODE is None."
            },
            "ES": {
              "type": "number",
              "description": "Modulus of Elasticity (Es). When CODE is None, user input is required. When CODE is Standard, this value is auto-filled from the selected standard code and grade and should be treated as read-only in UI."
            },
            "PS": {
              "type": "number",
              "description": "Poisson's Ratio (Ps). When CODE is None, user input is required. When CODE is Standard, this value is auto-filled from the selected standard code and grade and should be treated as read-only in UI."
            },
            "FU": {
              "type": "number",
              "description": "Tensile Strength (Fu). When CODE is None, user input is required. When CODE is Standard, this value is auto-filled from the selected standard code and grade and should be treated as read-only in UI."
            },
            "FY": {
              "type": "number",
              "description": "Yield Strength (Fy) for CODE=None. Required when CODE is None."
            },
            "FY1": {
              "type": "number",
              "description": "Yield Strength (Fy1). Auto-filled from the selected standard code and grade when CODE is Standard."
            },
            "FY2": {
              "type": "number",
              "description": "Yield Strength (Fy2). Auto-filled from the selected standard code and grade when CODE is Standard."
            },
            "FY3": {
              "type": "number",
              "description": "Yield Strength (Fy3). Auto-filled from the selected standard code and grade when CODE is Standard."
            },
            "FY4": {
              "type": "number",
              "description": "Yield Strength (Fy4). Auto-filled from the selected standard code and grade when CODE is Standard."
            },
            "FY5": {
              "type": "number",
              "description": "Yield Strength (Fy5). Auto-filled from the selected standard code and grade when CODE is Standard."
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
                  "PS",
                  "FU"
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
        }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 键控对象（字典）。每个属性名是材料 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 规范 · None："None" · Standard："Standard" | `"CODE"` | String (oneOf) | — | **Required** |
| 3 | [当 "CODE" 为 Standard 时] 标准规范 · KS22(S)："KS22(S)" | `"STANDARD_CODE"` | String (oneOf) | — | **Required** |
| 4 | [当 "CODE" 为 Standard 时] 等级 · SS235: "SS235" · SS275: "SS275" · SS315: "SS315" · SS410: "SS410" · SS450: "SS450" · SS550: "SS550" · SM275: "SM275" · SM355: "SM355" · SM420: "SM420" · SM460: "SM460" · SM275TMC: "SM275TMC" · SM355TMC: "SM355TMC" · SM420TMC: "SM420TMC" · SM460TMC: "SM460TMC" · SMA275A: "SMA275A" · SMA275B: "SMA275B" · SMA275C: "SMA275C" · SMA355A: "SMA355A" · SMA355B: "SMA355B" · SMA355C: "SMA355C" · SMA460: "SMA460" · HSM500: "HSM500" · SN275A: "SN275A" · SN275B: "SN275B" · SN275C: "SN275C" · SN355: "SN355" · SN460: "SN460" · SHN275: "SHN275" · SHN355: "SHN355" · SHN420: "SHN420" · SHN460: "SHN460" · HSB380: "HSB380" · HSB460: "HSB460" · HSB690: "HSB690" · HSA650: "HSA650" · SGT275: "SGT275" · SGT355: "SGT355" · SGT410: "SGT410" · SGT450: "SGT450" · SGT550: "SGT550" · SRT275: "SRT275" · SRT355: "SRT355" · SRT410: "SRT410" · SRT450: "SRT450" · SRT550: "SRT550" · SNT275: "SNT275" · SNT355: "SNT355" · SNT460: "SNT460" · SHT410: "SHT410" · SHT460: "SHT460" · SNRT295E: "SNRT295E" · SNRT390E: "SNRT390E" · SNRT275A: "SNRT275A" · SNRT355A: "SNRT355A" · SSC275: "SSC275" · SWH275: "SWH275" · SWH355: "SWH355" · SWH420: "SWH420" · SWH460: "SWH460" · SF490: "SF490" · SF540: "SF540" · SDP1: "SDP1" · SDP2: "SDP2" · SDP3: "SDP3" · SWPC1: "SWPC1" · SWPD1: "SWPD1" · SWPC: "SWPC" · SWPD: "SWPD" | `"GRADE"` | String (oneOf) | — | **Required** |
| 5 | [当 "CODE" 为 None 时] 名称 | `"NAME"` | String | — | **Required** |
| 6 | [当 "CODE" 为 None 时] 屈服强度 (Fy) | `"FY"` | Number | — | **Required** |
| 7 | [当 "CODE" 为 None 时] 弹性模量 (Es) [Code=None 时由用户输入 / Code=Standard 时自动填入] | `"ES"` | Number | — | **Required** |
| 8 | [当 "CODE" 为 None 时] 泊松比 (Ps) [Code=None 时由用户输入 / Code=Standard 时自动填入] | `"PS"` | Number | — | **Required** |
| 9 | [当 "CODE" 为 None 时] 抗拉强度 (Fu) [Code=None 时由用户输入 / Code=Standard 时自动填入] | `"FU"` | Number | — | **Required** |
| 10 | [当 "CODE" 为 Standard 时] 屈服强度 (Fy1) [Code=Standard 时自动填入] | `"FY1"` | Number | — | Optional |
| 11 | [当 "CODE" 为 Standard 时] 屈服强度 (Fy2) [Code=Standard 时自动填入] | `"FY2"` | Number | — | Optional |
| 12 | [当 "CODE" 为 Standard 时] 屈服强度 (Fy3) [Code=Standard 时自动填入] | `"FY3"` | Number | — | Optional |
| 13 | [当 "CODE" 为 Standard 时] 屈服强度 (Fy4) [Code=Standard 时自动填入] | `"FY4"` | Number | — | Optional |
| 14 | [当 "CODE" 为 Standard 时] 屈服强度 (Fy5) [Code=Standard 时自动填入] | `"FY5"` | Number | — | Optional |

### Request / Response JSON

**PUT 请求体**

```json
{
  "Assign": {
    "100": {
      "CODE": "Standard",
      "STANDARD_CODE": "KS22(S)",
      "GRADE": "SM355"
    },
    "101": {
      "CODE": "None",
      "ES": 40000000,
      "PS": 0,
      "FU": 0,
      "NAME": "test",
      "FY": 0
    }
  }
}
```

**GET Response Body**

```json
{
  "SMODI": {
    "100": {
      "CODE": "Standard",
      "STANDARD_CODE": "KS22(S)",
      "GRADE": "SM355"
    },
    "101": {
      "CODE": "None",
      "ES": 40000000,
      "PS": 0,
      "FU": 0,
      "NAME": "test",
      "FY": 0
    }
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/SMODI"

# 1) 설정 (PUT)
payload = {
  "Assign": {
    "100": {
      "CODE": "Standard",
      "STANDARD_CODE": "KS22(S)",
      "GRADE": "SM355"
    },
    "101": {
      "CODE": "None",
      "ES": 40000000,
      "PS": 0,
      "FU": 0,
      "NAME": "test",
      "FY": 0
    }
  }
}
res = requests.put(URI, headers=HEADERS, json=payload)
print("PUT:", res.status_code, res.json())

# 2) 조회 (GET)
print("GET:", requests.get(URI, headers=HEADERS).json())

# 3) 삭제 (DELETE) — 필요 시
# requests.delete(URI, headers=HEADERS)
```

---

## 23. `DESIGN/STEEL/KDS-41-30-2022/CODE-ANAL` — Steel Code Check Perform（执行钢结构规范验算）<a id="design-steel-kds-41-30-2022-code-anal"></a>

> **功能：** 对全部/按单元/按截面的对象执行钢结构规范验算（设计计算）。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/CODE-ANAL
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
          "description": "Select target type for design calculation.",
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 执行设计计算 | `"Argument"` | Object | — | **Required** |
| 2 | [General] 执行对象 · 全部单元："ALL" · 按单元号："ELEMS" · 按截面号："SECTIONS" | `"PERFORM_TYPE"` | String (oneOf) | `"ALL"` | Optional |
| 3 | 单元号 只能使用 ELEMS 或 SECTIONS 之一，不能同时使用。 | `"ELEMS"` | Object | — | Optional |
| 3.1 | 逐个指定 ID | `"KEYS"` | Array[Integer] | — | Optional |
| 3.2 | 指定 ID 范围 | `"TO"` | String | — | Optional |
| 3.3 | 结构组名称 | `"STRUCTURE_GROUP_NAME"` | String | — | Optional |
| 4 | 截面号 只能使用 ELEMS 或 SECTIONS 之一，不能同时使用。 | `"SECTIONS"` | Array[Integer] | — | Optional |

> `Argument` 必须**恰好只包含** `"ELEMS"` 或 `"SECTIONS"` 中的一个（oneOf），`ELEMS` 内部只使用 `KEYS`/`TO`/`STRUCTURE_GROUP_NAME` 中的一个。`PERFORM_TYPE="ALL"` 时无需指定对象，对全部执行。
>
> ⚠️ 2026-08-26 确认（article id `57389469766681`）：官方 JSON Schema 明确规定顶层 `Argument` 中必须始终有 `"ELEMS"` 或 `"SECTIONS"` 之一（`oneOf`），但官方 Request 示例为 `{"Argument": {"PERFORM_TYPE": "ALL"}}` 这样二者都省略的形式（原文自身 Schema 与示例不一致）。考虑到示例反映实际行为，保留 `PERFORM_TYPE="ALL"` 时二者均可省略的描述。

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "PERFORM_TYPE": "ALL"
  }
}
```

**Response Body**

```json
{
  "message": "success"
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/CODE-ANAL"

# 강재 코드 검토(설계 계산) 실행
payload = {
  "Argument": {
    "PERFORM_TYPE": "ALL"
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(res.json())
```

---

## 24. `DESIGN/STEEL/KDS-41-30-2022/CODE-TABLE` — Steel Code Check Table（钢结构规范验算表）<a id="design-steel-kds-41-30-2022-code-table"></a>

> **功能：** 以表格（按构件 MEMB / 按截面 PROP）形式返回钢结构规范验算结果。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/CODE-TABLE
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
          "description": "Filter results by check status",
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
        "VIEW_RATPC": {
          "type": "boolean",
          "description": "Filter to show only members with RatPc greater than 0.4",
          "default": false
        },
        "TABLE_NAME": {
          "type": "string",
          "description": "Response Table Title",
          "default": ""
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
          }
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
          }
        },
        "COMPONENTS": {
          "type": "array",
          "description": "Components of Result Table",
          "items": {
            "type": "string",
            "enum": [
              "CHK",
              "MEMB",
              "COM",
              "SECT",
              "SHR",
              "Section",
              "Material",
              "Fy",
              "LCB",
              "Len",
              "Lb",
              "Ly",
              "Lz",
              "Cb",
              "Ky",
              "Kz",
              "B1y",
              "B1z",
              "B2y",
              "B2z",
              "RatPc",
              "Pu",
              "pPn",
              "Muy",
              "pMny",
              "Muz",
              "pMnz",
              "Vuy",
              "pVny",
              "Vuz",
              "pVnz",
              "Tu",
              "pTn",
              "Def",
              "Defa"
            ]
          }
        }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 键控对象映射，每个键是字符串标识符。 | `"Argument"` | Object | — | **Required** |
| 2 | [General] 表格类型 · MEMB："MEMB" · PROP："PROP" | `"TABLE_TYPE"` | String (enum) | — | **Required** |
| 3 | [oneOf 从以下键中恰好选择一个："ELEMS" 或 "SECTIONS"。] 单元号 只能使用 ELEMS 或 SECTIONS 之一，不能同时使用。 | `"ELEMS"` | Object | — | Optional |
| 4 | [oneOf 从以下键中恰好选择一个："ELEMS" 或 "SECTIONS"。] 截面号 只能使用 ELEMS 或 SECTIONS 之一，不能同时使用。 | `"SECTIONS"` | Array[Integer] | — | Optional |
| 5 | 主排序选项 · SECT："0" · MEMB："1" | `"PRI_SORT"` | Integer (oneOf) | `1` | Optional |
| 6 | 结果查看选项 · 全部："0" · OK："1" · NG："2" | `"RESULT"` | Integer (oneOf) | `0` | Optional |
| 7 | 查看 RatPc > 0.4 | `"VIEW_RATPC"` | Boolean | `false` | Optional |
| 8 | 表格名称 响应中输出的表格标题 | `"TABLE_NAME"` | String | `""` | Optional |
| 9 | 导出路径 可选：将结果保存到文件路径 | `"EXPORT_PATH"` | String | — | Optional |
| 10 | 单位设置 | `"UNIT"` | Object | System | Optional |
| 10.1 | 力单位 | `"FORCE"` | String | — | Optional |
| 10.2 | 长度/距离单位 | `"DIST"` | String | — | Optional |
| 10.3 | 热量单位 | `"HEAT"` | String | — | Optional |
| 10.4 | 温度单位 | `"TEMP"` | String | — | Optional |
| 11 | 数字格式 | `"STYLES"` | Object | System | Optional |
| 11.1 | 数字格式 · Default："Default" · Fixed："Fixed" · Scientific："Scientific" · General："General" | `"FORMAT"` | String (enum) | — | Optional |
| 11.2 | 小数位数 约束: · 取值范围: >= 0, <= 15 | `"PLACE"` | Integer | — | Optional |
| 12 | 分量 · 强度验算结果："CHK" · 构件号："MEMB" · 最大组合相互作用比："COM" · 截面号："SECT" · 剪应力比："SHR" · 截面名称："Section" · 材料名称："Material" · 屈服强度："Fy" · 控制荷载组合号："LCB" · 构件长度："Len" · 侧向支撑长度："Lb" · 无支撑长度："Ly" · 无支撑长度："Lz" · 弯曲系数："Cb" · 计算长度系数："Ky" · 计算长度系数："Kz" · 弯矩放大系数 B1："B1y" · 弯矩放大系数 B1："B1z" · 弯矩放大系数 B2："B2y" · 弯矩放大系数 B2："B2z" · 轴向强度比："RatPc" · 所需轴向强度："Pu" · 设计轴向强度："pPn" · 所需受弯强度："Muy" · 设计受弯强度 φMny："pMny" · 所需受弯强度："Muz" · 设计受弯强度 φMnz："pMnz" · 所需受剪强度："Vuy" · 设计受剪强度 φVny："pVny" · 所需受剪强度："Vuz" · 设计受剪强度 φVnz："pVnz" · 所需受扭强度："Tu" · 设计受扭强度："pTn" · 正常使用挠度："Def" · 允许挠度："Defa" | `"COMPONENTS"` | Array[String] | — | Optional |

> **`COMPONENTS` 主要分量：** `CHK`（验算结果）、`MEMB`（构件号）、`COM`（最大组合相互作用比）、`SECT`（截面号）、`SHR`（剪应力比）、`Section`（截面名称）、`Material`（材料名称）、`Fy`（屈服强度）、`LCB`（控制荷载组合）、`Len`（构件长度）、`Lb`（侧向支撑长度）、`Ly`/`Lz`（无支撑长度）、`Cb`（弯曲系数）、`Ky`/`Kz`（计算长度系数）、`B1y`/`B1z`/`B2y`/`B2z`（弯矩放大系数）、`RatPc`（轴向强度比）、`Pu`/`pPn`（所需/设计轴向强度）、`Muy`/`pMny`·`Muz`/`pMnz`（所需/设计受弯强度）、`Vuy`/`pVny`·`Vuz`/`pVnz`（所需/设计受剪强度）、`Tu`/`pTn`（所需/设计受扭强度）、`Def`/`Defa`（挠度/允许挠度）。

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "PROP",
    "PRI_SORT": 1,
    "RESULT": 0,
    "COMPONENTS": [
      "CHK",
      "MEMB",
      "COM",
      "SECT",
      "SHR",
      "Section",
      "Material",
      "Fy",
      "LCB",
      "Len",
      "Lb",
      "Ly",
      "Lz",
      "Cb",
      "Ky",
      "Kz",
      "B1y",
      "B1z",
      "B2y",
      "B2z",
      "RatPc",
      "Pu",
      "pPn",
      "Muy",
      "pMny",
      "Muz",
      "pMnz",
      "Vuy",
      "pVny",
      "Vuz",
      "pVnz",
      "Tu",
      "pTn",
      "Def",
      "Defa"
    ],
    "ELEMS": {
      "KEYS": [
        888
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
    "DIST": "M",
    "HEAD": [
      "CHK",
      "MEMB",
      "COM",
      "SECT",
      "SHR",
      "Section",
      "Material",
      "Fy",
      "LCB",
      "Len",
      "Lb",
      "Ly",
      "Lz",
      "Cb",
      "Ky",
      "Kz",
      "B1y",
      "B1z",
      "B2y",
      "B2z",
      "RatPc",
      "Pu",
      "pPn",
      "Muy",
      "pMny",
      "Muz",
      "pMnz",
      "Vuy",
      "pVny",
      "Vuz",
      "pVnz",
      "Tu",
      "pTn",
      "Def",
      "Defa"
    ],
    "DATA": [
      [
        "OK",
        "888",
        "0.000",
        "1",
        "0.000",
        "400x600, BT 600x400x6/6",
        "SM355",
        "355000",
        "10",
        "3.25000",
        "3.25000",
        "3.25000",
        "3.25000",
        "1.000",
        "1.000",
        "1.000",
        "1.000",
        "1.000",
        "1.000",
        "1.000",
        "0.000",
        "0.00000",
        "1905.50",
        "0.00000",
        "150.596",
        "0.00000",
        "51.1371",
        "0.00000",
        "460.080",
        "0.00000",
        "73.9731",
        "-",
        "-",
        "-",
        "-"
      ]
    ]
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/CODE-TABLE"

# 강재 코드 검토 결과 표 조회
payload = {
  "Argument": {
    "TABLE_TYPE": "PROP",
    "PRI_SORT": 1,
    "RESULT": 0,
    "COMPONENTS": [
      "CHK",
      "MEMB",
      "COM",
      "SECT",
      "SHR",
      "Section",
      "Material",
      "Fy",
      "LCB",
      "Len",
      "Lb",
      "Ly",
      "Lz",
      "Cb",
      "Ky",
      "Kz",
      "B1y",
      "B1z",
      "B2y",
      "B2z",
      "RatPc",
      "Pu",
      "pPn",
      "Muy",
      "pMny",
      "Muz",
      "pMnz",
      "Vuy",
      "pVny",
      "Vuz",
      "pVnz",
      "Tu",
      "pTn",
      "Def",
      "Defa"
    ],
    "ELEMS": {
      "KEYS": [
        888
      ]
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(res.json())
```

---

## 25. `DESIGN/STEEL/KDS-41-30-2022/CODE-REPORT` — Steel Code Check Report（钢结构规范验算报告）<a id="design-steel-kds-41-30-2022-code-report"></a>

> **功能：** 将钢结构规范验算报告以 Graphic(JPG)/Detail(DOC)/Summary(TXT) 格式输出到文件。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/CODE-REPORT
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
        "CURRENT_MODE",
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
        "CURRENT_MODE": {
          "type": "string",
          "description": "Report output mode",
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
          "description": "List of section numbers to include in the report",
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
          "description": "Output file base name. For multiple elements, files are prefixed with index and element number (e.g. 001_E859_filename.jpg, 002_E1_filename.jpg)"
        }
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 键控对象映射，每个键是字符串标识符。 | `"Argument"` | Object | — | **Required** |
| 2 | [General] 表格类型 · MEMB："MEMB" · PROP："PROP" | `"REPORT_TYPE"` | String (enum) | — | **Required** |
| 3 | [General] 报告模式 · Graphic（JPG 图像）："Graphic" · Detail（DOC 文档）："Detail" · Summary（TXT 文本）："Summary" | `"CURRENT_MODE"` | String (oneOf) | — | **Required** |
| 4 | [oneOf 从以下键中恰好选择一个："ELEMS" 或 "SECTIONS"。] 单元号 只能使用 ELEMS 或 SECTIONS 之一，不能同时使用。 | `"ELEMS"` | Object | — | Optional |
| 5 | [oneOf 从以下键中恰好选择一个："ELEMS" 或 "SECTIONS"。] 截面号 只能使用 ELEMS 或 SECTIONS 之一，不能同时使用。 | `"SECTIONS"` | Array[Integer] | — | Optional |
| 6 | 导出路径 例：C:\MIDAS\Report\ | `"EXPORT_PATH"` | String | — | **Required** |
| 7 | 输出文件名 | `"OUTPUT_NAME"` | String | — | **Required** |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\",
    "OUTPUT_NAME": "out.jpg",
    "ELEMS": {
      "KEYS": [
        888,
        1058
      ]
    }
  }
}
```

**Response Body**

```json
{
  "SUCCESS": true,
  "FILE_PATH": "C:\\MIDAS\\Result\\out.jpg",
  "MESSAGE": ""
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/CODE-REPORT"

# 강재 코드 검토 보고서 파일 출력
payload = {
  "Argument": {
    "REPORT_TYPE": "MEMB",
    "CURRENT_MODE": "Graphic",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\",
    "OUTPUT_NAME": "out.jpg",
    "ELEMS": {
      "KEYS": [
        888,
        1058
      ]
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(res.json())
```

---

## 26. `DESIGN/STEEL/KDS-41-30-2022/DREULT` — Steel Design Result（钢结构设计结果图像）<a id="design-steel-kds-41-30-2022-dreult"></a>

> **功能：** 在画面上显示钢结构设计结果，并截取·保存为图像（JPG）。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/DREULT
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
        "EXPORT_PATH",
        "RESULT_GRAPHIC"
      ],
      "additionalProperties": false,
      "properties": {
        "EXPORT_PATH": {
          "type": "string",
          "description": "Image file save path and file name."
        },
        "FIGURE_NAME": {
          "type": "string",
          "description": "Smart report image name."
        },
        "SET_HIDDEN": {
          "type": "boolean",
          "description": "Hidden option.",
          "default": false
        },
        "ACTIVE": {
          "type": "object",
          "description": "View/Active settings. For detailed field specifications, refer to the Active documentation."
        },
        "WIDTH": {
          "type": "integer",
          "description": "Image width in pixels.",
          "default": 1000,
          "minimum": 100,
          "maximum": 10000
        },
        "HEIGHT": {
          "type": "integer",
          "description": "Image height in pixels.",
          "default": 1000,
          "minimum": 100,
          "maximum": 10000
        },
        "STAGE_NAME": {
          "type": "string",
          "description": "Construction stage name."
        },
        "ANGLE": {
          "type": "object",
          "description": "View angle settings.",
          "required": [],
          "additionalProperties": false,
          "properties": {
            "HORIZONTAL": {
              "type": "number",
              "description": "Horizontal rotation angle.",
              "default": 0
            },
            "VERTICAL": {
              "type": "number",
              "description": "Vertical rotation angle.",
              "default": 0
            }
          }
        },
        "DISPLAY": {
          "type": "object",
          "description": "View/Display settings. For detailed field specifications, refer to the Display documentation."
        },
        "PERSPECTIVE": {
          "type": "boolean",
          "description": "Enable perspective view.",
          "default": false
        },
        "ZOOM_LEVEL": {
          "type": "number",
          "description": "Zoom level.",
          "default": 100,
          "minimum": 25,
          "maximum": 200
        },
        "BGCOLOR_TOP": {
          "type": "object",
          "description": "Top background color.",
          "additionalProperties": false,
          "properties": {
            "R": {
              "type": "integer",
              "description": "Red component.",
              "minimum": 0,
              "maximum": 255
            },
            "G": {
              "type": "integer",
              "description": "Green component.",
              "minimum": 0,
              "maximum": 255
            },
            "B": {
              "type": "integer",
              "description": "Blue component.",
              "minimum": 0,
              "maximum": 255
            }
          }
        },
        "RESULT_GRAPHIC": {
          "type": "object",
          "description": "Result graphic display settings.",
          "required": [
            "CURRENT_MODE",
            "LOAD_CASE_COMB"
          ],
          "additionalProperties": false,
          "properties": {
            "CURRENT_MODE": {
              "type": "string",
              "description": "Current mode.",
              "oneOf": [
                {
                  "title": "Steel Design",
                  "const": "INFLL_DESIGN_STEEL"
                }
              ]
            },
            "LOAD_CASE_COMB": {
              "type": "object",
              "description": "Load cases and combinations.",
              "required": [
                "TYPE",
                "NAME"
              ],
              "additionalProperties": false,
              "properties": {
                "TYPE": {
                  "type": "string",
                  "description": "Load case type.",
                  "oneOf": [
                    {
                      "title": "Steel Design Load Combination",
                      "const": "CBS"
                    }
                  ]
                },
                "NAME": {
                  "type": "string",
                  "description": "Load case or combination name."
                }
              }
            },
            "COMPONENTS": {
              "type": "object",
              "description": "Component selection for design result display.",
              "required": [],
              "additionalProperties": false,
              "properties": {
                "COMP": {
                  "type": "string",
                  "description": "Design component to display.",
                  "default": "Combined",
                  "oneOf": [
                    {
                      "title": "Axial",
                      "const": "Axial"
                    },
                    {
                      "title": "Shear-y",
                      "const": "Shear-y"
                    },
                    {
                      "title": "Shear-z",
                      "const": "Shear-z"
                    },
                    {
                      "title": "Bend-y",
                      "const": "Bend-y"
                    },
                    {
                      "title": "Bend-z",
                      "const": "Bend-z"
                    },
                    {
                      "title": "Combined",
                      "const": "Combined"
                    }
                  ]
                }
              }
            },
            "TYPE_OF_DISPLAY": {
              "type": "object",
              "description": "Display options for design result visualization.",
              "required": [],
              "additionalProperties": false,
              "properties": {
                "CONTOUR": {
                  "type": "object",
                  "description": "Contour display settings.",
                  "required": [],
                  "additionalProperties": false,
                  "properties": {
                    "OPT_CHECK": {
                      "type": "boolean",
                      "description": "Enable contour display.",
                      "default": false
                    },
                    "NUM_OF_COLOR": {
                      "type": "integer",
                      "description": "Number of contour colors.",
                      "default": 12,
                      "minimum": 2,
                      "maximum": 20
                    },
                    "COLOR_TYPE": {
                      "type": "string",
                      "description": "Contour color type.",
                      "default": "vrgb",
                      "oneOf": [
                        {
                          "title": "V->R->G->B",
                          "const": "vrgb"
                        },
                        {
                          "title": ">R->G->B",
                          "const": "rgb"
                        },
                        {
                          "title": "R->B->G",
                          "const": "rbg"
                        },
                        {
                          "title": "Gray Scaled",
                          "const": "gray scaled"
                        }
                      ]
                    },
                    "OPTIONS": {
                      "type": "object",
                      "description": "Contour options.",
                      "required": [],
                      "additionalProperties": false,
                      "properties": {
                        "GRADIENT_FILL": {
                          "type": "boolean",
                          "description": "Use gradient fill.",
                          "default": false
                        },
                        "CONTOUR_FILL": {
                          "type": "boolean",
                          "description": "Use contour fill.",
                          "default": true
                        }
                      }
                    }
                  }
                },
                "VALUES": {
                  "type": "object",
                  "description": "Value display settings.",
                  "required": [],
                  "additionalProperties": false,
                  "properties": {
                    "OPT_CHECK": {
                      "type": "boolean",
                      "description": "Enable value display.",
                      "default": false
                    },
                    "DECIMAL_PT": {
                      "type": "integer",
                      "description": "Decimal places.",
                      "default": 0,
                      "minimum": 0,
                      "maximum": 15
                    },
                    "VALUE_EXP": {
                      "type": "boolean",
                      "description": "Use exponential notation.",
                      "default": false
                    },
                    "MINMAX_ONLY": {
                      "type": "object",
                      "description": "Min/max display settings.",
                      "required": [],
                      "additionalProperties": false,
                      "properties": {
                        "MAXMIN": {
                          "type": "string",
                          "description": "Min/max display mode.",
                          "default": "Min & Max",
                          "oneOf": [
                            {
                              "title": "Min. & Max",
                              "const": "Min & Max"
                            },
                            {
                              "title": "Absolut Max",
                              "const": "Abs Max"
                            },
                            {
                              "title": "Maximum",
                              "const": "max"
                            },
                            {
                              "title": "MMinimumin",
                              "const": "min"
                            }
                          ]
                        },
                        "LIMIT_SCALE": {
                          "type": "integer",
                          "description": "Scale limit.",
                          "default": 0
                        }
                      }
                    },
                    "SET_ORIENT": {
                      "type": "integer",
                      "description": "Value text orientation.",
                      "default": 0
                    }
                  }
                },
                "LEGEND": {
                  "type": "object",
                  "description": "Legend display settings.",
                  "required": [],
                  "additionalProperties": false,
                  "properties": {
                    "OPT_CHECK": {
                      "type": "boolean",
                      "description": "Enable legend display.",
                      "default": false
                    },
                    "POSITION": {
                      "type": "string",
                      "description": "Legend position.",
                      "default": "left",
                      "oneOf": [
                        {
                          "title": "Right",
                          "const": "right"
                        },
                        {
                          "title": "Left",
                          "const": "left"
                        },
                        {
                          "title": "Top",
                          "const": "top"
                        },
                        {
                          "title": "Bottom",
                          "const": "bottom"
                        }
                      ]
                    },
                    "VALUE_EXP": {
                      "type": "boolean",
                      "description": "Use exponential notation for legend values.",
                      "default": true
                    },
                    "DECIMAL_PT": {
                      "type": "integer",
                      "description": "Decimal places for legend values.",
                      "default": 0,
                      "minimum": 0,
                      "maximum": 15
                    }
                  }
                },
                "CODE_CHECKING_RATIO": {
                  "type": "object",
                  "description": "Steel code checking ratio display settings.",
                  "required": [],
                  "additionalProperties": false,
                  "properties": {
                    "CHECK": {
                      "type": "boolean",
                      "description": "Enable code checking ratio display.",
                      "default": true
                    },
                    "DISPLAY_MEMBERS": {
                      "type": "object",
                      "description": "Steel member types to display.",
                      "required": [],
                      "additionalProperties": false,
                      "properties": {
                        "BEAM": {
                          "type": "boolean",
                          "description": "Display beam members.",
                          "default": true
                        },
                        "COLUMN": {
                          "type": "boolean",
                          "description": "Display column members.",
                          "default": true
                        },
                        "BRACE": {
                          "type": "boolean",
                          "description": "Display brace members.",
                          "default": true
                        }
                      }
                    },
                    "COLUMN_SECTION_SIZE": {
                      "type": "object",
                      "description": "Column section size display settings.",
                      "required": [],
                      "additionalProperties": false,
                      "properties": {
                        "SCALE_FACTOR": {
                          "type": "number",
                          "description": "Scale factor for column section visualization.",
                          "default": 1,
                          "minimum": 0.1,
                          "maximum": 100
                        }
                      }
                    },
                    "VALUE_OPTION": {
                      "type": "object",
                      "description": "Value display format settings.",
                      "required": [],
                      "additionalProperties": false,
                      "properties": {
                        "DECIMAL_PLACES": {
                          "type": "integer",
                          "description": "Number of decimal places.",
                          "default": 2,
                          "minimum": 0,
                          "maximum": 15
                        },
                        "EXPONENTIAL": {
                          "type": "boolean",
                          "description": "Use exponential notation.",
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
      }
    }
  }
}
```

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根对象] 根参数对象 | `"Argument"` | Object | — | **Required** |
| 2 | [General] 图像文件保存路径及文件名 例：C:\MIDAS\Images\result.jpg | `"EXPORT_PATH"` | String | — | **Required** |
| 3 | [General] Smart Report 图像名称 | `"FIGURE_NAME"` | String | — | Optional |
| 4 | [General] 隐藏选项 | `"SET_HIDDEN"` | Boolean | `false` | Optional |
| 5 | [General] 激活 *) | `"ACTIVE"` | Object | — | Optional |
| 6 | [General] 图像宽度像素尺寸 约束: · 取值范围: >= 100, <= 10000 | `"WIDTH"` | Integer | `1000` | Optional |
| 7 | [General] 图像高度像素尺寸 约束: · 取值范围: >= 100, <= 10000 | `"HEIGHT"` | Integer | `1000` | Optional |
| 8 | [General] 施工阶段名称 | `"STAGE_NAME"` | String | — | Optional |
| 9 | [General] 角度 | `"ANGLE"` | Object | — | Optional |
| 9.1 | [General] 水平 | `"HORIZONTAL"` | Number | `0` | Optional |
| 9.2 | [General] 竖直 | `"VERTICAL"` | Number | `0` | Optional |
| 10 | [General] 显示设置 *) | `"DISPLAY"` | Object | — | Optional |
| 11 | [General] 透视 | `"PERSPECTIVE"` | Boolean | `false` | Optional |
| 12 | [General] 缩放级别 约束: · 取值范围: >= 25, <= 200 | `"ZOOM_LEVEL"` | Number | `100` | Optional |
| 13 | [General] 背景颜色（上部） | `"BGCOLOR_TOP"` | Object | — | Optional |
| 14 | [General] 结果图形 | `"RESULT_GRAPHIC"` | Object | — | **Required** |
| 14.1 | [General] 当前模式 · 钢结构设计："INFLL_DESIGN_STEEL" | `"CURRENT_MODE"` | String (oneOf) | — | **Required** |
| 14.2 | [General] 荷载工况/组合 | `"LOAD_CASE_COMB"` | Object | — | **Required** |
| 14.2.1 | [General] 荷载工况类型 · 钢结构设计荷载组合："CBS" | `"TYPE"` | String (oneOf) | — | **Required** |
| 14.2.2 | [General] 荷载名称 | `"NAME"` | String | — | **Required** |
| 14.3 | [General] 按分量的比率 · Axial："Axial" · Shear-y："Shear-y" · Shear-z："Shear-z" · Bend-y："Bend-y" · Bend-z："Bend-z" · Combined："Combined" | `"COMPONENTS"` | Object | — | Optional |
| 14.4 | [General] 显示类型 *) | `"TYPE_OF_DISPLAY"` | Object | — | Optional |
| 14.4.1 | [General] 等值线 | `"CONTOUR"` | Object | — | Optional |
| 14.4.2 | [General] 数值 | `"VALUES"` | Object | — | Optional |
| 14.4.3 | [General] 图例 | `"LEGEND"` | Object | — | Optional |
| 14.4.4 | [当 "COMP" 为 Combined 时] 规范验算比 | `"CODE_CHECKING_RATIO"` | Object | — | Optional |

> `RESULT_GRAPHIC` 下级除上表外，Schema 中还定义了详细的嵌套字段（各颜色/数值/图例选项的默认值·范围请参见上面的 **JSON Schema** 块）。

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "EXPORT_PATH": "C:\\MIDAS\\result\\steel design result.jpg",
    "SET_HIDDEN": true,
    "WIDTH": 1000,
    "HEIGHT": 1000,
    "PERSPECTIVE": false,
    "ZOOM_LEVEL": 100,
    "RESULT_GRAPHIC": {
      "CURRENT_MODE": "INFLL_DESIGN_STEEL",
      "LOAD_CASE_COMB": {
        "TYPE": "CBS",
        "NAME": "STEEL_gLCB5"
      },
      "COMPONENTS": {
        "COMP": "Combined"
      },
      "TYPE_OF_DISPLAY": {
        "LEGEND": {
          "OPT_CHECK": true,
          "VALUE_EXP": false,
          "DECIMAL_PT": 3
        },
        "CONTOUR": {
          "OPT_CHECK": true,
          "OPTIONS": {
            "GRADIENT_FILL": true
          }
        },
        "VALUES": {
          "OPT_CHECK": true,
          "DECIMAL_PT": 5,
          "VALUE_EXP": true,
          "SET_ORIENT": 15,
          "MINMAX_ONLY": {
            "MAXMIN": "min",
            "LIMIT_SCALE": 5
          }
        },
        "CODE_CHECKING_RATIO": {
          "CHECK": true,
          "DISPLAY_MEMBERS": {
            "COLUMN": true,
            "BEAM": false,
            "BRACE": true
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
  "message": "MIDAS GEN NX command complete"
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/DREULT"

# 강재 설계 결과 이미지 캡처/저장
payload = {
  "Argument": {
    "EXPORT_PATH": "C:\\MIDAS\\result\\steel design result.jpg",
    "SET_HIDDEN": true,
    "WIDTH": 1000,
    "HEIGHT": 1000,
    "PERSPECTIVE": false,
    "ZOOM_LEVEL": 100,
    "RESULT_GRAPHIC": {
      "CURRENT_MODE": "INFLL_DESIGN_STEEL",
      "LOAD_CASE_COMB": {
        "TYPE": "CBS",
        "NAME": "STEEL_gLCB5"
      },
      "COMPONENTS": {
        "COMP": "Combined"
      },
      "TYPE_OF_DISPLAY": {
        "LEGEND": {
          "OPT_CHECK": true,
          "VALUE_EXP": false,
          "DECIMAL_PT": 3
        },
        "CONTOUR": {
          "OPT_CHECK": true,
          "OPTIONS": {
            "GRADIENT_FILL": true
          }
        },
        "VALUES": {
          "OPT_CHECK": true,
          "DECIMAL_PT": 5,
          "VALUE_EXP": true,
          "SET_ORIENT": 15,
          "MINMAX_ONLY": {
            "MAXMIN": "min",
            "LIMIT_SCALE": 5
          }
        },
        "CODE_CHECKING_RATIO": {
          "CHECK": true,
          "DISPLAY_MEMBERS": {
            "COLUMN": true,
            "BEAM": false,
            "BRACE": true
          }
        }
      }
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(res.json())
```

<!-- om-fields:56823620531865 -->
**OM 原文补充字段 — Steel Design Result ([56823620531865](https://support.midasuser.com/hc/en-us/articles/56823620531865))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 13 | [General] Background Color Bottom | `"BGCOLOR_BOTTOM"` | object | - | Optional |
| 14.4.5 | [When "CURRENT_MODE" is INFLL_DESIGN_RC,INFLL_DESIGN_SRC] Reinforcement | `"REINFORCEMENT"` | object | - | Optional |
| 14.4.5.2 | Reinforcement Type · Rebar: "REBAR" | `"REINFORCEMENT_TYPE"` | string | "REBAR" | Optional |
| 14.4.5.3.4 | Wall | `"WALL"` | boolean | true | Optional |
| 14.4.5.4 | Output Component | `"OUTPUT_COMPONENT"` | object | - | Optional |
| 14.4.5.4.1 | Ratio Axial Stress | `"RATIO_AXIAL_STRESS"` | boolean | true | Optional |
| 14.4.5.4.2 | Main Rebar | `"MAIN_REBAR"` | boolean | true | Optional |
| 14.4.5.4.3 | Shear Reinforcement | `"SHEAR_REINFORCEMENT"` | boolean | true | Optional |
| 14.5 | Output Section Location | `"OUTPUT_SECT_LOCATION"` | object | - | Optional |
| 14.5.1 | I End | `"OPT_I"` | boolean | false | Optional |
| 14.5.2 | Center/Mid | `"OPT_CENTER_MID"` | boolean | false | Optional |
| 14.5.3 | J End | `"OPT_J"` | boolean | false | Optional |
| 14.5.4 | Max/All · Max: "Max" · All: "All" | `"OPT_MAX_ALL"` | string | "Max" | Optional |

<!-- /om-fields -->


---

## 27. `DESIGN/STEEL/KDS-41-30-2022/TABLE` — Steel Member Design Forces（钢构件设计内力）<a id="design-steel-kds-41-30-2022-table"></a>

> **功能：** 返回钢结构设计内力表（STEELMEMBERDESIGNFORCES）或保存为文件。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/TABLE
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
            "STEELMEMBERDESIGNFORCES"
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

### 参数

| No. | 说明 | Key | 类型 | 默认值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | Argument 包装 | `"Argument"` | Object | — | **Required** |
| 2 | 表格名称 · 响应表格标题 | `"TABLE_NAME"` | String | `""` | Optional |
| 3 | 结果表格类型 · "STEELMEMBERDESIGNFORCES" | `"TABLE_TYPE"` | String (enum) | — | **Required** |
| 4 | 结果表格保存路径 | `"EXPORT_PATH"` | String | — | Optional |
| 5 | 响应单位设置 | `"UNIT"` | Object | `"System"` | Optional |
| 6 | 响应数字格式 | `"STYLES"` | Object | `"System"` | Optional |
| 7 | 结果表格成分 | `"COMPONENTS"` | Array[String] | — | Optional |
| 8 | 节点/单元号输入 · 三种方式只能选用一种 | `"NODE_ELEMS"` | Object | — | Optional |
| 9 | 单元位置编号 · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array[String] | `["All"]` | Optional |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "STEELMEMBERDESIGNFORCES",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\SteelMemberForces.json",
    "COMPONENTS": [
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
    "PARTS": [
      "All",
      "PartI",
      "Part1/4",
      "Part2/4",
      "Part3/4",
      "PartJ"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        1072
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
    "DIST": "M",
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
        "1072",
        "I",
        "gLCB183",
        "Max",
        "0.0000",
        "0.0000",
        "-137.7264",
        "0.0000",
        "-144.9112",
        "0.0000"
      ],
      [
        "2",
        "1072",
        "I",
        "gLCB184",
        "Max",
        "0.0000",
        "0.0000",
        "-118.0512",
        "0.0000",
        "-124.2096",
        "0.0000"
      ],
      [
        "3",
        "1072",
        "1/4",
        "gLCB183",
        "Max",
        "0.0000",
        "0.0000",
        "-107.3363",
        "0.0000",
        "-83.5333",
        "0.0000"
      ]
    ]
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
URI = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/TABLE"

# 강재 부재 설계 부재력 표 조회
payload = {
  "Argument": {
    "TABLE_TYPE": "STEELMEMBERDESIGNFORCES",
    "EXPORT_PATH": "C:\\MIDAS\\Result\\SteelMemberForces.json",
    "COMPONENTS": [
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
    "PARTS": [
      "All",
      "PartI",
      "Part1/4",
      "Part2/4",
      "Part3/4",
      "PartJ"
    ],
    "NODE_ELEMS": {
      "KEYS": [
        1072
      ]
    }
  }
}
res = requests.post(URI, headers=HEADERS, json=payload)
print("POST:", res.status_code)
print(res.json())
```

---

## 28. `DESIGN/STEEL/KDS-41-30-2022/OCHECK` — Steel Optimal Design（钢结构优化设计）<a id="design-steel-kds-41-30-2022-ocheck"></a>

> **功能：** 对指定的截面号，从候选截面 DB 中选出满足组合应力比目标的最优截面。
>
> **Source**: [Steel Optimal Design ↗](https://support.midasuser.com/hc/en-us/articles/57389695353241)（2026-11-26 文档化）
>
> ⚠️ 官方文章中**没有请求·响应示例，只有 JSON Schema 和 Specifications 表**。下面的请求示例是依据 Schema 构造的。若将 `OUTPUT.MODEL_UPDATE` 设为 `true` 发送，模型将被修改。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/OCHECK
```

### Active Methods

`POST`

### 参数（`"Argument"` 对象）

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 截面列表及设计准则（仅 POST 输入） | `"SECT_LIST"` | Array[Object] | - | **Required** |
| 1.1 | └ 截面号（必须输入编号，而非名称） | `"SECT_NO"` | Integer | - | **Required** |
| 1.2 | └ 组合应力比的目标限值 | `"ALLOW"` | Number | `1` | Optional |
| 1.3 | └ SectDB · BUILT（焊接截面）："BUILT" · KS21（韩国标准轧制截面）："KS21" · USER（用户定义截面）："USER" | `"SECT_DB"` | String | - | **Required** |
| 1.4 | └ 形状 · L 形角钢："L" · C 形槽钢："C" · H 形："H" · T 形："T" · 箱形管："B" · 钢管："P" · 圆钢："SR" · 方钢："SB" · 组合 L："2L" · 组合 C："2C" | `"SHAPE"` | String | - | Optional |
| 1.5 | └ D1，默认值基于 DB 截面中定义的默认尺寸。 | `"D1"` | Number | - | Optional |
| 1.6 | └ D2，默认值基于 DB 截面中定义的默认尺寸。 | `"D2"` | Number | - | Optional |
| 1.7 | └ D3，默认值基于 DB 截面中定义的默认尺寸。 | `"D3"` | Number | - | Optional |
| 1.8 | └ D4，默认值基于 DB 截面中定义的默认尺寸。 | `"D4"` | Number | - | Optional |
| 1.9 | └ D5，默认值基于 DB 截面中定义的默认尺寸。 | `"D5"` | Number | - | Optional |
| 1.10 | └ D6，默认值基于 DB 截面中定义的默认尺寸。 | `"D6"` | Number | - | Optional |
| 2 | 分析选项 | `"ANALYSIS_OPT"` | Object | - | Optional |
| 2.1 | └ 分析次数（0=仅选择，最大 10） 约束: · 取值范围: >= 0, <= 10 | `"ANAL_TIME"` | Integer | `1` | Optional |
| 3 | 柱设计 | `"COLUMN_DESIGN"` | Object | - | Optional |
| 3.1 | └ 施加的内力和弯矩 · 轴力和弯矩："0" · 仅轴力："1" | `"APPLIED_FORCES"` | Integer | `0` | Optional |
| 3.2 | └ 组合柱拼接连接方式 · Internal Const（内侧固定，向外扩展）："0" · External Const（外侧固定，向内调整）："1" | `"JOINT_METHOD"` | Integer | `1` | Optional |
| 4 | 输出选项 | `"OUTPUT"` | Object | - | Optional |
| 4.1 | └ 优化设计（最大比） | `"GRAPH_MAX_RATIO"` | Boolean | `false` | Optional |
| 4.2 | └ 优化设计（平均比） | `"GRAPH_AVG_RATIO"` | Boolean | `false` | Optional |
| 4.3 | └ 优化设计（重量） | `"GRAPH_WEIGHT"` | Boolean | `false` | Optional |
| 4.4 | └ 优化设计（重量和） | `"GRAPH_WEIGHT_SUM"` | Boolean | `false` | Optional |
| 4.5 | └ 优化设计（重量比） | `"GRAPH_WEIGHT_RATIO"` | Boolean | `false` | Optional |
| 4.6 | └ 文本报告 | `"TEXT_REPORT"` | Boolean | `false` | Optional |
| 4.7 | └ 更新模型 | `"MODEL_UPDATE"` | Boolean | `false` | Optional |
| 4.8 | └ 导出路径（文件夹或前缀） 例：C:\MIDAS\Report\optimal_design | `"EXPORT_PATH"` | String | - | Optional |
| 5 | 板厚数据（仅当 SectDB=BUILT 时） | `"PLATE_THICKNESS"` | Array[Number] | - | Optional |
| 6 | [当 "SECT_DB" 为 USER 时] 用户定义截面 DB（仅当 SectDB=USER 时） | `"USER_DEFINED_SECT"` | Array[Object] | - | **Required** |
| 6.1 | └ 编号 | `"NO"` | Integer | - | **Required** |
| 6.2 | └ 形状 | `"SHAPE"` | String | - | **Required** |
| 6.3 | └ D1 | `"D1"` | Number | `0` | Optional |
| 6.4 | └ D2 | `"D2"` | Number | `0` | Optional |
| 6.5 | └ D3 | `"D3"` | Number | `0` | Optional |
| 6.6 | └ D4 | `"D4"` | Number | `0` | Optional |
| 6.7 | └ D5 | `"D5"` | Number | `0` | Optional |
| 6.8 | └ D6 | `"D6"` | Number | `0` | Optional |

### Request / Response JSON

**POST Request Body**（依据 Schema 构造）

```json
{
  "Argument": {
    "SECT_LIST": [
      {"SECT_NO": 1, "ALLOW": 0.9, "SECT_DB": "KS21", "SHAPE": "H"}
    ],
    "ANALYSIS_OPT": {"ANAL_TIME": 0},
    "OUTPUT": {"TEXT_REPORT": true, "MODEL_UPDATE": false}
  }
}
```

> 官方文章中未记载响应结构。

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}

payload = {
    "Argument": {
        "SECT_LIST": [{"SECT_NO": 1, "SECT_DB": "KS21", "SHAPE": "H"}],
        "ANALYSIS_OPT": {"ANAL_TIME": 0},
        "OUTPUT": {"TEXT_REPORT": True, "MODEL_UPDATE": False},
    }
}
res = requests.post(f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022/OCHECK", headers=HEADERS, json=payload)
print(res.status_code, res.text)
```

---

## End-to-End 工作流<a id="end-to-end-workflow"></a>

下面的示例将钢结构设计的典型流程串联为一体：**设计规范选项（DCO, PUT）→ 无支撑长度（LENG, POST）→ 设计构件指定（MEMB, PUT）→ 执行规范验算（CODE-ANAL）→ 查询结果表（CODE-TABLE / TABLE）**。包含处理通用 base 前缀的可复用辅助函数。

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/gen"   # Gen NX (Civil NX는 /civil)
HEADERS = {"MAPI-Key": "<발급된 키>", "Content-Type": "application/json"}
STEEL_BASE = f"{BASE_URL}/DESIGN/STEEL/KDS-41-30-2022"


def steel(method, code, payload=None):
    """DESIGN/STEEL/KDS-41-30-2022/<code> 공통 호출 헬퍼"""
    url = f"{STEEL_BASE}/{code}"
    res = requests.request(method, url, headers=HEADERS, json=payload)
    res.raise_for_status()
    try:
        return res.json()
    except ValueError:
        return res.text


# 1) 설계 코드 옵션 설정 (DCO, PUT) — config-singleton
steel("PUT", "DCO", {
    "Assign": {"1": {
        "DGNCODE": "KDS 41 30 : 2022",
        "DEFL_CHK": True,
        "SEISMIC": False,
        "COMB_RATIO": 0,
    }}
})

# 2) 비지지 길이 설정 (LENG, POST) — member-CRUD
steel("POST", "LENG", {
    "Assign": {
        "888": {"LY": 3.5, "LZ": 3.5, "LB": 3.5},
        "891": {"LY": 4.0, "LZ": 4.0, "LB": 2.0},
    }
})

# 3) 설계 부재 배정 (MEMB, PUT) — 요소를 설계 부재로 묶음
steel("PUT", "MEMB", {
    "Assign": {
        "1": {"AELEM": [933, 934], "bREVERSE": False},
        "2": {"AELEM": [906, 891], "bREVERSE": True},
    }
})

# 4) 강재 코드 검토 수행 (CODE-ANAL, POST) — 전체 요소 대상
print("코드 검토:", steel("POST", "CODE-ANAL", {"Argument": {"PERFORM_TYPE": "ALL"}}))

# 5-a) 코드 검토 결과 표 조회 (CODE-TABLE, POST)
table = steel("POST", "CODE-TABLE", {
    "Argument": {
        "TABLE_TYPE": "MEMB",
        "PRI_SORT": 1,
        "RESULT": 0,
        "COMPONENTS": ["CHK", "MEMB", "SECT", "Section", "Material", "COM", "RatPc"],
        "ELEMS": {"KEYS": [888]},
    }
})
print("검토 표:", table)

# 5-b) 강재 부재 설계 부재력 표 조회 (TABLE, POST)
forces = steel("POST", "TABLE", {
    "Argument": {
        "TABLE_TYPE": "STEELMEMBERDESIGNFORCES",
        "COMPONENTS": ["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
        "NODE_ELEMS": {"KEYS": [1072]},
    }
})
print("부재력 표:", forces)
```
