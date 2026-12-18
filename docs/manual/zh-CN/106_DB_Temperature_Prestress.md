# 106. DB – Temperature / Prestress（温度 / 预应力）

> **非官方参考译文**，原文为 [106_DB_Temperature_Prestress.md](../106_DB_Temperature_Prestress.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

> **适用产品：** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:** `https://moa-engineers.midasit.com:443/gen`  
> **认证：** 所有请求都必须带 `MAPI-Key: <key>` 请求头  
> **出处：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

---

## 目录<a id="contents"></a>

| No. | Endpoint | 功能 |
|-----|----------|------|
| 1 | [/db/ETMP](#db-etmp) | Element Temperature（单元温度） |
| 2 | [/db/GTMP](#db-gtmp) | 温度梯度 |
| 3 | [/db/BTMP](#db-btmp) | Beam Section Temperature（梁截面温度） |
| 4 | [/db/STMP](#db-stmp) | System Temperature（系统温度） |
| 5 | [/db/NTMP](#db-ntmp) | Nodal Temperature（节点温度） |
| 6 | [/db/TDNT](#db-tdnt) | Tendon Property（钢束特性） |
| 7 | [/db/TDNA](#db-tdna) | Tendon Profile（钢束线形） |
| 8 | [/db/TDCS](#db-tdcs) | Tendon Location for Composite Section（组合截面钢束位置） |
| 9 | [/db/TDPL](#db-tdpl) | Tendon Prestress（钢束预应力） |
| 10 | [/db/PRST](#db-prst) | Prestress Beam Loads（预应力梁荷载） |
| 11 | [/db/PTNS](#db-ptns) | Pretension Loads（预张力荷载） |
| 12 | [/db/EXLD](#db-exld) | External Type Load Case for Pretension（预张力外部类型荷载工况） |

---

## 通用 Python 辅助函数<a id="python-helpers"></a>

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

## 1. /db/ETMP — Element Temperature（单元温度）<a id="db-etmp"></a>

> 对单元（Element）施加均匀温度荷载。键（key）为**单元编号**，可通过 `ITEMS` 数组同时输入多个荷载工况。

**Input URI:** `{base url}/db/ETMP`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 单元温度 · 以对象形式输入数据 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 温度 | `"TEMP"` | Number | - | Required |

### Python 示例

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

## 2. /db/GTMP — Temperature Gradient（温度梯度）<a id="db-gtmp"></a>

> 对梁（Beam）或板（Plate）单元施加温度梯度荷载。梁单元可同时指定 z 方向和 y 方向梯度。

**Input URI:** `{base url}/db/GTMP`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

**Beam 类型示例：**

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

**Plate 类型示例：**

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 温度梯度 · 以对象形式输入数据 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 单元类型 · 梁: `1` · 板: `2` | `"TYPE"` | Integer | - | Required |
| (5) | T2z - T1z | `"TZ"` | Number | - | **Required** |
| (6) | 使用截面 Hz | `"USE_HZ"` | Boolean | `false` | Optional |
| (7) | Hz 值 | `"HZ"` | Number | - | Optional |
| (8) | [单元类型 "TYPE" 为 1 (Beam) 时] T2y-T1y | `"TY"` | Number | - | **Required** |
| (9) | [单元类型 "TYPE" 为 1 (Beam) 时] 使用截面 Hy | `"USE_HY"` | Boolean | `false` | Optional |
| (10) | [单元类型 "TYPE" 为 1 (Beam) 时] Hy 值 | `"HY"` | Number | - | Optional |

### Python 示例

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

## 3. /db/BTMP — Beam Section Temperature（梁截面温度）<a id="db-btmp"></a>

> 按分段定义梁截面的温度分布。支持一般截面（General）和 PSC/组合截面（PSC/Composite）两种模式。

**Input URI:** `{base url}/db/BTMP`  
**Active Methods:** `POST, GET, PUT, DELETE`

> ⚠️ 仅限 MIDAS Civil NX 的功能

### 请求体结构

**General – 自动引用截面材料（Elements）：**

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

**General – 直接输入材料（User Input）：**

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

**PSC/Composite – 自动引用截面材料（Elements）：**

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 梁截面温度 · 以对象形式输入数据 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 方向 · 局部 y: `"LY"` · 局部 z: `"LZ"` | `"DIR"` | String | `"LZ"` | Optional |
| (5) | 参考位置 · 形心: "Centroid" · +端 (顶): "Top" · -端 (底): "Bot" | `"REF"` | String | `"Centroid"` | Optional |
| (6) | 截面温度数量 ("vSECTTMP") | `"NUM"` | Integer | - | **Required** |
| (7) | 截面类型 · 一般: false · PSC / 组合: true | `"bPSC"` | Boolean | `false` | Optional |
| (8) | 截面温度列表 | `"vSECTTMP"` | Array \[Object\] | - | Required |
| i | 材料类型 · 单元: `"ELEMENT"` · 输入: `"INPUT"` | `"TYPE"` | String | `"ELEMENT"` | Optional |
| ii | B 值 | `"VAL_B"` | Number | 0 | Optional |
| iii | H1 值 | `"VAL_H1"` | Number | - | Optional |
| iv | H2 值 | `"VAL_H2"` | Number | - | Optional |
| v | T1 值 | `"VAL_T1"` | Number | 0 | Optional |
| vi | T2 值 | `"VAL_T2"` | Number | 0 | Optional |
| vii | [材料类型 "TYPE" 为 "INPUT" 时] 弹性模量 | `"ELAST"` | Number | - | Optional |
| viii | [材料类型 "TYPE" 为 "INPUT" 时] 热膨胀系数 | `"THERMAL"` | Number | - | Optional |
| ix | 参考（`bPSC` = true）· 顶: `0` · 底: `1` | `"REF"` | Integer | 0 | Optional |
| x | [截面类型 "bPSC" 为 True (PSC/组合) 时] B 类型 · 截面: 0 · 值: 1 | `"OPT_B"` | Integer | 1 | Optional |
| xi | [截面类型 "bPSC" 为 True (PSC/组合) 时] H1 类型 · Z1: 0 · Z2: 1 · Z3: 2 · 值: 3 | `"OPT_H1"` | Integer | 3 | Optional |
| xii | [截面类型 "bPSC" 为 True (PSC/组合) 时] H2 类型 · Z1: 0 · Z2: 1 · Z3: 2 · 值: 3 | `"OPT_H2"` | Integer | 3 | Optional |

### Python 示例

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

## 4. /db/STMP — System Temperature（系统温度）<a id="db-stmp"></a>

> 对整个结构（系统）施加均匀温度变化。键（key）为**序号**，在一个项中直接填写荷载工况和温度值。

**Input URI:** `{base url}/db/STMP`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| 2 | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| 3 | System Temperature（系统温度） | `"TEMPER"` | Number | 0 | Optional |

### Python 示例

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

## 5. /db/NTMP — Nodal Temperature（节点温度）<a id="db-ntmp"></a>

> 直接对节点（Node）施加温度荷载。键（key）为**节点编号**，可通过 `ITEMS` 数组同时输入多个荷载工况。

**Input URI:** `{base url}/db/NTMP`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 节点温度 · 以对象形式输入数据 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 温度 | `"TEMPER"` | Number | - | Required |

### Python 示例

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

## 6. /db/TDNT — Tendon Property（钢束特性）<a id="db-tdnt"></a>

> 定义钢束的特性（材料编号、截面积、松弛特性、摩擦系数等）。可用参数随钢束类型（INTERNAL/EXTERNAL）和张拉方式（PRE/POST）而不同。

**Input URI:** `{base url}/db/TDNT`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

**Magura 松弛系数示例（内部/外部）：**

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 钢束名称 | `"NAME"` | String | - | Required |
| 2 | 钢束类型 · 内部: `"INTERNAL"` · 外部: `"EXTERNAL"` | `"TYPE"` | String | `"EXTERNAL"` | Optional |
| 3 | 张拉类型 · 后张: "POST" · 先张: "PRE" · 外部: 不使用 | `"LT"` | String | `"PRE"` | Optional |
| 4 | 钢束材料编号 | `"MATL"` | Integer | - | Required |
| 5 | 钢束总面积 | `"AREA"` | Number | - | Required |
| 6 | 直径 · 后张: 管道直径 · 先张: 钢绞线直径 · 外部: 不使用 | `"D_AREA"` | Number | - | **Required** |
| 7 | 锚固滑移 - 起点 · 后张/外部: 使用 · 先张: 不使用 | `"ASB"` | Number | 0 | Optional |
| 8 | 锚固滑移 - 终点 · 后张/外部: 使用 · 先张: 不使用 | `"ASE"` | Number | 0 | Optional |
| 9 | 粘结类型 · 后张: 使用 · 先张/外部: 不使用 | `"bBONDED"` | Boolean | `false` | Optional |
| 10 | 外部索弯矩放大系数 · 外部: 使用 · 先张/后张: 不使用 | `"ALPHA"` | Number | 0 | Optional |
| 11 | 松弛系数 – 规范 ¹⁾ | `"RM"` | Integer | - | Required |
| 12 | 松弛系数 – 系数 ¹⁾ | `"RV"` | Integer | - | Required |
| 13 | 极限强度 | `"US"` | Number | 0 | Optional |
| 14 | 屈服强度 | `"YS"` | Number | 0 | Optional |
| 15 | 曲率摩擦系数 · 后张/外部: 使用 · 先张: 不使用 | `"FF"` | Number | 0 | Optional |
| 16 | 摆动摩擦系数 · 后张: 使用 · 先张/外部: 不使用 | `"WF"` | Number | 0 | Optional |
| 16 | [CEB-FIP 1978, 1990, 2010, European] 摆动类型 · 摆动分数系数: 0 · 非预期角位移: 1 | `"W_TYPE"` | Integer | 0 | Optional |
| 17 | 摆动分数系数（`W_TYPE`=0） | `"WF"` | Number | 0 | Optional |
| 17 | [CEB-FIP 1978, 1990, 2010, European] 非预期角位移 · "W_TYPE": 1 · 后张/外部: 使用 · 先张: 不使用 | `"W_ANGLE"` | Number | 0 | Optional |
| 18 | [CEB-FIP 1978, 1990, 2010, European] 松弛系数等级 ¹⁾ · 仅适用于 CEB-FIP 2010 | `"TDMFK"` | Integer | 1 | Optional |
| — | [TB05, TB10092-17, Q/CR 9300-18; AS 5100.5-2017; JTJ023-85; JTG18/JTG04] 松弛系数 - 系数 (ξ) | `"FT"` | Number | - | Required |
| — | [TB05, TB10092-17, Q/CR 9300-18] 低松弛 | `"LR"` | Boolean | `false` | Optional |
| — | [TB05, TB10092-17, Q/CR 9300-18; JTG18/JTG04] 超张拉折减系数的应用 | `"bOSRF"` | Boolean | `false` | Optional |
| — | [TB05, TB10092-17, Q/CR 9300-18; JTJ023-85; JTG18/JTG04] 强度标准值 (fpk) | `"FPK"` | Number | - | Required |
| — | [用户定义] 松弛函数名称 | `"TDMFNAME"` | String | - | **Required** |

> ⚠️ 官方 Specifications 表将 `TYPE` 的 Internal 值写作 `"INTERAL"`，但同一篇文章中的请求示例全部为 `"INTERNAL"`。此处遵循示例。

> ¹⁾ **松弛系数规范（RM）及参数（RV/FT/TDMFK）表**

| Standard | RM | RV | FT | TDMFK |
|----------|----|----|-----|-------|
| Magura | `0` | `10` or `45` | - | - |
| IRC:18-2000 | `4` | Normal:`1` / Row:`2` | - | - |
| KSCE LSD15 | `6` | Ordinary:`1` / Low:`2` / Hot-rolled:`3` | - | - |
| IRC:112-2011 | `7` | Normal:`1` / Row:`2` | - | - |
| CEB-FIP 1978 | `1` | Number | - | - |
| 欧洲 | `5` | Ordinary:`1` / Low:`2` / Hot-rolled:`3` | - | - |
| CEB-FIP 1990 | `8` | Number | - | - |
| CEB-FIP 2010 | `9` | Number | - | Class1-Slow:`1` / Class2-Mean:`2` / Class3-Rapid:`3` |
| TB05 | `3` | - | Number | - |
| TB10092-17 | `10` | - | Number | - |
| Q/CR 9300-18 | `12` | - | Number | - |
| AS 5100.5-2017 | `11` | - | Number | - |
| JTJ023-85 | `13` | - | Number | - |
| JTG18/JTG04 | `2` | - | `1` or `0.3` | - |
| 用户定义 | `100` | - | - | - |

### Python 示例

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
**OM 原文新增字段 — Tendon Property ([35954451663513](https://support.midasuser.com/hc/en-us/articles/35954451663513))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅存在于 Schema·请求示例中的 Key（可能包含原文笔误）：`bRELAX`

<!-- /om-fields -->


---

## 7. /db/TDNA — Tendon Profile（钢束线形）<a id="db-tdna"></a>

> 定义钢束的布置路径（线形）。输入结构随 2D/3D 以及 Spline/Round 组合、参考轴类型（Element/Straight/Curve）而不同。

**Input URI:** `{base url}/db/TDNA`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

官方请求示例共 8 种，此处为其中 4 种（其余 2D/3D Round、2D Spline Straight·Curve 请参见官方文章）。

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

### 参数

> **2026-11-30 官方修订：** 随着 CIVIL NX HYPER-S 新增对 Plate 钢束（`TDN_TYPE` = `"PLATE"`，`SHAPE` = `"NODE"`）的支持，Specifications 表被重写。下表直接照录官方表，条件行（**When …**）也是官方写法。此前版本中注释为原文错误的 `RADIUS` 类型、CURVE 块中缺少的 `bPJ`、编号重复、`OPT` 类型·默认值，均已在本次修订中更正，相应注释已清理。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 键值对象（字典）。每个属性名都是 ID 字符串（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 钢束名称 | `"NAME"` | string | - | **Required** |
| 2 | Tendon Group Key | `"TDN_GRUP"` | integer | 0 | Optional |
| 3 | Tendon Property Key | `"TDN_PROP"` | integer | - | **Required** |
| 4 | 钢束类型 · 梁: "BEAM" · 板/虚拟梁: "PLATE" WHEN Product = CIVIL NX HYPER-S | `"TDN_TYPE"` | string (enum) | "BEAM" | Optional |
| 5 | Assigned Elements WHEN TDN_TYPE = "BEAM" | `"ELEM"` | array [integer] | - | Conditional |
|  | **When TDN_TYPE = "PLATE"** |  |  |  |  |
| 6 | 结构组 | `"STRT_GRUP"` | string | "All" | Optional |
| 7 | 节点范围: 2 个或更多不同节点 | `"NODE"` | array [integer] | - | Conditional |
| 8 | 顺序参考 · X 向: "X" · Y 向: "Y" | `"ORDER"` | string (enum) | "X" | Optional |
| 9 | 输入类型 · 2D: "2D" · 3D: "3D" | `"INPUT"` | string (enum) | - | **Required** |
| 10 | 曲线类型 · Spline: "SPLINE" · Round: "ROUND" | `"CURVE"` | string (enum) | - | **Required** |
|  | **When CURVE = "SPLINE"** |  |  |  |  |
| 11 | 钢束直线段长度 - 起点 | `"BELENG"` | number | 0.0 | Optional |
| 12 | 钢束直线段长度 - 终点 | `"ELENG"` | number | 0.0 | Optional |
| 13 | 典型钢束 | `"bTP"` | boolean | false | Optional |
| 14 | 钢束数量 WHEN bTP = true | `"CNT"` | number | - | Optional |
| 15 | 传递长度选项 · 用户定义长度: "USER" · 自动计算: "AUTO1" WHEN Tendon Property Type is not Internal (Pre-Tension) · 自动计算: "AUTO2" WHEN Tendon Property Type = Internal (Pre-Tension) | `"LENG_OPT"` | string (enum) | - | **Required** |
|  | **When LENG_OPT = "USER"** |  |  |  |  |
| 16 | 传递长度 - 起点 | `"BLEN"` | number | 0.0 | Optional |
| 17 | 传递长度 - 终点 | `"ELEN"` | number | 0.0 | Optional |
|  | **When TDN_TYPE = "BEAM" & Tendon Property Type = Internal (Pre-Tension)** |  |  |  |  |
| 18 | 脱粘长度 - 起点 | `"DeBondBLEN"` | number | 0.0 | Optional |
| 19 | 脱粘长度 - 终点 | `"DeBondELEN"` | number | 0.0 | Optional |
| 20 | 参考轴 · 直线类型: "STRAIGHT" · 曲线类型: "CURVE" · 单元类型: "ELEMENT" WHEN TDN_TYPE = "BEAM" · 节点类型: "NODE" WHEN TDN_TYPE = "PLATE" | `"SHAPE"` | string (enum) | - | **Required** |
|  | **When INPUT = "2D" & CURVE = "SPLINE"** |  |  |  |  |
| 21 | x-y 平面内的线形 | `"PROFY"` | array [object] | - | Conditional |
| (1) | └ 坐标 | `"PT"` | array [number] | - | **Required** |
| (2) | └ 固定选项 | `"bFIX"` | boolean | false | Optional |
| (3) | └ 半径 (角度) | `"R"` | number | 0.0 | Optional |
| 22 | x-z 平面内的线形 | `"PROFZ"` | array [object] | - | Conditional |
| (1) | └ 坐标 | `"PT"` | array [number] | - | **Required** |
| (2) | └ 固定选项 | `"bFIX"` | boolean | false | Optional |
| (3) | └ 半径 (角度) | `"R"` | number | 0.0 | Optional |
| (4) | └ BOT 选项 WHEN SHAPE = "ELEMENT" | `"bBOTZ"` | boolean | false | Optional |
|  | **When INPUT = "2D" & CURVE = "ROUND"** |  |  |  |  |
| 23 | x-y 平面内的线形 | `"PROFY"` | array [object] | - | Conditional |
| (1) | └ 坐标 | `"PT"` | array [number] | - | **Required** |
| (2) | └ 半径 (长度) | `"RADIUS"` | number | 0.0 | Optional |
| (3) | └ 附加选项 · "NONE" · "LEFT" · "RIGHT" | `"OPT"` | string (enum) | "NONE" | Optional |
|  | **When OPT = "LEFT"** |  |  |  |  |
| (4) | └ 角度 | `"ANGLE"` | number | 0.0 | Optional |
| (5) | └ 高度 | `"HEIGHT"` | number | 0.0 | Optional |
| (6) | └ RADIUS2 | `"RADIUS2"` | number | 0.0 | Optional |
|  | **When OPT = "RIGHT"** |  |  |  |  |
| (7) | └ 角度 | `"ANGLE"` | number | 0.0 | Optional |
| (8) | └ 高度 | `"HEIGHT"` | number | 0.0 | Optional |
| (9) | └ RADIUS2 | `"RADIUS2"` | number | 0.0 | Optional |
| 24 | x-z 平面内的线形 | `"PROFZ"` | array [object] | - | Conditional |
| (1) | └ 坐标 | `"PT"` | array [number] | - | **Required** |
| (2) | └ 半径 (长度) | `"RADIUS"` | number | 0.0 | Optional |
| (3) | └ 附加选项 · "NONE" · "LEFT" · "RIGHT" | `"OPT"` | string (enum) | "NONE" | Optional |
| (4) | └ BOT 选项 WHEN SHAPE = "ELEMENT" | `"bBOTZ"` | boolean | false | Optional |
|  | **When OPT = "LEFT"** |  |  |  |  |
| (5) | └ 角度 | `"ANGLE"` | number | 0.0 | Optional |
| (6) | └ 高度 | `"HEIGHT"` | number | 0.0 | Optional |
| (7) | └ RADIUS2 | `"RADIUS2"` | number | 0.0 | Optional |
|  | **When OPT = "RIGHT"** |  |  |  |  |
| (8) | └ 角度 | `"ANGLE"` | number | 0.0 | Optional |
| (9) | └ 高度 | `"HEIGHT"` | number | 0.0 | Optional |
| (10) | └ RADIUS2 | `"RADIUS2"` | number | 0.0 | Optional |
|  | **When INPUT = "3D" & CURVE = "SPLINE"** |  |  |  |  |
| 25 | 3D 线形 | `"PROF"` | array [object] | - | Conditional |
| (1) | └ 坐标 | `"PT"` | array [number] | - | **Required** |
| (2) | └ 固定选项 | `"bFIX"` | boolean | - | **Required** |
| (3) | └ 半径 (角度) | `"R"` | array [number] | [0.0,0.0] | Optional |
|  | **When INPUT = "3D" & CURVE = "ROUND"** |  |  |  |  |
| 26 | 3D 线形 | `"PROF"` | array [object] | - | Conditional |
| (1) | └ 坐标 | `"PT"` | array [number] | - | **Required** |
| (2) | └ 半径 (长度) | `"RADIUS"` | number | 0 | Optional |
|  | **When SHAPE = "STRAIGHT"** |  |  |  |  |
| 27 | 线形插入点 | `"IP"` | array [number] | [0.0,0.0,0.0] | Optional |
| 28 | x 轴方向类型 · x 方向: "X" · y 方向: "Y" · 矢量方向: "VECTOR" | `"AXIS"` | string (enum) | "X" | Optional |
| 29 | 矢量 | `"VEC"` | array [number] | [0.0,0.0] | Optional |
| 30 | x 轴旋转角 | `"XAR_ANGLE"` | number | 0.0 | Optional |
| 31 | 投影 | `"bPJ"` | boolean | false | Optional |
| 32 | 梯度旋转角类型 · x 轴: "X" · y 轴: "Y" | `"GR_AXIS"` | string (enum) | - | Optional |
| 33 | 梯度旋转角 | `"GR_ANGLE"` | number | 0.0 | Optional |
|  | **When SHAPE = "CURVE"** |  |  |  |  |
| 34 | 线形插入点 | `"IP"` | array [number] | [0.0,0.0,0.0] | Optional |
| 35 | 半径中心 (X, Y) | `"RC"` | array [number] | [0.0,0.0] | Optional |
| 36 | 偏移 | `"OFFSET"` | number | 0.0 | Optional |
| 37 | 方向 · 顺时针: "CW" · 逆时针: "CCW" | `"DIR"` | string (enum) | "CW" | Optional |
| 38 | x 轴旋转角 | `"XAR_ANGLE"` | number | 0.0 | Optional |
| 39 | 投影 | `"bPJ"` | boolean | false | Optional |
| 40 | 梯度旋转角类型 · x 轴: "X" · y 轴: "Y" | `"GR_AXIS"` | string (enum) | - | Optional |
| 41 | 梯度旋转角 | `"GR_ANGLE"` | number | 0.0 | Optional |
|  | **When TDN_TYPE = "BEAM" & SHAPE = "ELEMENT"** |  |  |  |  |
| 42 | 线形插入点类型 · I 端: "END-I" · J 端: "END-J" | `"INS_PT"` | string (enum) | - | Optional |
| 43 | 线形插入点单元 | `"INS_ELEM"` | integer | - | Optional |
| 44 | x 轴方向 · I 到 J 方向: "I-J" · J 到 I 方向: "J-I" | `"AXIS_IJ"` | string (enum) | - | Optional |
| 45 | x 轴旋转角 | `"XAR_ANGLE"` | number | 0.0 | Optional |
| 46 | 投影 | `"bPJ"` | boolean | false | Optional |
| 47 | 偏移 (y, z) | `"OFF_YZ"` | array [number] | [0.0,0.0] | Optional |
|  | **When TDN_TYPE = "PLATE" & SHAPE = "NODE"** |  |  |  |  |
| 48 | 线形插入点类型 · 首个: "FIRST" · 末个: "LAST" | `"INS_PT"` | string (enum) | - | Optional |
| 49 | x 轴方向 · 首节点到末节点方向: "FIRST-LAST" · 末节点到首节点方向: "LAST-FIRST" | `"AXIS_IJ"` | string (enum) | - | Optional |
| 50 | x 轴旋转角 | `"XAR_ANGLE"` | number | 0.0 | Optional |
| 51 | 投影 | `"bPJ"` | boolean | false | Optional |
| 52 | 偏移 (y, z) | `"OFF_YZ"` | array [number] | [0.0,0.0] | Optional |

### Python 示例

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

## 8. /db/TDCS — Tendon Location for Composite Section（组合截面钢束位置）<a id="db-tdcs"></a>

> 在组合截面（施工阶段）中指定钢束线形所属的部分（Part）编号。

**Input URI:** `{base url}/db/TDCS`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | Tendon Profile（钢束线形） | `"TDNA"` | Integer | - | **Required** |
| 2 | 施工阶段的组合截面 | `"CSCS"` | Integer | - | **Required** |
| 3 | Part 编号 | `"PART_NUM"` | Integer | - | Required |

### Python 示例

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

## 9. /db/TDPL — Tendon Prestress（钢束预应力）<a id="db-tdpl"></a>

> 对钢束线形施加预应力荷载。键（key）为**钢束线形编号（TDNA）**，以张拉力或应力值输入。

**Input URI:** `{base url}/db/TDPL`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 钢束预应力 · 以对象形式输入数据 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 钢束线形名称 | `"TENDON_NAME"` | String | - | Required |
| (5) | 预应力荷载类型 · 应力: `"STRESS"` · 力: `"FORCE"` | `"TYPE"` | String | `"STRESS"` | Optional |
| (6) | 张拉步骤 · 起点: `"BEGIN"` · 终点: `"END"` · 两端: `"BOTH"` | `"ORDER"` | String | `"BEGIN"` | Optional |
| (7) | 起点张拉力 | `"BEGIN"` | Number | - | **Required** |
| (8) | 终点张拉力 | `"END"` | Number | - | **Required** |
| (9) | 灌浆阶段 | `"GROUTING"` | Integer | 0 | Optional |

### Python 示例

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

## 10. /db/PRST — Prestress Beam Loads（预应力梁荷载）<a id="db-prst"></a>

> 直接对梁单元施加预应力荷载（无需钢束线形）。键（key）为**单元编号**。

**Input URI:** `{base url}/db/PRST`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 预应力梁荷载 · 以对象形式输入数据 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 方向 · 局部 y: `0` · 局部 z: `1` | `"DIR"` | Integer | 0 | Optional |
| (5) | 拉力 | `"TENSION"` | Number | - | Required |
| (6) | 距离 - I (Di) | `"DISTANCE_I"` | Number | 0 | Optional |
| (7) | 距离 - M (Dm) | `"DISTANCE_M"` | Number | 0 | Optional |
| (8) | 距离 - J (Dj) | `"DISTANCE_J"` | Number | 0 | Optional |

### Python 示例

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

## 11. /db/PTNS — Pretension Loads（预张力荷载）<a id="db-ptns"></a>

> 对桁架/索单元施加预张力（初始拉力）。键（key）为**单元编号**。

**Input URI:** `{base url}/db/PTNS`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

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

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 预张力荷载 · 以对象形式输入数据 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 预张力荷载 | `"TENSION"` | Number | - | Required |

### Python 示例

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

## 12. /db/EXLD — External Type Load Case for Pretension（预张力外部类型荷载工况）<a id="db-exld"></a>

> 将用于预张力荷载的荷载工况指定为 External Type。PTNS 中引用的荷载工况名称必须在此端点中注册。

**Input URI:** `{base url}/db/EXLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

```json
{
  "Assign": {
    "1": {
      "LCNAME_ITEM": ["PrS1", "PrS2"]
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载工况名称 · 仅限含预张力荷载的荷载工况 | `"LCNAME_ITEM"` | Array \[String\] | - | **Required** |

### Python 示例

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

## 工作流示例 — 预应力混凝土梁建模<a id="workflow-example"></a>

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
