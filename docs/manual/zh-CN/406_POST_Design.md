# 406. POST – Design Tables（设计结果表格）

> **非官方参考译文**，原文为 [406_POST_Design.md](../406_POST_Design.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

> **适用产品：** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> ```
> **认证请求头：** `MAPI-Key: <발급된 키>`  
> **出处：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

本部分涵盖提取**设计(Design)结果**的 POST 端点。包括钢结构设计规范验算、P-M 相关图（Concrete/SRC），以及 RC·钢·SRC·冷弯型钢构件的**设计用构件内力(Design Forces)**表格。

设计结果端点分为**三种 URI 模式**。

| # | 端点 | URI | 方法 | 请求格式 |
|---|-----------|-----|--------|-----------|
| 1 | [P-M Interaction Diagram](#p-m-interaction-diagram) | `post/PM` | POST | 空 `Argument` |
| 2 | [Steel Code Check](#steel-code-check) | `post/STEELCODECHECK` | POST | 空 `Argument` |
| 3 | [Concrete Design – Beam Design Forces](#concrete-design-beam-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=BEAMDESIGNFORCES` |
| 4 | [Concrete Design – Column Design Forces](#concrete-design-column-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=COLUMNDESIGNFORCES` |
| 5 | [Concrete Design – Brace Design Forces](#concrete-design-brace-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=BRACEDESIGNFORCES` |
| 6 | [Concrete Design – Wall Design Forces](#concrete-design-wall-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=WALLDESIGNFORCES` |
| 7 | [Steel Design – Steel Member Design Forces](#steel-design-steel-member-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=STEELMEMBERDESIGNFORCES` |
| 8 | [SRC Design – SRC Beam Design Forces](#src-design-src-beam-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=SRCBEAMDESIGNFORCES` |
| 9 | [SRC Design – SRC Column Design Forces](#src-design-src-column-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=SRCCOLUMNDESIGNFORCES` |
| 10 | [Cold Formed Design – Cold Formed Steel Member Design Forces](#cold-formed-design-cold-formed-steel-member-design-forces) | `post/TABLE` | POST | `TABLE_TYPE=COLDFORMEDSTEELMEMBERDESIGNFORCES` |

> **前提条件：** 要查询设计结果，必须先完成分析(Analysis)和**设计(Design)**。设计规范·构件·钢筋等设置请参见 **[115_DB_Design.md](.././115_DB_Design.md)**。

---

## 通用事项 (Design Forces 表格, #3~#10)<a id="common"></a>

使用 `post/TABLE` 的 8 个设计用构件内力表格（#3~#10）使用与 **第 402 章（Analysis Result Tables）相同的通用请求结构**。通过请求体 `"Argument"` 对象中的 `TABLE_TYPE` 选择表格，并通用支持下列参数。

### Input URI

```
{base url}/post/TABLE
```

### Active Methods

`POST`

### 通用 Request 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|------|-----|-----------|--------|------|
| 1 | 表格名称 | `"TABLE_NAME"` | String | Empty | Optional |
| 2 | 结果表格类型 | `"TABLE_TYPE"` | String | — | **Required** |
| 3 | 结果表格保存路径 | `"EXPORT_PATH"` | String | — | Optional |
| 4 | 响应单位设置 | `"UNIT"` | Object | System | Optional |
| 4-1 | └ 力(Force) | `UNIT.FORCE` | String | — | Optional |
| 4-2 | └ 长度(Length) | `UNIT.DIST` | String | — | Optional |
| 5 | 响应数字格式 | `"STYLES"` | Object | System | Optional |
| 5-1 | └ 数字格式 · `"Default"` / `"Fixed"` / `"Scientific"` / `"General"` | `STYLES.FORMAT` | String | — | Optional |
| 5-2 | └ 小数位数 (0~15) | `STYLES.PLACE` | Integer | — | Optional |
| 6 | 单元部位编号 (Element Part Number) | `"PARTS"` | Array [String] | All | Optional |
| 7 | 结果表格成分 | `"COMPONENTS"` | Array [String] | All | Optional |
| 8 | 节点/单元号输入 | `"NODE_ELEMS"` | Object | All | Optional |
| 8-1 | 方式 1: 逐个指定 ID (例: `[1, 2, 3]`) | `NODE_ELEMS.KEYS` | Array [Integer] | — | Optional |
| 8-2 | 方式 2: 指定 ID 范围 (例: `"1 to 5"`) | `NODE_ELEMS.TO` | String | — | Optional |
| 8-3 | 方式 3：指定结构组名称（例：`"SG1"`） | `NODE_ELEMS.STRUCTURE_GROUP_NAME` | String | — | Optional |

### 通用 Response 结构

```json
{
  "<TABLE_TYPE>": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "..."],
    "DATA": [["1", "..."], ["2", "..."]]
  }
}
```

> **`Type` 列：** 设计用构件内力表格的 `Type` 列表示荷载组合极值类型（`Max` / `Min`），`LComName` 列是设计荷载组合名称。

---

## 1. P-M Interaction Diagram（P-M 相关图）<a id="p-m-interaction-diagram"></a>

> **功能：** 提取 RC/SRC 柱·构件的 **P-M 相关图（轴力–弯矩相关曲线）**数据。无需额外参数，返回当前模型的全部设计结果。

### Input URI

```
{base url}/post/PM
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "PM": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "argument": {
        "type": "object",
        "properties": {}
      }
    }
  }
}
```

### Request / Response JSON

请求体的 `"Argument"` 为**空对象**。不做筛选，返回当前设计结果的 P-M 相关图数据集。

**POST Request Body**

```json
{
  "Argument": {}
}
```

> **注意：** 手册中没有公开固定的 `HEAD`/`DATA` 响应示例。响应中包含各构件/截面的 P-M 相关曲线坐标及需求强度点数据。实际响应的 Key 结构取决于运行环境的设计规范设置。

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "MAPI-Key": "여기에_발급받은_키_입력",
    "Content-Type": "application/json",
}

# P-M 상관도 데이터 추출 (인자 없이 전체 조회)
payload = {"Argument": {}}

res = requests.post(f"{BASE_URL}/post/PM", json=payload, headers=HEADERS)
res.raise_for_status()

pm_data = res.json()
print("P-M Interaction Diagram 응답 키:", list(pm_data.keys()))
```

---

## 2. Steel Code Check（钢结构规范验算）<a id="steel-code-check"></a>

> **功能：** 提取钢构件的**设计规范验算结果**（按截面·单元的组合强度比、长细比、挠度、允许挠度）。

### Input URI

```
{base url}/post/STEELCODECHECK
```

### Active Methods

`POST`

### Response 字段

| No. | 说明 | Key | 值类型 |
|-----|------|-----|-----------|
| 1 | 截面数据数组 | `"vSECT"` | Array [Object] |
| 1-(1) | └ 截面 ID | `SECT` | Number |
| 1-(2) | └ 组合强度比 (Combined Strength Ratio) | `RAT` | Number |
| 1-(3) | └ 长细比 (Slenderness Ratio) | `SLN` | Number |
| 1-(4) | └ 挠度 (Deflection) | `DEF` | Number |
| 1-(5) | └ 允许挠度 (Allowable Deflection) | `DEFA` | Number |
| 2 | 单元数据数组 | `"vELEM"` | Array [Object] |
| 2-(1) | └ 单元 ID | `ELEM` | Integer |
| 2-(2) | └ 组合强度比 | `RAT` | Number |
| 2-(3) | └ 长细比 | `SLN` | Number |
| 2-(4) | └ 挠度 | `DEF` | Number |
| 2-(5) | └ 允许挠度 | `DEFA` | Number |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {}
}
```

**Response Body**

```json
{
  "vSECT": [
    {
      "SECT": 1,
      "RAT": 0.611917806624809,
      "SLN": 0.07680554887655298,
      "DEF": -0.0006249514999156769,
      "DEFA": 0.02279999999996812
    },
    {
      "SECT": 2,
      "RAT": 0.4296192038079335,
      "SLN": 0.04946798063250228,
      "DEF": -0.0006016184741690078,
      "DEFA": 0.02279999999995198
    },
    {
      "SECT": 3,
      "RAT": 0.5268570141827795,
      "SLN": 0.06909209873374429,
      "DEF": 0,
      "DEFA": 0.0014103010198308647
    }
  ],
  "vELEM": [
    {
      "ELEM": 10,
      "RAT": 0.12369675848216558,
      "SLN": 0.0023911209516698797,
      "DEF": 1.0658046060985082e-07,
      "DEFA": 0.0011020776874479453
    },
    {
      "ELEM": 11,
      "RAT": 0.13438019223768993,
      "SLN": 0.04707685968078899,
      "DEF": -0.0001707694272293503,
      "DEFA": 0.021697922312579977
    },
    {
      "ELEM": 12,
      "RAT": 0.20046527423634042,
      "SLN": 0.0494679806323982,
      "DEF": -0.000402594921254891,
      "DEFA": 0.022799999999999952
    }
  ]
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "MAPI-Key": "여기에_발급받은_키_입력",
    "Content-Type": "application/json",
}

# 강재 설계 코드 체크 결과 조회 (인자 없음)
res = requests.post(f"{BASE_URL}/post/STEELCODECHECK", json={"Argument": {}}, headers=HEADERS)
res.raise_for_status()
data = res.json()

# 강도비(RAT)가 1.0 이상인 과설계(N.G.) 단면/요소 필터링
ng_sect = [s for s in data.get("vSECT", []) if s["RAT"] >= 1.0]
ng_elem = [e for e in data.get("vELEM", []) if e["RAT"] >= 1.0]

print(f"검토 단면 수: {len(data.get('vSECT', []))}, N.G. 단면: {len(ng_sect)}")
print(f"검토 요소 수: {len(data.get('vELEM', []))}, N.G. 요소: {len(ng_elem)}")

# 최대 강도비 요소 출력
if data.get("vELEM"):
    worst = max(data["vELEM"], key=lambda e: e["RAT"])
    print(f"최대 강도비 요소: ELEM {worst['ELEM']}, RAT = {worst['RAT']:.3f}")
```

---

## 3. Concrete Design – Beam Design Forces（混凝土设计 – 梁设计内力）<a id="concrete-design-beam-design-forces"></a>

> **功能：** 提取 RC 设计用**梁(Beam)构件设计内力**。提供弯曲设计基准的轴力·扭转·正/负弯矩。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"BEAMDESIGNFORCES"` | RC 梁设计构件内力 |

### Response HEAD

`["Index", "Memb", "Part", "LComName", "Type", "Fz", "Mx", "My(-)", "My(+)"]`

| 列 | 含义 |
|----|------|
| `Memb` | 构件编号 |
| `Part` | 构件端部/位置 (I, J 等) |
| `LComName` | 设计荷载组合名称 |
| `Type` | 极值类型 (`Max`/`Min`) |
| `Fz` | 剪力 |
| `Mx` | 扭矩 |
| `My(-)` / `My(+)` | 负(-)/正(+)弯矩 |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "BEAMDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [1, 2, 3]
    },
    "PARTS": ["PartI", "PartJ"],
    "COMPONENTS": ["Memb", "Part", "LComName", "Type", "Fz", "Mx", "My(-)", "My(+)"]
  }
}
```

**Response Body**

```json
{
  "BEAMDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Memb", "Part", "LComName", "Type", "Fz", "Mx", "My(-)", "My(+)"],
    "DATA": [
      ["1", "1", "I", "Strength", "Max", "41.454", "0.000", "73.244", "36.622"]
    ]
  }
}
```

### Python 示例

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "MAPI-Key": "여기에_발급받은_키_입력",
    "Content-Type": "application/json",
}

def get_design_table(table_type, keys=None, parts=None, components=None):
    """설계용 부재력 테이블 공통 조회 헬퍼"""
    arg = {
        "TABLE_TYPE": table_type,
        "UNIT": {"FORCE": "KN", "DIST": "M"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 3},
    }
    if keys is not None:
        arg["NODE_ELEMS"] = {"KEYS": keys}
    if parts is not None:
        arg["PARTS"] = parts
    if components is not None:
        arg["COMPONENTS"] = components
    res = requests.post(f"{BASE_URL}/post/TABLE", json={"Argument": arg}, headers=HEADERS)
    res.raise_for_status()
    return res.json()[table_type]

# RC 보 설계 부재력 조회 (부재 1,2,3의 양 단부)
beam = get_design_table(
    "BEAMDESIGNFORCES",
    keys=[1, 2, 3],
    parts=["PartI", "PartJ"],
)
print("HEAD:", beam["HEAD"])
for row in beam["DATA"]:
    print(row)
```

---

## 4. Concrete Design – Column Design Forces（混凝土设计 – 柱设计内力）<a id="concrete-design-column-design-forces"></a>

> **功能：** 提取 RC 设计用**柱(Column)构件设计内力**（3 轴力·弯矩）。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"COLUMNDESIGNFORCES"` | RC 柱设计构件内力 |

### Response HEAD

`["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]`

| 列 | 含义 |
|----|------|
| `Fx` / `Fy` / `Fz` | 轴力及剪力 (构件坐标系) |
| `Mx` / `My` / `Mz` | 扭矩及 2 轴弯矩 |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "COLUMNDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [56]
    },
    "PARTS": ["PartI", "PartJ"],
    "COMPONENTS": ["Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]
  }
}
```

**Response Body**

```json
{
  "COLUMNDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
    "DATA": [
      ["1", "56", "I", "Strength", "Max", "2510.159", "9.161", "0.271", "0.000", "13.114", "15.975"]
    ]
  }
}
```

### Python 示例

```python
# 3번 예제의 get_design_table() 헬퍼 재사용
column = get_design_table(
    "COLUMNDESIGNFORCES",
    keys=[56],
    parts=["PartI", "PartJ"],
)
print("HEAD:", column["HEAD"])
for row in column["DATA"]:
    print(row)
```

---

## 5. Concrete Design – Brace Design Forces（混凝土设计 – 支撑设计内力）<a id="concrete-design-brace-design-forces"></a>

> **功能：** 提取 RC 设计用**支撑(Brace)构件设计内力**（3 轴力·弯矩）。响应结构与柱相同。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"BRACEDESIGNFORCES"` | RC 支撑设计构件内力 |

### Response HEAD

`["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "BRACEDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [52]
    },
    "PARTS": ["PartI", "PartJ"],
    "COMPONENTS": ["Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]
  }
}
```

**Response Body**

```json
{
  "BRACEDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
    "DATA": [
      ["1", "52", "I", "Strength", "Max", "2510.159", "9.161", "0.271", "0.000", "13.114", "15.975"]
    ]
  }
}
```

### Python 示例

```python
# 가새 설계 부재력 조회
brace = get_design_table("BRACEDESIGNFORCES", keys=[52], parts=["PartI", "PartJ"])
print("HEAD:", brace["HEAD"])
for row in brace["DATA"]:
    print(row)
```

---

## 6. Concrete Design – Wall Design Forces（混凝土设计 – 墙设计内力）<a id="concrete-design-wall-design-forces"></a>

> **功能：** 提取 RC 设计用**墙(Wall)构件设计内力**。增加墙 ID(`WID`)和楼层(`Story`)信息。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"WALLDESIGNFORCES"` | RC 墙设计构件内力 |

### Response HEAD

`["Index", "WID", "Story", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]`

| 列 | 含义 |
|----|------|
| `WID` | 墙 ID |
| `Story` | 楼层名称 |
| `Part` | 墙位置 (`Top`/`Bottom` 等) |

### ADDITIONAL — `STORY_NAMES` 请求参数（2026-08-05 官方收录）

新增了按楼层名称筛选结果的 `STORY_NAMES` 参数。它是 `#3~#10` 通用参数表（上文“通用事项”一节）中没有的、**Wall Design Forces 专用**参数。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9 | 楼层名称 | `"STORY_NAMES"` | Array [String] | All | Optional |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_NAME": "WALLDESIGNFORCES",
    "TABLE_TYPE": "WALLDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [1]
    },
    "COMPONENTS": ["Index", "WID", "Story", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]
  }
}
```

**Response Body**

```json
{
  "WALLDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "WID", "Story", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
    "DATA": [
      ["1", "1", "1F", "Top", "Strength", "Max", "3314.580", "0.000", "19.717", "0.000", "11.341", "0.000"]
    ]
  }
}
```

### Python 示例

```python
# 벽체 설계 부재력 조회 (WID로 지정)
wall = get_design_table("WALLDESIGNFORCES", keys=[1])
print("HEAD:", wall["HEAD"])
for row in wall["DATA"]:
    print(row)
```

<!-- om-fields:49514433321881 -->
**OM 原文补充字段 — Concrete Design - Wall Design Forces ([49514433321881](https://support.midasuser.com/hc/en-us/articles/49514433321881))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (3) | Heat | `"HEAT"` | String | - | Optional |
| (4) | Temperature | `"TEMP"` | String | - | Optional |

<!-- /om-fields -->


---

## 7. Steel Design – Steel Member Design Forces（钢结构设计 – 钢构件设计内力）<a id="steel-design-steel-member-design-forces"></a>

> **功能：** 提取钢结构设计用**构件设计内力**（3 轴力·弯矩）。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"STEELMEMBERDESIGNFORCES"` | 钢构件设计构件内力 |

### Response HEAD

`["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "STEELMEMBERDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [1]
    },
    "PARTS": ["PartI", "PartJ"],
    "COMPONENTS": ["Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]
  }
}
```

**Response Body**

```json
{
  "STEELMEMBERDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
    "DATA": [
      ["1", "1", "I", "sLCB1", "Max", "-17.635", "-0.009", "0.489", "0.000", "-0.000", "-0.000"]
    ]
  }
}
```

### Python 示例

```python
# 강재 부재 설계 부재력 조회 (전체 요소)
steel = get_design_table("STEELMEMBERDESIGNFORCES", parts=["PartI", "PartJ"])
print("HEAD:", steel["HEAD"])
print(f"총 {len(steel['DATA'])}개 행")
for row in steel["DATA"][:5]:
    print(row)
```

---

## 8. SRC Design – SRC Beam Design Forces（SRC 设计 – SRC 梁设计内力）<a id="src-design-src-beam-design-forces"></a>

> **功能：** 提取 SRC（型钢混凝土组合）设计用**梁构件设计内力**。响应列构成与 RC 梁相似，但请注意正/负弯矩列的顺序（`My(+)`, `My(-)`）。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"SRCBEAMDESIGNFORCES"` | SRC 梁设计构件内力 |

### Response HEAD

`["Index", "Memb", "Part", "LComName", "Type", "Fz", "Mx", "My(+)", "My(-)"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "SRCBEAMDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [316]
    },
    "PARTS": ["PartI", "PartJ"],
    "COMPONENTS": ["Memb", "Part", "LComName", "Type", "Fz", "Mx", "My(+)", "My(-)"]
  }
}
```

**Response Body**

```json
{
  "SRCBEAMDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Memb", "Part", "LComName", "Type", "Fz", "Mx", "My(+)", "My(-)"],
    "DATA": [
      ["1", "316", "I", "rLCB6", "Max", "152.087", "0.000", "72.164", "244.627"]
    ]
  }
}
```

### Python 示例

```python
# SRC 보 설계 부재력 조회
src_beam = get_design_table("SRCBEAMDESIGNFORCES", keys=[316], parts=["PartI", "PartJ"])
print("HEAD:", src_beam["HEAD"])
for row in src_beam["DATA"]:
    print(row)
```

---

## 9. SRC Design – SRC Column Design Forces（SRC 设计 – SRC 柱设计内力）<a id="src-design-src-column-design-forces"></a>

> **功能：** 提取 SRC 设计用**柱构件设计内力**（3 轴力·弯矩）。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"SRCCOLUMNDESIGNFORCES"` | SRC 柱设计构件内力 |

### Response HEAD

`["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "SRCCOLUMNDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [365]
    },
    "PARTS": ["PartI", "PartJ"],
    "COMPONENTS": ["Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]
  }
}
```

**Response Body**

```json
{
  "SRCCOLUMNDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
    "DATA": [
      ["1", "365", "I", "rLCB6", "Max", "-3960.926", "40.952", "4.948", "0.000", "19.165", "69.926"]
    ]
  }
}
```

### Python 示例

```python
# SRC 기둥 설계 부재력 조회
src_col = get_design_table("SRCCOLUMNDESIGNFORCES", keys=[365], parts=["PartI", "PartJ"])
print("HEAD:", src_col["HEAD"])
for row in src_col["DATA"]:
    print(row)
```

---

## 10. Cold Formed Design – Cold Formed Steel Member Design Forces（冷弯型钢设计 – 冷弯型钢构件设计内力）<a id="cold-formed-design-cold-formed-steel-member-design-forces"></a>

> **功能：** 提取冷弯型钢（Cold Formed Steel）设计用**构件设计内力**（3 轴力·弯矩）。

### `TABLE_TYPE`

| 值 | 说明 |
|----|------|
| `"COLDFORMEDSTEELMEMBERDESIGNFORCES"` | 冷弯型钢构件设计内力 |

### Response HEAD

`["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]`

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "TABLE_TYPE": "COLDFORMEDSTEELMEMBERDESIGNFORCES",
    "UNIT": {
      "FORCE": "KN",
      "DIST": "M"
    },
    "STYLES": {
      "FORMAT": "Fixed",
      "PLACE": 3
    },
    "NODE_ELEMS": {
      "KEYS": [313]
    },
    "PARTS": ["PartI", "PartJ"],
    "COMPONENTS": ["Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"]
  }
}
```

**Response Body**

```json
{
  "COLDFORMEDSTEELMEMBERDESIGNFORCES": {
    "FORCE": "KN",
    "DIST": "M",
    "HEAD": ["Index", "Memb", "Part", "LComName", "Type", "Fx", "Fy", "Fz", "Mx", "My", "Mz"],
    "DATA": [
      ["1", "313", "I", "cfLCB1", "Max", "-0.000", "0.000", "-58.761", "0.000", "-116.465", "0.000"]
    ]
  }
}
```

### Python 示例

```python
# 냉간성형강 부재 설계 부재력 조회
cf = get_design_table("COLDFORMEDSTEELMEMBERDESIGNFORCES", keys=[313], parts=["PartI", "PartJ"])
print("HEAD:", cf["HEAD"])
for row in cf["DATA"]:
    print(row)
```

<!-- om-fields:49514621265305 -->
**OM 原文补充字段 — Cold Formed Design - Cold Formed Steel Member Design Forces ([49514621265305](https://support.midasuser.com/hc/en-us/articles/49514621265305))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (3) | Heat | `"HEAT"` | String | - | Optional |
| (4) | Temperature | `"TEMP"` | String | - | Optional |

<!-- /om-fields -->


---

## End-to-End 工作流<a id="end-to-end-workflow"></a>

以下示例在分析·设计完成后，一次性收集钢结构规范验算结果和各 RC 构件的设计内力。

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "MAPI-Key": "여기에_발급받은_키_입력",
    "Content-Type": "application/json",
}


def post_table(table_type, **arg_extra):
    """post/TABLE 설계 부재력 공통 조회"""
    arg = {
        "TABLE_TYPE": table_type,
        "UNIT": {"FORCE": "KN", "DIST": "M"},
        "STYLES": {"FORMAT": "Fixed", "PLACE": 3},
    }
    arg.update(arg_extra)
    res = requests.post(f"{BASE_URL}/post/TABLE", json={"Argument": arg}, headers=HEADERS)
    res.raise_for_status()
    return res.json()[table_type]


def steel_code_check():
    """강재 설계 코드 체크 결과"""
    res = requests.post(f"{BASE_URL}/post/STEELCODECHECK", json={"Argument": {}}, headers=HEADERS)
    res.raise_for_status()
    return res.json()


# 1) 강재 코드 체크 — 최대 강도비 요소 확인
scc = steel_code_check()
if scc.get("vELEM"):
    worst = max(scc["vELEM"], key=lambda e: e["RAT"])
    print(f"[Steel] 최대 강도비 요소 ELEM {worst['ELEM']}: RAT = {worst['RAT']:.3f}")

# 2) RC 보/기둥/벽체 설계력 일괄 수집
for tt, label in [
    ("BEAMDESIGNFORCES", "RC 보"),
    ("COLUMNDESIGNFORCES", "RC 기둥"),
    ("WALLDESIGNFORCES", "RC 벽체"),
]:
    tbl = post_table(tt, PARTS=["PartI", "PartJ"])
    print(f"[{label}] {len(tbl['DATA'])}개 행 — HEAD: {tbl['HEAD']}")

# 3) SRC / 냉간성형 부재 설계력
for tt, label in [
    ("SRCBEAMDESIGNFORCES", "SRC 보"),
    ("SRCCOLUMNDESIGNFORCES", "SRC 기둥"),
    ("COLDFORMEDSTEELMEMBERDESIGNFORCES", "냉간성형강"),
]:
    tbl = post_table(tt, PARTS=["PartI", "PartJ"])
    print(f"[{label}] {len(tbl['DATA'])}개 행")
```

---

> **后续部分：** **[115_DB_Design.md](.././115_DB_Design.md)** — 涵盖 RC·Steel 设计规范设置、设计构件(Design Member)、无支撑长度(Unbraced Length)等设计输入用 DB 端点（11 个）。
