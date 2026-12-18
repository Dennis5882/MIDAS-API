# 501. Design Code – STEEL KDS 41 30:2022（鋼結構設計）

> **非官方參考譯文**，原文為 [501_Design_Steel_KDS41302022.md](../501_Design_Steel_KDS41302022.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

> **適用產品：** MIDAS Gen NX · MIDAS Civil NX **Base URL：**
> ```
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> ```
> **認證請求頭：** `MAPI-Key: <발급된 키>` **出處：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

本章涵蓋**鋼結構（Steel）設計規範 KDS 41 30:2022** 中與設計輸入·執行·結果相關的 **28 個端點**（使用通用前綴 `KDS-41-30-2022/<CODE>` 的端點 27 個 + 鋼結構設計規範選擇端點 `DSTL` 1 個）。除 `DSTL` 外的 27 個端點共用以下通用 URI 前綴。

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/<CODE>
```

其中 `<CODE>` 為各端點代碼（`DCO`、`LENG`、`MEMB`、`CODE-ANAL` 等）。

> ⚠️ **2026-09-06 新增反映：** `DESIGN/STEEL/DSTL`（選擇目前鋼結構設計規範）的原文創建日期為 2026-05-04，早已存在，但在定期檢查（2026-09-06）中確認該文章與手冊首頁一同更新（2026-09-04）時才發現。由于它是不使用 `KDS-41-30-2022` 前綴的獨立 URI，因此在不影響編號體系的前提下以 `## 0.` 添加。RC 側對應端點為 [第 502 章 `DESIGN/RC/DRC`](.././502_Design_RC_KDS41202022.md#design-rc-drc)。

> **通用約定 — 請求包裝：**
> - **設置（config）·構件（member）端點**在頂層放置 `"Assign"` 物件，並在其中以目標 ID（單元·構件·材料 ID 等）作為**字符串鍵**來承載各條記錄。GET 回應的頂層鍵會變為對應端點代碼（例：`DCO`、`LENG`），以相同結構返回。
> - **執行/結果（action）端點**是在頂層放置 `"Argument"` 物件而非 `"Assign"` 的僅限 POST 的操作。

> **3 種方法模式：**
> 1. **Config-singleton**（例：`DCO`、`DCTL`、`LLRF`、`SRDF`、`SMODI`、`MEMB`）— 每個模型只有一個全局/集合設置，**沒有 POST**。記錄在首次查詢時隱式創建，或通過 **PUT** 設置/修改。（`LCTB` 是僅支持 `GET`·`DELETE` 的派生資訊。）
> 2. **Member-CRUD**（例：`HCBM`、`LENG`、`KFAC`、`LTSR`、`SLRS`、`SERV`、`EQCT`、`ULCT`、`SUEQ`、`CRCM`、`CMFT`、`FMAG`、`CBFT`、`MBTP`、`MLLR`）— 支持基于構件/ID 鍵的**完整 CRUD**（POST·GET·PUT·DELETE）。
> 3. **POST-action**（`CODE-ANAL`、`CODE-TABLE`、`CODE-REPORT`、`DREULT`、`TABLE`、`OCHECK`）— 作為執行檢核·結果表·報告·圖像輸出等**操作，僅支持 POST**。

> ⚠️ **各端點的 Active Methods 不同。** 請嚴格遵循下面各節的 **Active Methods**。（例：`DCO`/`DCTL`/`LLRF`/`SMODI`/`MEMB` = GET·PUT·DELETE，`LCTB` = GET·DELETE，`SRDF` = GET·DELETE·PUT，6 個 action 端點 = POST。）

---

## Endpoint 列表<a id="endpoints"></a>

### 第 1 組. 設計規範·常規設置

| No. | Endpoint | 功能 | Active Methods |
|-----|----------|------|----------------|
| 0 | [`DESIGN/STEEL/DSTL`](#design-steel-dstl) | Design Code（鋼結構設計規範選擇，不使用 `KDS-41-30-2022` 前綴） | GET · PUT · DELETE |
| 1 | [`.../DCO`](#design-steel-kds-41-30-2022-dco) | Design Code Option（設計規範選項） | GET · PUT · DELETE |
| 2 | [`.../DCTL`](#design-steel-kds-41-30-2022-dctl) | Definition of Frame（框架定義） | GET · PUT · DELETE |
| 3 | [`.../LLRF`](#design-steel-kds-41-30-2022-llrf) | Live Load Reduction Factor（活載重折減係數） | GET · PUT · DELETE |
| 4 | [`.../LCTB`](#design-steel-kds-41-30-2022-lctb) | Load Contribution for Nonlinear Load Case（非線性載重狀況載重貢獻） | GET · DELETE |
| 5 | [`.../SRDF`](#design-steel-kds-41-30-2022-srdf) | Strength Reduction Factors（強度折減係數 φ） | GET · DELETE · PUT |
| 6 | [`.../SERV`](#design-steel-kds-41-30-2022-serv) | Serviceability Parameters（正常使用參數） | POST · GET · PUT · DELETE |
| 7 | [`.../EQCT`](#design-steel-kds-41-30-2022-eqct) | Seismic Load Combination Type（地震載重組合類型） | POST · GET · PUT · DELETE |
| 8 | [`.../ULCT`](#design-steel-kds-41-30-2022-ulct) | Underground Load Combination Type（地下載重組合類型） | POST · GET · PUT · DELETE |
| 9 | [`.../SUEQ`](#design-steel-kds-41-30-2022-sueq) | Scale up Factor for Earthquake（地震放大係數） | POST · GET · PUT · DELETE |
| 10 | [`.../CRCM`](#design-steel-kds-41-30-2022-crcm) | Combined Ratio Calculation Method for Circular Section（圓形斷面組合比計算方法） | POST · GET · PUT · DELETE |

### 第 2 組. 各構件設計參數

| No. | Endpoint | 功能 | Active Methods |
|-----|----------|------|----------------|
| 11 | [`.../HCBM`](#design-steel-kds-41-30-2022-hcbm) | Haunched Beam Assignment（加腋梁指定） | POST · GET · PUT · DELETE |
| 12 | [`.../LENG`](#design-steel-kds-41-30-2022-leng) | Unbraced Length（無支撐長度 L, Lb） | POST · GET · PUT · DELETE |
| 13 | [`.../KFAC`](#design-steel-kds-41-30-2022-kfac) | Effective Length Factor（有效長度係數 K） | POST · GET · PUT · DELETE |
| 14 | [`.../LTSR`](#design-steel-kds-41-30-2022-ltsr) | Limiting Slenderness Ratio（細長比限值） | POST · GET · PUT · DELETE |
| 15 | [`.../CMFT`](#design-steel-kds-41-30-2022-cmft) | Equivalent Moment Correction Factor（等效彎矩修正係數 Cm） | POST · GET · PUT · DELETE |
| 16 | [`.../FMAG`](#design-steel-kds-41-30-2022-fmag) | Moment Magnifier（彎矩放大係數 B1/Δb, B2/Δs） | POST · GET · PUT · DELETE |
| 17 | [`.../CBFT`](#design-steel-kds-41-30-2022-cbft) | Bending Coefficient（彎曲係數 Cb） | POST · GET · PUT · DELETE |
| 18 | [`.../MBTP`](#design-steel-kds-41-30-2022-mbtp) | Modify Member Type（修改構件類型） | POST · GET · PUT · DELETE |
| 19 | [`.../SLRS`](#design-steel-kds-41-30-2022-slrs) | Seismic Load Resisting System by Member（各構件耐震體系） | POST · GET · PUT · DELETE |
| 20 | [`.../MLLR`](#design-steel-kds-41-30-2022-mllr) | Modify Live Load Reduction Factor（修改活載重折減係數） | POST · GET · PUT · DELETE |
| 21 | [`.../MEMB`](#design-steel-kds-41-30-2022-memb) | Member Assignment（設計構件指定） | GET · PUT · DELETE |

### 第 3 組. 材料

| No. | Endpoint | 功能 | Active Methods |
|-----|----------|------|----------------|
| 22 | [`.../SMODI`](#design-steel-kds-41-30-2022-smodi) | Modify Steel Material（修改鋼材材料） | GET · PUT · DELETE |

### 第 4 組. 設計執行·結果（僅限 POST）

| No. | Endpoint | 功能 | Active Methods |
|-----|----------|------|----------------|
| 23 | [`.../CODE-ANAL`](#design-steel-kds-41-30-2022-code-anal) | Steel Code Check Perform（執行鋼結構規範檢核） | POST |
| 24 | [`.../CODE-TABLE`](#design-steel-kds-41-30-2022-code-table) | Steel Code Check Table（鋼結構規範檢核表） | POST |
| 25 | [`.../CODE-REPORT`](#design-steel-kds-41-30-2022-code-report) | Steel Code Check Report（鋼結構規範檢核報告） | POST |
| 26 | [`.../DREULT`](#design-steel-kds-41-30-2022-dreult) | Steel Design Result（鋼結構設計結果圖像） | POST |
| 27 | [`.../TABLE`](#design-steel-kds-41-30-2022-table) | Steel Member Design Forces（鋼構件設計內力） | POST |
| 28 | [`.../OCHECK`](#design-steel-kds-41-30-2022-ocheck) | Steel Optimal Design（鋼結構優化設計） | POST |

---

## 0. `DESIGN/STEEL/DSTL` — Design Code（鋼結構設計規範選擇）<a id="design-steel-dstl"></a>

> **功能：** 選擇目前項目所適用的**鋼結構設計規範**。與本章其餘 27 個端點（`KDS-41-30-2022/<CODE>`）不同，這是 URI 不使用 `KDS-41-30-2022` 前綴的獨立上級選擇端點。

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

> ⚠️ **2026-09-28 反映官方修訂 — 刪除關鍵字。** 2026-09-06 時原文將 `"maxProperties"` 誤寫為 `"maxroperties"`，但經 2026-09-28 修訂，原文 Schema（英文·韓文均是）中 `maxProperties` 關鍵字本身已消失。按照官方基准，上面的 Schema 中也刪除了該行。但僅憑官方文檔無法判斷這是有意刪除還是漏改。結構相同的第 502 章 `DESIGN/RC/DRC` 仍使用 `"maxProperties"`。

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 設計規範 · KDS 41 30 : 2022："KDS 41 30 : 2022" | `"DGNCODE"` | String (enum) | — | **Required** |

### Request / Response JSON

**PUT 請求本文**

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

> **參考：** GET 回應的頂層鍵與端點名相同，為 `"DSTL"`。作用相同的第 502 章 `DESIGN/RC/DRC` 的回應鍵為與端點名不同的 `"DCON"`，二者規則不同，請注意。另外，第 115 章 [`/db/DSTL`](.././115_DB_Design.md#db-dstl) 雖然名稱相同，但是 URI·Schema 不同的另一箇舊命名空間端點。

### Python 範例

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

## 1. `DESIGN/STEEL/KDS-41-30-2022/DCO` — Design Code Option（設計規範選項）<a id="design-steel-kds-41-30-2022-dco"></a>

> **功能：** 設置鋼結構設計規範（KDS 41 30:2022）以及側向支撐·撓度檢核·耐震特殊規定·圓形斷面組合比方法等全局設計選項。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 設計規範 · KDS 41 30 : 2022："KDS 41 30 : 2022" | `"DGNCODE"` | String (enum) | — | **Required** |
| 3 | [General] 所有梁/主梁均有側向支撐 | `"LAT_BRACE"` | Boolean | `false` | Optional |
| 4 | [General] 檢核梁/柱撓度 | `"DEFL_CHK"` | Boolean | `true` | Optional |
| 5 | [General] 應用耐震設計特殊規定 | `"SEISMIC"` | Boolean | `false` | Optional |
| 6 | [General] 圓形斷面組合比方法 · SRSS（平方和開平方）："0" · 線性求和："1" | `"COMB_RATIO"` | Integer | `0` | Optional |
| 7 | [當 "SEISMIC" 為 true 時] 體系 · 特殊彎矩框架："Special Moment Frames" · 中等彎矩框架："Intermediate Moment Frames" · 普通彎矩框架："Ordinary Moment Frames" · 特殊中心支撐框架："Special Concentrically Braced Frames" · 普通中心支撐框架："Ordinary Concentrically Braced Frames" · 偏心支撐框架："Eccentrically Braced Frames" · 挫屈約束支撐框架："Buckling-Restrained Braced Frames" · 特殊鋼板剪力牆："Special Plate Shear Walls" | `"SEIS_SYS"` | String (enum) | `"Special Moment Frames"` | **Required** |
| 8 | [當 "SEISMIC" 為 true 時] 頂層考慮強柱弱梁 | `"COL_WEAK"` | Boolean | `true` | Optional |
| 9 | [General] 地下構件使用地下載重組合類型 | `"UNDGR_LD"` | Boolean | `true` | Optional |

### Request / Response JSON

**PUT 請求本文**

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

### Python 範例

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

## 2. `DESIGN/STEEL/KDS-41-30-2022/DCTL` — Definition of Frame（框架定義）<a id="design-steel-kds-41-30-2022-dctl"></a>

> **功能：** 定義設計框架在 X/Y 方向是否有側向支撐（Sway/Non-sway）、有效長度係數自動計算、設計類型（3D/平面）。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 框架 X 方向 · Unbraced \| Sway："Unbraced Sway" · Braced \| Non-sway："Braced Non-sway" | `"FRAMEX"` | String (oneOf) | `"Braced Non-sway"` | Optional |
| 3 | [General] 框架 Y 方向 · Unbraced \| Sway："Unbraced Sway" · Braced \| Non-sway："Braced Non-sway" | `"FRAMEY"` | String (oneOf) | `"Braced Non-sway"` | Optional |
| 4 | [General] 自動計算有效長度係數 | `"bAUTOKF"` | Boolean | `false` | Optional |
| 5 | [General] 設計類型 · 3-D："3D" · X-Z 平面："XZ" · Y-Z 平面："YZ" · X-Y 平面："XY" | `"DT"` | String (oneOf) | `"3D"` | Optional |

### Request / Response JSON

**PUT 請求本文**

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

### Python 範例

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

## 3. `DESIGN/STEEL/KDS-41-30-2022/LLRF` — Live Load Reduction Factor（活載重折減係數）<a id="design-steel-kds-41-30-2022-llrf"></a>

> **功能：** 設置按樓層·平面範圍的活載重折減係數表及適用分量（軸力/彎矩/剪力）。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | 計算規則 · 按一般設計規範："0" · 按中國標准："1" | `"CALC_RULE"` | Integer | `0` | Optional |
| 3 | [General] 適用分量 · 全部內力："ALL" · 軸力："AXIAL" · 彎矩："MOMENTS" · 剪力："SHEAR" | `"APPLIED_COMP"` | Array[String] | `["AXIAL"]` | Optional |
| 4 | [General] 活載重狀況名稱 | `"LIVE_LOAD_CASES"` | Array[String] | — | Optional |
| 5 | [General] 折減資料表 | `"REDUCTION_DATA"` | Array[Object] | — | **Required** |
| 5.1 | [General] 樓層 | `"STORY"` | String | — | **Required** |
| 5.2 | [General] X Min | `"XMIN"` | Number | `0` | Optional |
| 5.3 | [General] X Max | `"XMAX"` | Number | `0` | Optional |
| 5.4 | [General] Y Min | `"YMIN"` | Number | `0` | Optional |
| 5.5 | [General] Y Max | `"YMAX"` | Number | `0` | Optional |
| 5.6 | [當 "CALC_RULE" 為 0 時] 最大值(Rmax) · 1："1" · 0.95："0.95" · 0.9："0.9" · 0.85："0.85" · 0.8："0.8" · 0.75："0.75" · 0.7："0.7" · 0.65："0.65" · 0.6："0.6" · 0.55："0.55" · 0.5："0.5" | `"RANGE_MAX"` | Number | `1` | Optional |
| 5.7 | [當 "CALC_RULE" 為 0 時] 最小值(Rmin) · 1："1" · 0.95："0.95" · 0.9："0.9" · 0.85："0.85" · 0.8："0.8" · 0.75："0.75" · 0.7："0.7" · 0.65："0.65" · 0.6："0.6" · 0.55："0.55" · 0.5："0.5" | `"RANGE_MIN"` | Number | `0.5` | Optional |

### Request / Response JSON

**PUT 請求本文**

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

### Python 範例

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

## 4. `DESIGN/STEEL/KDS-41-30-2022/LCTB` — Load Contribution for Nonlinear Load Case（非線性載重狀況載重貢獻）<a id="design-steel-kds-41-30-2022-lctb"></a>

> **功能：** 查詢/刪除針對非線性分析載重狀況的載重貢獻（Load Contribution）定義。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 載重貢獻名稱 | `"NAME"` | String | — | **Required** |
| 3 | [General] 說明 | `"DESC"` | String | `""` | Optional |
| 4 | [General] 載重貢獻項 | `"BASE_ITEM"` | Array[Object] | — | **Required** |
| 4.1 | [General] 係數 | `"FACTOR"` | Number | — | **Required** |
| 4.2 | [General] 載重狀況名稱 | `"LOAD_CASE_NAME"` | String | — | **Required** |

### Request / Response JSON

**GET Response Body**（LCTB 僅限查詢·刪除）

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

### Python 範例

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

## 5. `DESIGN/STEEL/KDS-41-30-2022/SRDF` — Strength Reduction Factors（強度折減係數 φ）<a id="design-steel-kds-41-30-2022-srdf"></a>

> **功能：** 設置受拉/受壓/受彎/受剪的強度折減係數（φ）值。φ_t2（淨斷面斷裂）固定為 0.75（read-only）。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 毛斷面降伏 (phi_t1) | `"PHI_T1"` | Number | `0.9` | Optional |
| 3 | [General] 淨斷面斷裂 (phi_t2) - 只讀固定值 | `"PHI_T2"` | Number (const 0.75) | `0.75` | Optional |
| 4 | [General] 受壓構件 (phi_c) | `"PHI_C"` | Number | `0.9` | Optional |
| 5 | [General] 受彎構件 (phi_b) | `"PHI_B"` | Number | `0.9` | Optional |
| 6 | [General] 受剪 (phi_v) | `"PHI_V"` | Number | `0.9` | Optional |

### Request / Response JSON

**PUT 請求本文**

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

### Python 範例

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

## 6. `DESIGN/STEEL/KDS-41-30-2022/SERV` — Serviceability Parameters（正常使用參數）<a id="design-steel-kds-41-30-2022-serv"></a>

> **功能：** 設置各構件的撓度控制值（Deflection Control）和撓度放大係數（DAF）。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 撓度控制 | `"DEFLECT_CONTROL"` | Number | `300` | Optional |
| 3 | [General] 撓度放大係數 | `"DAF"` | Number | `1` | Optional |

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

### Python 範例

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

## 7. `DESIGN/STEEL/KDS-41-30-2022/EQCT` — Seismic Load Combination Type（地震載重組合類型）<a id="design-steel-kds-41-30-2022-eqct"></a>

> **功能：** 按構件指定特殊地震載重（Special Seismic Loads）或豎向地震作用（Vertical Seismic Forces）適用類型。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 指定構件類型 · 特殊地震載重："Special Seismic Loads" · 豎向地震作用："Vertical Seismic Forces" | `"TYPE"` | String (oneOf) | — | **Required** |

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

### Python 範例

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

## 8. `DESIGN/STEEL/KDS-41-30-2022/ULCT` — Underground Load Combination Type（地下載重組合類型）<a id="design-steel-kds-41-30-2022-ulct"></a>

> **功能：** 按構件指定是否適用地下載重組合（Underground Loads）。
>
> **ULCT 在官方文檔中出現兩種地址**（2026-12-07 更新。此前為三種，`/db/ULCT` 文章正文的 Input URI `db/LTSR` 已于 2026-12-07 更正為 `db/ULCT`）。
>
> | 位置 | 記載的地址 |
> | --- | --- |
> | 官方目錄 Design 第 8 行鏈接的 [文章 `49513792356505` ↗](https://support.midasuser.com/hc/en-us/articles/49513792356505) | `/db/ULCT` |
> | 本節原文文章 `57424449702681` | `DESIGN/STEEL/KDS-41-30-2022/ULCT` |
>
> 本節直接使用其原文文章明確記載的 `DESIGN/STEEL/KDS-41-30-2022/ULCT`。上一行針對的是另一篇 `/db/` 文章，詳見 [第 115 章第 14 節 `/db/ULCT`](.././115_DB_Design.md#db-ulct)。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | Object | — | **Required** |
| 2 | 分配構件 · 地下載重用 : true · 非地下載重用 : false | `"bUNDERLOADTYPE"` | Boolean (oneOf) | `false` | Optional |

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

### Python 範例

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

## 9. `DESIGN/STEEL/KDS-41-30-2022/SUEQ` — Scale up Factor for Earthquake（地震放大係數）<a id="design-steel-kds-41-30-2022-sueq"></a>

> **功能：** 按構件設置載重狀況/載重組合的軸力·彎矩·剪力地震放大係數。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 載重狀況 - 軸力放大係數 | `"LC_AXIAL"` | Number | `1` | Optional |
| 3 | [General] 載重狀況 - 彎矩放大係數 | `"LC_MOMENT"` | Number | `1` | Optional |
| 4 | [General] 載重狀況 - 剪力放大係數 | `"LC_SHEAR"` | Number | `1` | Optional |
| 5 | [General] 載重組合 - 軸力放大係數 | `"LCOM_AXIAL"` | Number | `1` | Optional |
| 6 | [General] 載重組合 - 彎矩放大係數 | `"LCOM_MOMENT"` | Number | `1` | Optional |
| 7 | [General] 載重組合 - 剪力放大係數 | `"LCOM_SHEAR"` | Number | `1` | Optional |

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

### Python 範例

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

## 10. `DESIGN/STEEL/KDS-41-30-2022/CRCM` — Combined Ratio Calculation Method for Circular Section（圓形斷面組合比計算方法）<a id="design-steel-kds-41-30-2022-crcm"></a>

> **功能：** 按構件設置圓形（管形）斷面的組合強度計算方法（SRSS / Linear Sum）。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 組合強度方法 · SRSS："SRSS" · 線性求和："Linear Sum" | `"METHOD"` | String (oneOf) | — | **Required** |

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

### Python 範例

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

> **功能：** 將單元分組為 Part A/B/C，定義加腋梁（Haunched Beam）設計構件。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 加腋名稱 | `"NAME"` | String | — | **Required** |
| 3 | [General] Part A 單元號輸入（只使用一種方法） | `"PART_A"` | Object | — | **Required** |
| 3.1 | [General] 選擇 Part B 的輸入方法 · 逐個指定單元 ID："KEYS" · 指定 ID 範圍："TO" | `"INPUT_METHOD"` | String (oneOf) | — | **Required** |
| 3.2 | [當 "INPUT_METHOD" 為 KEYS 時] 逐個指定單元 ID 約束: · 項數: 最小 1 | `"KEYS"` | Array[Integer] | — | Optional |
| 3.3 | [當 "INPUT_METHOD" 為 TO 時] 指定 ID 範圍（例："101 to 105"） | `"TO"` | String | — | Optional |
| 4 | [General] Part B 單元號輸入（只使用一種方法） | `"PART_B"` | Object | — | **Required** |
| 5 | [General] Part C 單元號輸入（只使用一種方法） | `"PART_C"` | Object | — | **Required** |
| 6 | [General] 設計位置類型 · Part 1/2："0" · 使用者："1" | `"POS_TYPE"` | Integer (oneOf) | — | **Required** |
| 7 | [當 "POS_TYPE" 為 1 時] 使用者自訂 L1 距離 | `"L1"` | Number | `1` | Optional |
| 8 | [當 "POS_TYPE" 為 1 時] 使用者自訂 L2 距離 | `"L2"` | Number | `1` | Optional |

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

### Python 範例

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

## 12. `DESIGN/STEEL/KDS-41-30-2022/LENG` — Unbraced Length（無支撐長度 L, Lb）<a id="design-steel-kds-41-30-2022-leng"></a>

> **功能：** 設置各構件的無支撐長度（Ly, Lz）、側向無支撐長度（Lb）、扭轉無支撐長度（Lt）。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 無支撐長度 Ly | `"LY"` | Number | `0` | Optional |
| 3 | [General] 無支撐長度 Lz | `"LZ"` | Number | `0` | Optional |
| 4 | [General] 側向無支撐長度 | `"LB"` | Number | `0` | Optional |
| 5 | [General] 不考慮側向無支撐長度 | `"bNOTUSE"` | Boolean | `false` | Optional |
| 6 | [General] 扭轉無支撐長度 | `"LT"` | Number | `0` | Optional |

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

### Python 範例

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

## 13. `DESIGN/STEEL/KDS-41-30-2022/KFAC` — Effective Length Factor（有效長度係數 K）<a id="design-steel-kds-41-30-2022-kfac"></a>

> **功能：** 設置各構件的有效長度係數 Ky、Kz、Kt。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元 | `"Assign"` | Object | — | **Required** |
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

### Python 範例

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

## 14. `DESIGN/STEEL/KDS-41-30-2022/LTSR` — Limiting Slenderness Ratio（細長比限值）<a id="design-steel-kds-41-30-2022-ltsr"></a>

> **功能：** 設置各構件的受壓/受拉細長比限值。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 不檢核細長比 | `"bNOTCHECK"` | Boolean | `false` | Optional |
| 3 | [General] 受壓細長比限值 | `"COMP"` | Number | — | **Required** |
| 4 | [General] 受拉細長比限值 | `"TENS"` | Number | — | **Required** |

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

### Python 範例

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

## 15. `DESIGN/STEEL/KDS-41-30-2022/CMFT` — Equivalent Moment Correction Factor（等效彎矩修正係數 Cm）<a id="design-steel-kds-41-30-2022-cmft"></a>

> **功能：** 將各構件的等效彎矩修正係數 CMy、CMz 設置為自動計算或使用者值。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 自動計算 | `"OPT_AUTO"` | Boolean | `false` | Optional |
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

### Python 範例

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

## 16. `DESIGN/STEEL/KDS-41-30-2022/FMAG` — Moment Magnifier（彎矩放大係數 B1/Δb, B2/Δs）<a id="design-steel-kds-41-30-2022-fmag"></a>

> **功能：** 設置各構件的 1 階/2 階彎矩放大係數（B1y·B1z、B2y·B2z）。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] B1y - Delta by（一階彎矩 Y） | `"B1Y_DELTA_BY"` | Number | `1` | Optional |
| 3 | [General] B1z - Delta bz（一階彎矩 Z） | `"B1Z_DELTA_BZ"` | Number | `1` | Optional |
| 4 | [General] B2y - Delta sy（二階彎矩 Y） | `"B2Y_DELTA_SY"` | Number | `1` | Optional |
| 5 | [General] B2z - Delta sz（二階彎矩 Z） | `"B2Z_DELTA_SZ"` | Number | `1` | Optional |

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

### Python 範例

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

## 17. `DESIGN/STEEL/KDS-41-30-2022/CBFT` — Bending Coefficient（彎曲係數 Cb）<a id="design-steel-kds-41-30-2022-cbft"></a>

> **功能：** 將各構件的側向挫屈彎曲係數 Cb 設置為自動計算或使用者值。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 由程序自動計算 | `"AUTO_CAL"` | Boolean | `false` | Optional |
| 3 | [當 "AUTO_CAL" 為 false 時] 彎曲係數 (Cb) 值 | `"VALUE"` | Number | `1` | Optional |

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

### Python 範例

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

## 18. `DESIGN/STEEL/KDS-41-30-2022/MBTP` — Modify Member Type（修改構件類型）<a id="design-steel-kds-41-30-2022-mbtp"></a>

> **功能：** 更改單元的設計構件類型（Column/Beam/Brace）。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 構件類型 · 柱："COLUMN" · 梁："BEAM" · 支撐："BRACE" | `"TYPE"` | String (oneOf) | — | **Required** |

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

### Python 範例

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

## 19. `DESIGN/STEEL/KDS-41-30-2022/SLRS` — Seismic Load Resisting System by Member（各構件耐震體系）<a id="design-steel-kds-41-30-2022-slrs"></a>

> **功能：** 設置各構件的耐震框架類型（支撐框架/偏心支撐/挫屈約束支撐/特殊剪力牆）及檢核選項。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 耐震體系框架類型 · 特殊中心支撐框架："Special Concentrically Braced Frames" · 普通中心支撐框架："Ordinary Concentrically Braced Frames" · 偏心支撐框架："Eccentrically Braced Frames" · 挫屈約束支撐框架："Buckling Restrained Braced Frames" · 特殊鋼板剪力牆："Special Plate Shear Walls" | `"FRAME_TYPE"` | String (oneOf) | — | **Required** |
| 3 | [General] 檢核支撐細長比 / 檢核耗能梁段（不支援挫屈約束支撐框架和特殊鋼板剪力牆） | `"CHECK_OPTION"` | Boolean | `true` | Optional |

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

### Python 範例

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

## 20. `DESIGN/STEEL/KDS-41-30-2022/MLLR` — Modify Live Load Reduction Factor（修改活載重折減係數）<a id="design-steel-kds-41-30-2022-mllr"></a>

> **功能：** 逐個修改各構件的活載重折減係數（0.3~1.0）及適用分量（軸力/彎矩/剪力）。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 以 ID 字符串（例："1"）為鍵的物件，每個條目表示一個單元。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 折減係數 約束: · 取值範圍: >= 0.3, <= 1 | `"FACTOR"` | Number | `1` | Optional |
| 3 | [General] 適用分量 | `"COMPONENTS"` | Object | — | Optional |
| 3.1 | [General] 軸力 | `"AXIAL"` | Boolean | `false` | Optional |
| 3.2 | [General] 彎矩 | `"MOMENT"` | Boolean | `false` | Optional |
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

### Python 範例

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

## 21. `DESIGN/STEEL/KDS-41-30-2022/MEMB` — Member Assignment（設計構件指定）<a id="design-steel-kds-41-30-2022-memb"></a>

> **功能：** 將單元列表指定給設計構件 ID，並指定是否反轉局部方向。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 單元列表 | `"AELEM"` | Array[Integer] | — | **Required** |
| 3 | [General] 反轉局部方向 | `"bREVERSE"` | Boolean | `false` | Optional |

### Request / Response JSON

**PUT 請求本文**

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

### Python 範例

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

## 22. `DESIGN/STEEL/KDS-41-30-2022/SMODI` — Modify Steel Material（修改鋼材材料）<a id="design-steel-kds-41-30-2022-smodi"></a>

> **功能：** 按材料 ID 將鋼材材料修改為基于標准規範（KS22(S)）或使用者自訂（None）。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 鍵控物件（字典）。每個屬性名是材料 ID 字符串（例："1"）。 | `"Assign"` | Object | — | **Required** |
| 2 | [General] 規範 · None："None" · Standard："Standard" | `"CODE"` | String (oneOf) | — | **Required** |
| 3 | [當 "CODE" 為 Standard 時] 標准規範 · KS22(S)："KS22(S)" | `"STANDARD_CODE"` | String (oneOf) | — | **Required** |
| 4 | [當 "CODE" 為 Standard 時] 等級 · SS235: "SS235" · SS275: "SS275" · SS315: "SS315" · SS410: "SS410" · SS450: "SS450" · SS550: "SS550" · SM275: "SM275" · SM355: "SM355" · SM420: "SM420" · SM460: "SM460" · SM275TMC: "SM275TMC" · SM355TMC: "SM355TMC" · SM420TMC: "SM420TMC" · SM460TMC: "SM460TMC" · SMA275A: "SMA275A" · SMA275B: "SMA275B" · SMA275C: "SMA275C" · SMA355A: "SMA355A" · SMA355B: "SMA355B" · SMA355C: "SMA355C" · SMA460: "SMA460" · HSM500: "HSM500" · SN275A: "SN275A" · SN275B: "SN275B" · SN275C: "SN275C" · SN355: "SN355" · SN460: "SN460" · SHN275: "SHN275" · SHN355: "SHN355" · SHN420: "SHN420" · SHN460: "SHN460" · HSB380: "HSB380" · HSB460: "HSB460" · HSB690: "HSB690" · HSA650: "HSA650" · SGT275: "SGT275" · SGT355: "SGT355" · SGT410: "SGT410" · SGT450: "SGT450" · SGT550: "SGT550" · SRT275: "SRT275" · SRT355: "SRT355" · SRT410: "SRT410" · SRT450: "SRT450" · SRT550: "SRT550" · SNT275: "SNT275" · SNT355: "SNT355" · SNT460: "SNT460" · SHT410: "SHT410" · SHT460: "SHT460" · SNRT295E: "SNRT295E" · SNRT390E: "SNRT390E" · SNRT275A: "SNRT275A" · SNRT355A: "SNRT355A" · SSC275: "SSC275" · SWH275: "SWH275" · SWH355: "SWH355" · SWH420: "SWH420" · SWH460: "SWH460" · SF490: "SF490" · SF540: "SF540" · SDP1: "SDP1" · SDP2: "SDP2" · SDP3: "SDP3" · SWPC1: "SWPC1" · SWPD1: "SWPD1" · SWPC: "SWPC" · SWPD: "SWPD" | `"GRADE"` | String (oneOf) | — | **Required** |
| 5 | [當 "CODE" 為 None 時] 名稱 | `"NAME"` | String | — | **Required** |
| 6 | [當 "CODE" 為 None 時] 降伏強度 (Fy) | `"FY"` | Number | — | **Required** |
| 7 | [當 "CODE" 為 None 時] 彈性模量 (Es) [Code=None 時由使用者輸入 / Code=Standard 時自動填入] | `"ES"` | Number | — | **Required** |
| 8 | [當 "CODE" 為 None 時] 泊松比 (Ps) [Code=None 時由使用者輸入 / Code=Standard 時自動填入] | `"PS"` | Number | — | **Required** |
| 9 | [當 "CODE" 為 None 時] 抗拉強度 (Fu) [Code=None 時由使用者輸入 / Code=Standard 時自動填入] | `"FU"` | Number | — | **Required** |
| 10 | [當 "CODE" 為 Standard 時] 降伏強度 (Fy1) [Code=Standard 時自動填入] | `"FY1"` | Number | — | Optional |
| 11 | [當 "CODE" 為 Standard 時] 降伏強度 (Fy2) [Code=Standard 時自動填入] | `"FY2"` | Number | — | Optional |
| 12 | [當 "CODE" 為 Standard 時] 降伏強度 (Fy3) [Code=Standard 時自動填入] | `"FY3"` | Number | — | Optional |
| 13 | [當 "CODE" 為 Standard 時] 降伏強度 (Fy4) [Code=Standard 時自動填入] | `"FY4"` | Number | — | Optional |
| 14 | [當 "CODE" 為 Standard 時] 降伏強度 (Fy5) [Code=Standard 時自動填入] | `"FY5"` | Number | — | Optional |

### Request / Response JSON

**PUT 請求本文**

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

### Python 範例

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

## 23. `DESIGN/STEEL/KDS-41-30-2022/CODE-ANAL` — Steel Code Check Perform（執行鋼結構規範檢核）<a id="design-steel-kds-41-30-2022-code-anal"></a>

> **功能：** 對全部/按單元/按斷面的物件執行鋼結構規範檢核（設計計算）。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 執行設計計算 | `"Argument"` | Object | — | **Required** |
| 2 | [General] 執行物件 · 全部單元："ALL" · 按單元號："ELEMS" · 按斷面號："SECTIONS" | `"PERFORM_TYPE"` | String (oneOf) | `"ALL"` | Optional |
| 3 | 單元號 只能使用 ELEMS 或 SECTIONS 之一，不能同時使用。 | `"ELEMS"` | Object | — | Optional |
| 3.1 | 逐個指定 ID | `"KEYS"` | Array[Integer] | — | Optional |
| 3.2 | 指定 ID 範圍 | `"TO"` | String | — | Optional |
| 3.3 | 結構群組名稱 | `"STRUCTURE_GROUP_NAME"` | String | — | Optional |
| 4 | 斷面號 只能使用 ELEMS 或 SECTIONS 之一，不能同時使用。 | `"SECTIONS"` | Array[Integer] | — | Optional |

> `Argument` 必須**恰好只包含** `"ELEMS"` 或 `"SECTIONS"` 中的一個（oneOf），`ELEMS` 內部只使用 `KEYS`/`TO`/`STRUCTURE_GROUP_NAME` 中的一個。`PERFORM_TYPE="ALL"` 時無需指定物件，對全部執行。
>
> ⚠️ 2026-08-26 確認（article id `57389469766681`）：官方 JSON Schema 明確規定頂層 `Argument` 中必須始終有 `"ELEMS"` 或 `"SECTIONS"` 之一（`oneOf`），但官方 Request 範例為 `{"Argument": {"PERFORM_TYPE": "ALL"}}` 這樣二者都省略的形式（原文自身 Schema 與範例不一致）。考慮到範例反映實際行為，保留 `PERFORM_TYPE="ALL"` 時二者均可省略的描述。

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

### Python 範例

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

## 24. `DESIGN/STEEL/KDS-41-30-2022/CODE-TABLE` — Steel Code Check Table（鋼結構規範檢核表）<a id="design-steel-kds-41-30-2022-code-table"></a>

> **功能：** 以表格（按構件 MEMB / 按斷面 PROP）形式返回鋼結構規範檢核結果。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 鍵控物件映射，每個鍵是字符串標識符。 | `"Argument"` | Object | — | **Required** |
| 2 | [General] 表格類型 · MEMB："MEMB" · PROP："PROP" | `"TABLE_TYPE"` | String (enum) | — | **Required** |
| 3 | [oneOf 從以下鍵中恰好選擇一個："ELEMS" 或 "SECTIONS"。] 單元號 只能使用 ELEMS 或 SECTIONS 之一，不能同時使用。 | `"ELEMS"` | Object | — | Optional |
| 4 | [oneOf 從以下鍵中恰好選擇一個："ELEMS" 或 "SECTIONS"。] 斷面號 只能使用 ELEMS 或 SECTIONS 之一，不能同時使用。 | `"SECTIONS"` | Array[Integer] | — | Optional |
| 5 | 主排序選項 · SECT："0" · MEMB："1" | `"PRI_SORT"` | Integer (oneOf) | `1` | Optional |
| 6 | 結果查看選項 · 全部："0" · OK："1" · NG："2" | `"RESULT"` | Integer (oneOf) | `0` | Optional |
| 7 | 查看 RatPc > 0.4 | `"VIEW_RATPC"` | Boolean | `false` | Optional |
| 8 | 表格名稱 回應中輸出的表格標題 | `"TABLE_NAME"` | String | `""` | Optional |
| 9 | 導出路徑 選填：將結果保存到檔案路徑 | `"EXPORT_PATH"` | String | — | Optional |
| 10 | 單位設置 | `"UNIT"` | Object | System | Optional |
| 10.1 | 力單位 | `"FORCE"` | String | — | Optional |
| 10.2 | 長度/距離單位 | `"DIST"` | String | — | Optional |
| 10.3 | 熱量單位 | `"HEAT"` | String | — | Optional |
| 10.4 | 溫度單位 | `"TEMP"` | String | — | Optional |
| 11 | 數字格式 | `"STYLES"` | Object | System | Optional |
| 11.1 | 數字格式 · Default："Default" · Fixed："Fixed" · Scientific："Scientific" · General："General" | `"FORMAT"` | String (enum) | — | Optional |
| 11.2 | 小數位數 約束: · 取值範圍: >= 0, <= 15 | `"PLACE"` | Integer | — | Optional |
| 12 | 分量 · 強度檢核結果："CHK" · 構件號："MEMB" · 最大組合相互作用比："COM" · 斷面號："SECT" · 剪應力比："SHR" · 斷面名稱："Section" · 材料名稱："Material" · 降伏強度："Fy" · 控制載重組合號："LCB" · 構件長度："Len" · 側向支撐長度："Lb" · 無支撐長度："Ly" · 無支撐長度："Lz" · 彎曲係數："Cb" · 有效長度係數："Ky" · 有效長度係數："Kz" · 彎矩放大係數 B1："B1y" · 彎矩放大係數 B1："B1z" · 彎矩放大係數 B2："B2y" · 彎矩放大係數 B2："B2z" · 軸向強度比："RatPc" · 所需軸向強度："Pu" · 設計軸向強度："pPn" · 所需受彎強度："Muy" · 設計受彎強度 φMny："pMny" · 所需受彎強度："Muz" · 設計受彎強度 φMnz："pMnz" · 所需受剪強度："Vuy" · 設計受剪強度 φVny："pVny" · 所需受剪強度："Vuz" · 設計受剪強度 φVnz："pVnz" · 所需受扭強度："Tu" · 設計受扭強度："pTn" · 正常使用撓度："Def" · 允許撓度："Defa" | `"COMPONENTS"` | Array[String] | — | Optional |

> **`COMPONENTS` 主要分量：** `CHK`（檢核結果）、`MEMB`（構件號）、`COM`（最大組合相互作用比）、`SECT`（斷面號）、`SHR`（剪應力比）、`Section`（斷面名稱）、`Material`（材料名稱）、`Fy`（降伏強度）、`LCB`（控制載重組合）、`Len`（構件長度）、`Lb`（側向支撐長度）、`Ly`/`Lz`（無支撐長度）、`Cb`（彎曲係數）、`Ky`/`Kz`（有效長度係數）、`B1y`/`B1z`/`B2y`/`B2z`（彎矩放大係數）、`RatPc`（軸向強度比）、`Pu`/`pPn`（所需/設計軸向強度）、`Muy`/`pMny`·`Muz`/`pMnz`（所需/設計受彎強度）、`Vuy`/`pVny`·`Vuz`/`pVnz`（所需/設計受剪強度）、`Tu`/`pTn`（所需/設計受扭強度）、`Def`/`Defa`（撓度/允許撓度）。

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

### Python 範例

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

## 25. `DESIGN/STEEL/KDS-41-30-2022/CODE-REPORT` — Steel Code Check Report（鋼結構規範檢核報告）<a id="design-steel-kds-41-30-2022-code-report"></a>

> **功能：** 將鋼結構規範檢核報告以 Graphic(JPG)/Detail(DOC)/Summary(TXT) 格式輸出到檔案。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 鍵控物件映射，每個鍵是字符串標識符。 | `"Argument"` | Object | — | **Required** |
| 2 | [General] 表格類型 · MEMB："MEMB" · PROP："PROP" | `"REPORT_TYPE"` | String (enum) | — | **Required** |
| 3 | [General] 報告模式 · Graphic（JPG 圖像）："Graphic" · Detail（DOC 文檔）："Detail" · Summary（TXT 文本）："Summary" | `"CURRENT_MODE"` | String (oneOf) | — | **Required** |
| 4 | [oneOf 從以下鍵中恰好選擇一個："ELEMS" 或 "SECTIONS"。] 單元號 只能使用 ELEMS 或 SECTIONS 之一，不能同時使用。 | `"ELEMS"` | Object | — | Optional |
| 5 | [oneOf 從以下鍵中恰好選擇一個："ELEMS" 或 "SECTIONS"。] 斷面號 只能使用 ELEMS 或 SECTIONS 之一，不能同時使用。 | `"SECTIONS"` | Array[Integer] | — | Optional |
| 6 | 導出路徑 例：C:\MIDAS\Report\ | `"EXPORT_PATH"` | String | — | **Required** |
| 7 | 輸出檔案名 | `"OUTPUT_NAME"` | String | — | **Required** |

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

### Python 範例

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

## 26. `DESIGN/STEEL/KDS-41-30-2022/DREULT` — Steel Design Result（鋼結構設計結果圖像）<a id="design-steel-kds-41-30-2022-dreult"></a>

> **功能：** 在畫面上顯示鋼結構設計結果，並截取·保存為圖像（JPG）。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | [根物件] 根參數物件 | `"Argument"` | Object | — | **Required** |
| 2 | [General] 圖像檔案保存路徑及檔案名 例：C:\MIDAS\Images\result.jpg | `"EXPORT_PATH"` | String | — | **Required** |
| 3 | [General] Smart Report 圖像名稱 | `"FIGURE_NAME"` | String | — | Optional |
| 4 | [General] 隱藏選項 | `"SET_HIDDEN"` | Boolean | `false` | Optional |
| 5 | [General] 啟用 *) | `"ACTIVE"` | Object | — | Optional |
| 6 | [General] 圖像寬度像素尺寸 約束: · 取值範圍: >= 100, <= 10000 | `"WIDTH"` | Integer | `1000` | Optional |
| 7 | [General] 圖像高度像素尺寸 約束: · 取值範圍: >= 100, <= 10000 | `"HEIGHT"` | Integer | `1000` | Optional |
| 8 | [General] 施工階段名稱 | `"STAGE_NAME"` | String | — | Optional |
| 9 | [General] 角度 | `"ANGLE"` | Object | — | Optional |
| 9.1 | [General] 水平 | `"HORIZONTAL"` | Number | `0` | Optional |
| 9.2 | [General] 豎直 | `"VERTICAL"` | Number | `0` | Optional |
| 10 | [General] 顯示設置 *) | `"DISPLAY"` | Object | — | Optional |
| 11 | [General] 透視 | `"PERSPECTIVE"` | Boolean | `false` | Optional |
| 12 | [General] 縮放級别 約束: · 取值範圍: >= 25, <= 200 | `"ZOOM_LEVEL"` | Number | `100` | Optional |
| 13 | [General] 背景顏色（上部） | `"BGCOLOR_TOP"` | Object | — | Optional |
| 14 | [General] 結果圖形 | `"RESULT_GRAPHIC"` | Object | — | **Required** |
| 14.1 | [General] 目前模式 · 鋼結構設計："INFLL_DESIGN_STEEL" | `"CURRENT_MODE"` | String (oneOf) | — | **Required** |
| 14.2 | [General] 載重狀況/組合 | `"LOAD_CASE_COMB"` | Object | — | **Required** |
| 14.2.1 | [General] 載重狀況類型 · 鋼結構設計載重組合："CBS" | `"TYPE"` | String (oneOf) | — | **Required** |
| 14.2.2 | [General] 載重名稱 | `"NAME"` | String | — | **Required** |
| 14.3 | [General] 按分量的比率 · Axial："Axial" · Shear-y："Shear-y" · Shear-z："Shear-z" · Bend-y："Bend-y" · Bend-z："Bend-z" · Combined："Combined" | `"COMPONENTS"` | Object | — | Optional |
| 14.4 | [General] 顯示類型 *) | `"TYPE_OF_DISPLAY"` | Object | — | Optional |
| 14.4.1 | [General] 等值線 | `"CONTOUR"` | Object | — | Optional |
| 14.4.2 | [General] 數值 | `"VALUES"` | Object | — | Optional |
| 14.4.3 | [General] 圖例 | `"LEGEND"` | Object | — | Optional |
| 14.4.4 | [當 "COMP" 為 Combined 時] 規範檢核比 | `"CODE_CHECKING_RATIO"` | Object | — | Optional |

> `RESULT_GRAPHIC` 下級除上表外，Schema 中還定義了詳細的嵌套字段（各顏色/數值/圖例選項的預設值·範圍請參見上面的 **JSON Schema** 塊）。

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

### Python 範例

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
**OM 原文補充字段 — Steel Design Result ([56823620531865](https://support.midasuser.com/hc/en-us/articles/56823620531865))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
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

## 27. `DESIGN/STEEL/KDS-41-30-2022/TABLE` — Steel Member Design Forces（鋼構件設計內力）<a id="design-steel-kds-41-30-2022-table"></a>

> **功能：** 返回鋼結構設計內力表（STEELMEMBERDESIGNFORCES）或保存為檔案。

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

### 參數

| No. | 說明 | Key | 類型 | 預設值 | 必填 |
|-----|------|-----|------|--------|------|
| 1 | Argument 包裝 | `"Argument"` | Object | — | **Required** |
| 2 | 表格名稱 · 回應表格標題 | `"TABLE_NAME"` | String | `""` | Optional |
| 3 | 結果表格類型 · "STEELMEMBERDESIGNFORCES" | `"TABLE_TYPE"` | String (enum) | — | **Required** |
| 4 | 結果表格保存路徑 | `"EXPORT_PATH"` | String | — | Optional |
| 5 | 回應單位設置 | `"UNIT"` | Object | `"System"` | Optional |
| 6 | 回應數字格式 | `"STYLES"` | Object | `"System"` | Optional |
| 7 | 結果表格成分 | `"COMPONENTS"` | Array[String] | — | Optional |
| 8 | 節點/單元號輸入 · 三種方式只能選用一種 | `"NODE_ELEMS"` | Object | — | Optional |
| 9 | 單元位置編號 · "Part I" · "Part 1/4" · "Part 2/4" · "Part 3/4" · "Part J" | `"PARTS"` | Array[String] | `["All"]` | Optional |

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

### Python 範例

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

## 28. `DESIGN/STEEL/KDS-41-30-2022/OCHECK` — Steel Optimal Design（鋼結構優化設計）<a id="design-steel-kds-41-30-2022-ocheck"></a>

> **功能：** 對指定的斷面號，從候選斷面 DB 中選出滿足組合應力比目標的最優斷面。
>
> **Source**: [Steel Optimal Design ↗](https://support.midasuser.com/hc/en-us/articles/57389695353241)（2026-11-26 文檔化）
>
> ⚠️ 官方文章中**沒有請求·回應範例，只有 JSON Schema 和 Specifications 表**。下面的請求範例是依據 Schema 構造的。若將 `OUTPUT.MODEL_UPDATE` 設為 `true` 發送，模型將被修改。

### Input URI

```
{base url}/DESIGN/STEEL/KDS-41-30-2022/OCHECK
```

### Active Methods

`POST`

### 參數（`"Argument"` 物件）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 斷面列表及設計准則（僅 POST 輸入） | `"SECT_LIST"` | Array[Object] | - | **Required** |
| 1.1 | └ 斷面號（必須輸入編號，而非名稱） | `"SECT_NO"` | Integer | - | **Required** |
| 1.2 | └ 組合應力比的目標限值 | `"ALLOW"` | Number | `1` | Optional |
| 1.3 | └ SectDB · BUILT（焊接斷面）："BUILT" · KS21（韓國標准軋製斷面）："KS21" · USER（使用者自訂斷面）："USER" | `"SECT_DB"` | String | - | **Required** |
| 1.4 | └ 形狀 · L 形角鋼："L" · C 形槽鋼："C" · H 形："H" · T 形："T" · 箱形管："B" · 鋼管："P" · 圓鋼："SR" · 方鋼："SB" · 組合 L："2L" · 組合 C："2C" | `"SHAPE"` | String | - | Optional |
| 1.5 | └ D1，預設值基于 DB 斷面中定義的預設尺寸。 | `"D1"` | Number | - | Optional |
| 1.6 | └ D2，預設值基于 DB 斷面中定義的預設尺寸。 | `"D2"` | Number | - | Optional |
| 1.7 | └ D3，預設值基于 DB 斷面中定義的預設尺寸。 | `"D3"` | Number | - | Optional |
| 1.8 | └ D4，預設值基于 DB 斷面中定義的預設尺寸。 | `"D4"` | Number | - | Optional |
| 1.9 | └ D5，預設值基于 DB 斷面中定義的預設尺寸。 | `"D5"` | Number | - | Optional |
| 1.10 | └ D6，預設值基于 DB 斷面中定義的預設尺寸。 | `"D6"` | Number | - | Optional |
| 2 | 分析選項 | `"ANALYSIS_OPT"` | Object | - | Optional |
| 2.1 | └ 分析次數（0=僅選擇，最大 10） 約束: · 取值範圍: >= 0, <= 10 | `"ANAL_TIME"` | Integer | `1` | Optional |
| 3 | 柱設計 | `"COLUMN_DESIGN"` | Object | - | Optional |
| 3.1 | └ 施加的內力和彎矩 · 軸力和彎矩："0" · 僅軸力："1" | `"APPLIED_FORCES"` | Integer | `0` | Optional |
| 3.2 | └ 組合柱拼接連接方式 · Internal Const（內側固定，向外擴展）："0" · External Const（外側固定，向內調整）："1" | `"JOINT_METHOD"` | Integer | `1` | Optional |
| 4 | 輸出選項 | `"OUTPUT"` | Object | - | Optional |
| 4.1 | └ 優化設計（最大比） | `"GRAPH_MAX_RATIO"` | Boolean | `false` | Optional |
| 4.2 | └ 優化設計（平均比） | `"GRAPH_AVG_RATIO"` | Boolean | `false` | Optional |
| 4.3 | └ 優化設計（重量） | `"GRAPH_WEIGHT"` | Boolean | `false` | Optional |
| 4.4 | └ 優化設計（重量和） | `"GRAPH_WEIGHT_SUM"` | Boolean | `false` | Optional |
| 4.5 | └ 優化設計（重量比） | `"GRAPH_WEIGHT_RATIO"` | Boolean | `false` | Optional |
| 4.6 | └ 文本報告 | `"TEXT_REPORT"` | Boolean | `false` | Optional |
| 4.7 | └ 更新模型 | `"MODEL_UPDATE"` | Boolean | `false` | Optional |
| 4.8 | └ 導出路徑（檔案夾或前綴） 例：C:\MIDAS\Report\optimal_design | `"EXPORT_PATH"` | String | - | Optional |
| 5 | 板厚資料（僅當 SectDB=BUILT 時） | `"PLATE_THICKNESS"` | Array[Number] | - | Optional |
| 6 | [當 "SECT_DB" 為 USER 時] 使用者自訂斷面 DB（僅當 SectDB=USER 時） | `"USER_DEFINED_SECT"` | Array[Object] | - | **Required** |
| 6.1 | └ 編號 | `"NO"` | Integer | - | **Required** |
| 6.2 | └ 形狀 | `"SHAPE"` | String | - | **Required** |
| 6.3 | └ D1 | `"D1"` | Number | `0` | Optional |
| 6.4 | └ D2 | `"D2"` | Number | `0` | Optional |
| 6.5 | └ D3 | `"D3"` | Number | `0` | Optional |
| 6.6 | └ D4 | `"D4"` | Number | `0` | Optional |
| 6.7 | └ D5 | `"D5"` | Number | `0` | Optional |
| 6.8 | └ D6 | `"D6"` | Number | `0` | Optional |

### Request / Response JSON

**POST Request Body**（依據 Schema 構造）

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

> 官方文章中未記載回應結構。

### Python 範例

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

下面的範例將鋼結構設計的典型流程串聯為一體：**設計規範選項（DCO, PUT）→ 無支撐長度（LENG, POST）→ 設計構件指定（MEMB, PUT）→ 執行規範檢核（CODE-ANAL）→ 查詢結果表（CODE-TABLE / TABLE）**。包含處理通用 base 前綴的可複用輔助函數。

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
