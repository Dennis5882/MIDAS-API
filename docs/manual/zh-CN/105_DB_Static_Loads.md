# 105. DB – Static Loads（静力荷载）

> **非官方参考译文**，原文为 [105_DB_Static_Loads.md](../105_DB_Static_Loads.md)。Key、URI、取值和代码保持不变；以原文章节和 MIDAS 官方文章为准。

> **适用产品：** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:** `https://moa-engineers.midasit.com:443/gen`  
> **认证：** 所有请求都必须带 `MAPI-Key: <key>` 请求头  
> **出处：** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

---

## 目录<a id="contents"></a>

| No. | Endpoint | 功能 |
|-----|----------|------|
| 1 | [/db/STLD](#db-stld) | 静力荷载工况 |
| 2 | [/db/BODF](#db-bodf) | 自重 |
| 3 | [/db/CNLD](#db-cnld) | 节点荷载 |
| 4 | [/db/BMLD](#db-bmld) | 梁单元荷载 |
| 5 | [/db/SDSP](#db-sdsp) | 支座强制位移 |
| 6 | [/db/NMAS](#db-nmas) | 节点质量 |
| 7 | [/db/LTOM](#db-ltom) | 荷载转换为质量 |
| 8 | [/db/NBOF](#db-nbof) | 节点体力 |
| 9 | [/db/PSLT](#db-pslt) | 定义压力荷载类型 |
| 10 | [/db/PRES](#db-pres) | 分配压力荷载 |
| 11 | [/db/PNLD](#db-pnld) | 定义平面荷载类型 |
| 12 | [/db/PNLA](#db-pnla) | 分配平面荷载 |
| 13 | [/db/FBLD](#db-fbld) | 定义楼面荷载类型 |
| 14 | [/db/FBLA](#db-fbla) | 分配楼面荷载 |
| 15 | [/db/FMLD](#db-fmld) | 装饰材料荷载 |
| 16 | [/db/POSP](#db-posp) | 土体特性参数 |
| 17 | [/db/EPST](#db-epst) | 静止土压力 |
| 18 | [/db/EPSE](#db-epse) | 地震土压力 |
| 19 | [/db/POSL](#db-posl) | 地震荷载参数 |
| 20 | [/db/SWIND](#db-swind) | 静力风荷载 (KDS 41-12:2022 / User Type) |
| 21 | [/db/SSEIS](#db-sseis) | 静力地震荷载 (KDS 41-17-00:2019 / User Type) |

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

## 1. /db/STLD — Static Load Cases（静力荷载工况）<a id="db-stld"></a>

> 定义静力荷载工况（Load Case）。之后所有荷载数据都引用此处定义的 `NAME`（荷载工况名称）。

**Input URI:** `{base url}/db/STLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

```json
{
  "Assign": {
    "1": {
      "NAME": "DL",
      "TYPE": "D",
      "DESC": "DeadLoads"
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | GUI 中的排序索引 | `"NO"` | Integer | - | Read Only |
| 2 | 荷载工况名称 | `"NAME"` | String | - | Required |
| 3 | 荷载类型 ¹⁾ | `"TYPE"` | String | - | Required |
| 4 | 说明 | `"DESC"` | String | Blank | Optional |

> ¹⁾ Load Type 取值列表（67 种）：

| No. | 荷载类型 | 值 | No. | 荷载类型 | 值 |
|-----|-----------|-------|-----|-----------|-------|
| 1 | 用户定义荷载 | `"USER"` | 2 | 恒荷载 | `"D"` |
| 3 | 构件及附属物恒荷载 | `"DC"` | 4 | 铺装层及管线设施恒荷载 | `"DW"` |
| 5 | 负摩阻力 | `"DD"` | 6 | 土压力 | `"EP"` |
| 7 | 主动土压力 – 原状土 / 无黏性土 | `"EANN"` | 8 | 主动土压力 – 原状土 / 黏性土 | `"EANC"` |
| 9 | 主动土压力 – 填土 / 无黏性土 | `"EAMN"` | 10 | 主动土压力 – 填土 / 黏性土 | `"EAMC"` |
| 11 | 被动土压力 – 原状土 / 无黏性土 | `"EPNN"` | 12 | 被动土压力 – 原状土 / 黏性土 | `"EPNC"` |
| 13 | 被动土压力 – 填土 / 无黏性土 | `"EPMN"` | 14 | 被动土压力 – 填土 / 黏性土 | `"EPMC"` |
| 15 | 水平土压力 | `"EH"` | 16 | 竖向土压力 | `"EV"` |
| 17 | 土体超载 | `"ES"` | 18 | 架设锁定应力 | `"EL"` |
| 19 | 活荷载超载 | `"LS"` | 20 | 挂车或履带车引起的超载 | `"LSC"` |
| 21 | 活荷载 | `"L"` | 22 | 挂车或履带车活荷载 | `"LC"` |
| 23 | 超重活荷载 | `"LP"` | 24 | 活荷载冲击 | `"IL"` |
| 25 | 超重活荷载冲击 | `"ILP"` | 26 | 离心力 | `"CF"` |
| 27 | 制动力 | `"BRK"` | 28 | 活荷载纵向力 | `"BK"` |
| 29 | 人群荷载 | `"CRL"` | 30 | 预应力 | `"PS"` |
| 31 | 浮力 | `"B"` | 32 | 地下水压力 | `"WP"` |
| 33 | 流体压力 | `"FP"` | 34 | 水流压力 | `"SF"` |
| 35 | 波浪压力 | `"WPR"` | 36 | 结构风荷载 | `"W"` |
| 37 | 活荷载风荷载 | `"WL"` | 38 | 沉降 | `"STL"` |
| 39 | 徐变 | `"CR"` | 40 | 收缩 | `"SH"` |
| 41 | 温度 | `"T"` | 42 | 温度梯度 | `"TPG"` |
| 43 | 撞击荷载 | `"CO"` | 44 | 车辆撞击力 | `"CT"` |
| 45 | 船舶撞击力 | `"CV"` | 46 | 地震 | `"E"` |
| 47 | 摩擦力 | `"FR"` | 48 | 冰压力 | `"IP"` |
| 49 | 施工阶段荷载 | `"CS"` | 50 | 架设荷载 | `"ER"` |
| 51 | 拱肋压缩 | `"RS"` | 52 | 坡度效应 | `"GE"` |
| 53 | 屋面活荷载 | `"LR"` | 54 | 雪荷载 | `"S"` |
| 55 | 雨荷载 | `"R"` | 56 | 纵向力 | `"LF"` |
| 57 | 斜向力 | `"RF"` | 58 | 基础移动 | `"GD"` |
| 59 | 土体隆起 | `"SHV"` | 60 | 脱轨荷载 | `"DRL"` |
| 61 | 横风向风荷载 | `"WA"` | 62 | 扭转风荷载 | `"WT"` |
| 63 | 竖向地震 | `"EVT"` | 64 | 地震土压力 | `"EEP"` |
| 65 | 爆炸荷载 | `"EX"` | 66 | 初始缺陷荷载 | `"I"` |
| 67 | 弹性地震 | `"EE"` | | | |

### Python 示例

```python
# 정적 하중 케이스 생성 (POST)
stld_data = {
    "Assign": {
        "1": {"NAME": "DL",   "TYPE": "D",   "DESC": "Dead Load"},
        "2": {"NAME": "LL",   "TYPE": "L",   "DESC": "Live Load"},
        "3": {"NAME": "WX",   "TYPE": "W",   "DESC": "Wind Load X"},
        "4": {"NAME": "EX",   "TYPE": "E",   "DESC": "Earthquake X"},
        "5": {"NAME": "PS",   "TYPE": "PS",  "DESC": "Prestress"},
    }
}
result = midas_api("POST", "/db/STLD", stld_data)

# 전체 조회 (GET)
all_cases = midas_api("GET", "/db/STLD")

# 특정 케이스 수정 (PUT)
update_data = {
    "Assign": {
        "2": {"NAME": "LL",   "TYPE": "L",   "DESC": "Live Load (Revised)"}
    }
}
midas_api("PUT", "/db/STLD", update_data)

# 특정 케이스 삭제 (DELETE)
midas_api("DELETE", "/db/STLD", {"Assign": {"5": {}}})
```

---

## 2. /db/BODF — Self-Weight（自重）<a id="db-bodf"></a>

> 将自重（Self-Weight）施加到指定的荷载工况。`FV` 数组是 [X, Y, Z] 方向的自重系数，通常使用 `[0, 0, -1]`。

**Input URI:** `{base url}/db/BODF`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

```json
{
  "Assign": {
    "2": {
      "LCNAME": "D",
      "GROUP_NAME": "",
      "FV": [0, 0, -1]
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| 2 | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| 3 | 自重系数 [X, Y, Z] | `"FV"` | Array \[Number, 3\] | - | Required |

### Python 示例

```python
# 자중 적용 (POST) — 구조그룹 없음, -Z 방향 전체 자중
bodf_data = {
    "Assign": {
        "1": {
            "LCNAME": "DL",      # 하중 케이스명 (STLD에서 정의)
            "GROUP_NAME": "",    # 구조그룹 없음 (전체 구조물)
            "FV": [0, 0, -1]     # X=0, Y=0, Z=-1 (중력 방향)
        }
    }
}
result = midas_api("POST", "/db/BODF", bodf_data)

# 조회
all_bodf = midas_api("GET", "/db/BODF")

# 수정 — 특정 구조그룹에만 적용
update_data = {
    "Assign": {
        "1": {
            "LCNAME": "DL",
            "GROUP_NAME": "MainStructure",
            "FV": [0, 0, -1]
        }
    }
}
midas_api("PUT", "/db/BODF", update_data)

# 삭제
midas_api("DELETE", "/db/BODF", {"Assign": {"1": {}}})
```

---

## 3. /db/CNLD — Nodal Loads（节点荷载）<a id="db-cnld"></a>

> 在节点上直接施加集中力/弯矩。键（key）为**节点号**。

**Input URI:** `{base url}/db/CNLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

```json
{
  "Assign": {
    "8": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "D",
          "GROUP_NAME": "",
          "FX": 10,
          "FY": 20,
          "FZ": 30,
          "MX": -40,
          "MY": -50,
          "MZ": -60
        }
      ]
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 节点荷载 · 以对象形式输入数据 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 节点荷载 - FX | `"FX"` | Number | 0 | Optional |
| (5) | 节点荷载 - FY | `"FY"` | Number | 0 | Optional |
| (6) | 节点荷载 - FZ | `"FZ"` | Number | 0 | Optional |
| (7) | 节点荷载 - MX | `"MX"` | Number | 0 | Optional |
| (8) | 节点荷载 - MY | `"MY"` | Number | 0 | Optional |
| (9) | 节点荷载 - MZ | `"MZ"` | Number | 0 | Optional |

### Python 示例

```python
# 노드 집중하중 부가 (POST)
# 키 = 노드 번호, ITEMS 배열로 여러 하중 케이스 동시 입력 가능
cnld_data = {
    "Assign": {
        "8": {   # 노드 8번
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "LL",   # 활하중 케이스
                    "GROUP_NAME": "",
                    "FX": 0.0,
                    "FY": 0.0,
                    "FZ": -50.0,      # 50 kN (downward)
                    "MX": 0.0,
                    "MY": 0.0,
                    "MZ": 0.0
                }
            ]
        },
        "12": {   # 노드 12번
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "WX",
                    "GROUP_NAME": "",
                    "FX": 100.0,      # X방향 풍하중
                    "FY": 0.0,
                    "FZ": 0.0,
                    "MX": 0.0,
                    "MY": 0.0,
                    "MZ": 0.0
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/CNLD", cnld_data)

# 조회
all_cnld = midas_api("GET", "/db/CNLD")

# 삭제 (노드 8번의 집중하중 삭제)
midas_api("DELETE", "/db/CNLD", {"Assign": {"8": {}}})
```

---

## 4. /db/BMLD — Beam Loads（梁单元荷载）<a id="db-bmld"></a>

> 在梁单元上施加分布荷载、集中荷载、压力荷载等。键（key）为**单元号**。

**Input URI:** `{base url}/db/BMLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构（均布荷载示例）

```json
{
  "Assign": {
    "115": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "L",
          "GROUP_NAME": "",
          "CMD": "BEAM",
          "TYPE": "UNILOAD",
          "DIRECTION": "GZ",
          "USE_PROJECTION": false,
          "USE_ECCEN": false,
          "D": [0, 1, 0, 0],
          "P": [-50, -50, 0, 0]
        }
      ]
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 梁单元荷载 · 以对象形式输入数据 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 荷载分类 · 单元梁荷载: "BEAM" · 线梁荷载: "LINE" · 典型梁荷载: "TYPICAL" | `"CMD"` | String | - | **Required** |
| (5) | 荷载类型 · 集中力: "CONLOAD" · 集中弯矩/扭矩: "CONMOMENT" · 均布荷载: "UNILOAD" · 均布弯矩/扭矩: "UNIMOMENT" · 梯形荷载: "UNILOAD" · 梯形弯矩/扭矩: "UNIMOMENT" · 均布压力: "PRESSURE" · 梯形压力: "PRESSURE" | `"TYPE"` | String | - | **Required** |
| (6) | 方向 · 局部 x: "LX" · 局部 y: "LY" · 局部 z: "LZ" · 整体 X: "GX" · 整体 Y: "GY" · 整体 Z: "GZ" | `"DIRECTION"` | String | - | **Required** |
| (7) | 投影 | `"USE_PROJECTION"` | Boolean | false | Optional |
| (8) | 距离 [x1, x2, x3, x4] | `"D"` | Array \[Number, 4\] | 0 | Optional |
| (9) | 荷载 [v1, v2, v3, v4] | `"P"` | Array \[Number, 4\] | 0 | Optional |
| (10) | 偏心 | `"USE_ECCEN"` | Boolean | false | Optional |
| (11) | 偏心类型 · 形心: 0 · 偏移: 1 | `"ECCEN_TYPE"` | Integer | 0 | Optional |
| (12) | 偏心方向 · 局部 y: "LY" · 局部 z: "LZ" · 整体 X: "GX" · 整体 Y: "GY" · 整体 Z: "GZ" | `"ECCEN_DIR"` | String | - | **Required** |
| (13) | I 端距离 | `"I_END"` | Number | 0 | Optional |
| (14) | J 端选项 | `"USE_J_END"` | Boolean | false | Optional |
| (15) | J 端距离 | `"J_END"` | Number | 0 | Optional |
| (16) | 附加顶部高度 H 选项 | `"USE_ADDITIONAL"` | Boolean | false | Optional |
| (17) | I 端距离 | `"ADDITIONAL_I_END"` | Number | 0 | Optional |
| (18) | J 端选项 | `"USE_ADDITIONAL_J_END"` | Boolean | false | Optional |
| (19) | J 端距离 | `"ADDITIONAL_J_END"` | Number | 0 | Optional |

### Python 示例

```python
# 보 하중 부가 (POST) — 균일 분포하중과 집중하중
bmld_data = {
    "Assign": {
        "115": {   # 요소 115번
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "LL",
                    "GROUP_NAME": "",
                    "CMD": "BEAM",           # 일반 보 요소
                    "TYPE": "UNILOAD",       # 균일 분포하중
                    "DIRECTION": "GZ",       # 전체 좌표계 Z방향
                    "USE_PROJECTION": False,
                    "USE_ECCEN": False,
                    "D": [0, 1, 0, 0],       # 전 길이 구간 [0~1 (비율)]
                    "P": [-30.0, -30.0, 0, 0]  # -30 kN/m 균일
                }
            ]
        },
        "120": {   # 요소 120번 — 집중하중
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "LL",
                    "GROUP_NAME": "",
                    "CMD": "BEAM",
                    "TYPE": "CONLOAD",       # 집중하중
                    "DIRECTION": "GZ",
                    "USE_PROJECTION": False,
                    "USE_ECCEN": False,
                    "D": [0.5, 0, 0, 0],    # 요소 중간 지점 (비율 0.5)
                    "P": [-100.0, 0, 0, 0]  # -100 kN
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/BMLD", bmld_data)

# 조회
all_bmld = midas_api("GET", "/db/BMLD")

# 삭제
midas_api("DELETE", "/db/BMLD", {"Assign": {"115": {}}})
```

<!-- om-fields:35952826746521 -->
**OM 原文补充字段 — Beam Loads ([35952826746521](https://support.midasuser.com/hc/en-us/articles/35952826746521))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`VX`, `VY`, `VZ`

<!-- /om-fields -->


---

## 5. /db/SDSP — Specified Displacements of Support（支座强制位移）<a id="db-sdsp"></a>

> 定义支座强制位移（Settlement/Prescribed displacement）。键（key）为**节点号**。

**Input URI:** `{base url}/db/SDSP`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

```json
{
  "Assign": {
    "10": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "LL",
          "GROUP_NAME": "",
          "VALUES": [
            {"OPT_FLAG": true, "DISPLACEMENT": 1.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 1.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 1.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 1.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 0.5},
            {"OPT_FLAG": true, "DISPLACEMENT": 0.5}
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
| 1 | 支座强制位移 · 以对象形式输入数据 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 位移（局部方向） · [Dx, Dy, Dz, Rx, Ry, Rz] | `"VALUES"` | Array \[Object, 6\] | Blank | Optional |
| i. | 使用标志 | `"OPT_FLAG"` | Boolean | false | Optional |
| ii. | 位移值 | `"DISPLACEMENT"` | Real | 0 | Optional |

### Python 示例

```python
# 지점 강제 변위 부가 (POST)
# VALUES 배열: 6개 요소 = [Dx, Dy, Dz, Rx, Ry, Rz]
sdsp_data = {
    "Assign": {
        "10": {   # 노드 10번
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "STL",        # 침하 하중 케이스
                    "GROUP_NAME": "",
                    "VALUES": [
                        {"OPT_FLAG": True,  "DISPLACEMENT": -0.025},  # Dx = -25mm
                        {"OPT_FLAG": False, "DISPLACEMENT": 0.0},      # Dy (미사용)
                        {"OPT_FLAG": True,  "DISPLACEMENT": -0.050},  # Dz = -50mm
                        {"OPT_FLAG": False, "DISPLACEMENT": 0.0},      # Rx (미사용)
                        {"OPT_FLAG": False, "DISPLACEMENT": 0.0},      # Ry (미사용)
                        {"OPT_FLAG": False, "DISPLACEMENT": 0.0},      # Rz (미사용)
                    ]
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/SDSP", sdsp_data)

# 조회
all_sdsp = midas_api("GET", "/db/SDSP")

# 삭제
midas_api("DELETE", "/db/SDSP", {"Assign": {"10": {}}})
```

---

## 6. /db/NMAS — Nodal Masses（节点质量）<a id="db-nmas"></a>

> 在节点上定义集中质量。键（key）为**节点号**。

**Input URI:** `{base url}/db/NMAS`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

```json
{
  "Assign": {
    "1": {
      "mX": 1,
      "mY": 2,
      "mZ": 3,
      "rmX": 4,
      "rmY": 5,
      "rmZ": 6
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 整体坐标系 X 方向平动集中质量 | `"mX"` | Number | - | **Required** |
| 2 | 整体坐标系 Y 方向平动集中质量 | `"mY"` | Number | 0 | Optional |
| 3 | 整体坐标系 Z 方向平动集中质量 | `"mZ"` | Number | 0 | Optional |
| 4 | 绕整体坐标系 X 轴的转动质量惯性矩 | `"rmX"` | Number | 0 | Optional |
| 5 | 绕整体坐标系 Y 轴的转动质量惯性矩 | `"rmY"` | Number | 0 | Optional |
| 6 | 绕整体坐标系 Z 轴的转动质量惯性矩 | `"rmZ"` | Number | 0 | Optional |

### Python 示例

```python
# 노드 질량 정의 (POST)
nmas_data = {
    "Assign": {
        "1":  {"mX": 500.0, "mY": 500.0, "mZ": 500.0, "rmX": 0.0, "rmY": 0.0, "rmZ": 0.0},
        "5":  {"mX": 750.0, "mY": 750.0, "mZ": 750.0, "rmX": 0.0, "rmY": 0.0, "rmZ": 0.0},
        "10": {"mX": 1000.0, "mY": 1000.0, "mZ": 1000.0,
               "rmX": 250.0, "rmY": 250.0, "rmZ": 500.0},
    }
}
result = midas_api("POST", "/db/NMAS", nmas_data)

# 조회
all_nmas = midas_api("GET", "/db/NMAS")

# 삭제
midas_api("DELETE", "/db/NMAS", {"Assign": {"5": {}}})
```

---

## 7. /db/LTOM — Loads to Masses（荷载转换为质量）<a id="db-ltom"></a>

> 将已有荷载工况的荷载转换为质量的设置。

**Input URI:** `{base url}/db/LTOM`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

```json
{
  "Assign": {
    "1": {
      "DIR": "XYZ",
      "bNODAL": true,
      "bBEAM": true,
      "bFLOOR": true,
      "bPRES": true,
      "GRAV": 9.806,
      "vLC": [
        {"LCNAME": "D",  "FACTOR": 1.0},
        {"LCNAME": "L",  "FACTOR": 0.5}
      ]
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 质量方向 · X: "X" · Y: "Y" · Z: "Z" · X, Y: "XY" · Y, Z: "YZ" · X, Z: "XZ" · X, Y, Z: "XYZ" | `"DIR"` | String | - | **Required** |
| 2 | 节点荷载 | `"bNODAL"` | Boolean | false | Optional |
| 3 | 梁单元荷载 | `"bBEAM"` | Boolean | false | Optional |
| 4 | 楼面荷载 | `"bFLOOR"` | Boolean | false | Optional |
| 5 | 压力（静水压力） | `"bPRES"` | Boolean | false | Optional |
| 6 | 重力加速度 | `"GRAV"` | Number | 0 | Optional |
| 7 | 荷载工况列表 · 以对象形式输入数据 | `"vLC"` | Array \[Object\] | - | **Required** |
| (1) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (2) | 比例系数 | `"FACTOR"` | Number | - | Required |

### Python 示例

```python
# 하중→질량 변환 설정 (POST)
ltom_data = {
    "Assign": {
        "1": {
            "DIR": "XYZ",        # 3방향 변환
            "bNODAL": True,      # 노드 집중하중 포함
            "bBEAM": True,       # 보 하중 포함
            "bFLOOR": True,      # 바닥 하중 포함
            "bPRES": False,      # 수압 제외
            "GRAV": 9.806,       # 중력 가속도 (m/s²)
            "vLC": [
                {"LCNAME": "DL", "FACTOR": 1.0},   # 사하중 100%
                {"LCNAME": "LL", "FACTOR": 0.25},  # 활하중 25%
            ]
        }
    }
}
result = midas_api("POST", "/db/LTOM", ltom_data)

# 조회
all_ltom = midas_api("GET", "/db/LTOM")

# 삭제
midas_api("DELETE", "/db/LTOM", {"Assign": {"1": {}}})
```

---

## 8. /db/NBOF — Nodal Body Force（节点体力）<a id="db-nbof"></a>

> 由节点集中质量、荷载转换质量和结构质量计算并施加惯性力（体力）。

**Input URI:** `{base url}/db/NBOF`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构（节点列表方式）

```json
{
  "Assign": {
    "1": {
      "LCNAME": "E",
      "OPT_USE_GROUP": false,
      "KEY_NODE_ITEMS": [12, 42, 39, 40, 11, 41],
      "OPT_NODAL_MASS": true,
      "OPT_LOAD_TO_MASS": true,
      "OPT_STRUCT_MASS": true,
      "X": 10,
      "Y": 20,
      "Z": 30
    }
  }
}
```

### 请求体结构（结构组方式）

```json
{
  "Assign": {
    "2": {
      "LCNAME": "E",
      "OPT_USE_GROUP": true,
      "GROUP_NAME": "CrossBeam",
      "OPT_NODAL_MASS": true,
      "OPT_LOAD_TO_MASS": true,
      "OPT_STRUCT_MASS": true,
      "X": 10,
      "Y": 0,
      "Z": 0
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| 2 | 节点质量 | `"OPT_NODAL_MASS"` | Boolean | false | Optional |
| 3 | 荷载转换质量 | `"OPT_LOAD_TO_MASS"` | Boolean | false | Optional |
| 4 | 结构质量 | `"OPT_STRUCT_MASS"` | Boolean | false | Optional |
| 5 | X 方向力系数 | `"X"` | Number | - | Required |
| 6 | Y 方向力系数 | `"Y"` | Number | 0 | Optional |
| 7 | Z 方向力系数 | `"Z"` | Number | 0 | Optional |
| 8 | 结构组选项 | `"OPT_USE_GROUP"` | Boolean | false | Optional |
| **OPT_USE_GROUP = true** | | | | | |
| 9 | 结构组名称 | `"GROUP_NAME"` | String | - | - |
| **OPT_USE_GROUP = false** | | | | | |
| 9 | 节点号列表 | `"KEY_NODE_ITEMS"` | Array \[Integer\] | - | - |

### Python 示例

```python
# 노드 체적력 부가 (POST)
nbof_data = {
    "Assign": {
        "1": {
            "LCNAME": "EX",              # 지진 하중 케이스
            "OPT_USE_GROUP": False,
            "KEY_NODE_ITEMS": [1, 2, 3, 4, 5],  # 적용 노드 목록
            "OPT_NODAL_MASS": True,
            "OPT_LOAD_TO_MASS": True,
            "OPT_STRUCT_MASS": True,
            "X": 1.0,    # X방향 계수 (지진 가속도 계수)
            "Y": 0.0,
            "Z": 0.0
        }
    }
}
result = midas_api("POST", "/db/NBOF", nbof_data)

# 조회
all_nbof = midas_api("GET", "/db/NBOF")

# 삭제
midas_api("DELETE", "/db/NBOF", {"Assign": {"1": {}}})
```

---

## 9. /db/PSLT — Define Pressure Load Type（定义压力荷载类型）<a id="db-pslt"></a>

> 定义作用在单元面/边上的压力荷载类型。之后用 `/db/PRES` 分配给单元。

**Input URI:** `{base url}/db/PSLT`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构（Plate Face – Uniform）

```json
{
  "Assign": {
    "1": {
      "NAME": "PlateUniform",
      "DESC": "Plate/PlaneStress(Face)",
      "ELEM_TYPE": "Plate/PlaneStress(Face)",
      "PRESSURE_LOAD_ITEMS": [
        {"LOADCASENAME": "DC", "LOADTYPE": "Uniform", "LOAD_P1": -20},
        {"LOADCASENAME": "DW", "LOADTYPE": "Linear",
         "LOAD_P1": -1, "LOAD_P2": -2, "LOAD_P3": -3, "LOAD_P4": -4}
      ]
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 压力荷载类型名称 | `"NAME"` | String | - | Required |
| 2 | 说明 | `"DESC"` | String | - | Required |
| 3 | 单元类型 · "Plate/Plane Stress (Face)" · "Plate/Plane Stress (Edge)" · "Solid (Face)" · "Plane Strain (Edge)" · "Axisymmetric (Edge)" · "Wall (Edge)" | `"ELEM_TYPE"` | String | - | **Required** |
| 4 | 压力荷载 · 以对象形式输入数据 | `"PRESSURE_LOAD_ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 荷载工况名称 | `"LOADCASENAME"` | String | - | Required |
| (2) | 荷载类型 · "Uniform" · "Linear" | `"LOADTYPE"` | String | - | **Required** |
| (3) | 荷载: P1 ¹⁾ | `"LOAD_P1"` | Number | - | **Required** |
| (4) | 荷载: P2 ¹⁾ | `"LOAD_P2"` | Number | 0 | Optional |
| (5) | 荷载: P3 ¹⁾ | `"LOAD_P3"` | Number | 0 | Optional |
| (6) | 荷载: P4 ¹⁾ | `"LOAD_P4"` | Number | 0 | Optional |

> ¹⁾ 各 Element Type 可否使用 P1~P4（O=使用，-=不使用）：

| 单元类型 | 荷载类型 | P1 | P2 | P3 | P4 |
|---|---|:---:|:---:|:---:|:---:|
| `"Plate/Plane Stress (Face)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | O | O |
| `"Plate/Plane Stress (Edge)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | - | - |
| `"Solid (Face)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | O | O |
| `"Plane Strain (Edge)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | - | - |
| `"Axisymmetric (Edge)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | - | - |
| `"Wall (Edge)"` | `"Uniform"` | O | - | - | - |
| | `"Linear"` | O | O | - | - |

### Python 示例

```python
# 압력 하중 타입 정의 (POST)
pslt_data = {
    "Assign": {
        "1": {
            "NAME": "WaterPressure",
            "DESC": "Hydrostatic water pressure on wall",
            "ELEM_TYPE": "Plate/PlaneStress(Face)",
            "PRESSURE_LOAD_ITEMS": [
                {
                    "LOADCASENAME": "WP",   # Ground Water Pressure 케이스
                    "LOADTYPE": "Uniform",
                    "LOAD_P1": -25.0        # -25 kN/m²
                }
            ]
        },
        "2": {
            "NAME": "EarthPressureWall",
            "DESC": "Linear earth pressure on retaining wall (edge)",
            "ELEM_TYPE": "Plate/PlaneStress(Edge)",
            "PRESSURE_LOAD_ITEMS": [
                {
                    "LOADCASENAME": "EP",
                    "LOADTYPE": "Linear",
                    "LOAD_P1": 0.0,         # 상단 (top) 압력
                    "LOAD_P2": -40.0        # 하단 (bottom) 압력
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/PSLT", pslt_data)

# 조회
all_pslt = midas_api("GET", "/db/PSLT")

# 삭제
midas_api("DELETE", "/db/PSLT", {"Assign": {"2": {}}})
```

<!-- om-fields:35953165879833 -->
**OM 原文补充字段 — Define Pressure Load Type ([35953165879833](https://support.midasuser.com/hc/en-us/articles/35953165879833))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (1) | Load Case Name | `"CMD"` | String | 0 | **Required** |

<!-- /om-fields -->


---

## 10. /db/PRES — Assign Pressure Loads（分配压力荷载）<a id="db-pres"></a>

> 将 `/db/PSLT` 中定义的压力荷载类型分配给实际单元。键（key）为**单元号**。

**Input URI:** `{base url}/db/PRES`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构（Plate Face）

```json
{
  "Assign": {
    "116": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "Element_Type1",
          "GROUP_NAME": "",
          "CMD": "PRES",
          "ELEM_TYPE": "PLATE",
          "FACE_EDGE_TYPE": "FACE",
          "DIRECTION": "LZ",
          "FORCES": [-10, 0, 0, 0, 0]
        }
      ]
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 压力荷载 · 以对象形式输入数据 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 命令类型 · 压力荷载: "PRES" | `"CMD"` | String | `"PRES"` | Optional |
| (5) | 单元类型 · 板/平面应力: "PLATE" · 实体: "SOLID" · 平面应变: "PLANE" · 轴对称: "PLANE" · 墙: "PLATE" | `"ELEM_TYPE"` | String | `"PLATE"` | Optional |
| (6) | 压力类型 · 面压力: "FACE" · 边压力: "EDGE" · 实体: "PRES" | `"FACE_EDGE_TYPE"` | String | - | **Required** |
| (7) | 方向 ¹⁾ · 法向: "NORMAL" · 局部 x: "LX" · 局部 y: "LY" · 局部 z: "LZ" · 整体 X: "GX" · 整体 Y: "GY" · 整体 Z: "GZ" · 矢量: "VECTOR" | `"DIRECTION"` | String | `"NORMAL"` | Optional |
| (8) | 矢量 · "DIRECTION" 为 "VECTOR" 时 · [X, Y, Z] | `"VECTORS"` | Array \[Number, 3\] | - | Optional |
| (9) | 投影选项 · 仅限 GX、GY、GZ | `"OPT_PROJECTION"` | Boolean | false | Optional |
| (10) | 单元类型: 实体 · 面 #1: 1 · 面 #2: 2 · 面 #3: 3 · 面 #4: 4 · 面 #5: 5 · 面 #6: 6 单元类型: 板/平面 · 边 #1: 1 · 边 #2: 2 · 边 #3: 3 · 边 #4: 4 | `"EDGE_FACE"` | Integer | - | **Required** |
| **FACE_EDGE_TYPE = "FACE" or "PRES"** | | | | | |
| (11) | [压力类型 "FACE_EDGE_TYPE" 为 "FACE" 或 "PRES" 时] 均布荷载 · [PU, 0, 0, 0, 0] 线性荷载 · [0, P1, P2, P3, P4] | `"FORCES"` | Array \[Number, 5\] | - | **Required** |
| **FACE_EDGE_TYPE = "EDGE"** | | | | | |
| (11) | [压力类型 "FACE_EDGE_TYPE" 为 "EDGE" 时] 均布荷载 · [EPU, 0, 0] 线性荷载 · [0, EP1, EP2] | `"EDGE_LOADS"` | Array \[Number, 3\] | - | **Required** |

> Direction 支持矩阵：

| ELEM_TYPE | FACE_EDGE_TYPE | NORMAL | LX | LY | LZ | GX | GY | GZ | VECTOR |
|---|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| `"PLATE"` | `"FACE"` | - | O | O | O | O | O | O | O |
| `"PLATE"` | `"EDGE"` | O | O | O | O | O | O | O | O |
| `"SOLID"` | `"PRES"` | O | O | O | O | O | O | O | O |
| `"PLANE"` | `"EDGE"` | O | O | O | O | - | - | - | O |

### Python 示例

```python
# 압력 하중 할당 (POST)
pres_data = {
    "Assign": {
        "116": {   # 요소 116번 (Plate 요소)
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "WP",
                    "GROUP_NAME": "",
                    "CMD": "PRES",
                    "ELEM_TYPE": "PLATE",
                    "FACE_EDGE_TYPE": "FACE",
                    "DIRECTION": "NORMAL",   # 면 법선 방향
                    "EDGE_FACE": 1,
                    "FORCES": [-25.0, 0, 0, 0, 0]  # 균일 -25 kN/m²
                }
            ]
        },
        "320": {   # Solid 요소
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "EP",
                    "GROUP_NAME": "",
                    "CMD": "PRES",
                    "ELEM_TYPE": "SOLID",
                    "FACE_EDGE_TYPE": "PRES",
                    "DIRECTION": "NORMAL",
                    "EDGE_FACE": 1,          # Face #1
                    "FORCES": [0, -10, -30, -30, -10]  # 선형 압력
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/PRES", pres_data)

# 조회
all_pres = midas_api("GET", "/db/PRES")

# 삭제
midas_api("DELETE", "/db/PRES", {"Assign": {"116": {}}})
```

<!-- om-fields:35953322434457 -->
**OM 原文补充字段 — Assign Pressure Loads ([35953322434457](https://support.midasuser.com/hc/en-us/articles/35953322434457))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`PSLT_KEY`

<!-- /om-fields -->


---

## 11. /db/PNLD — Define Plane Load Type（定义平面荷载类型）<a id="db-pnld"></a>

> 定义平面荷载类型（点、线、面）。之后用 `/db/PNLA` 分配给单元。

**Input URI:** `{base url}/db/PNLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构（Point Load）

```json
{
  "Assign": {
    "1": {
      "NAME": "Point_examples",
      "DESC": "API_example",
      "LTYPE": "POINT",
      "POINTLOAD": [
        {"X": 0, "Y": 0, "F": -10},
        {"X": 1, "Y": -1, "F": 10.5}
      ],
      "COPY_X": [5, 5, 5],
      "COPY_Y": [3, 3]
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载类型名称 | `"NAME"` | String | - | Required |
| 2 | 说明 | `"DESC"` | String | Blank | Optional |
| 3 | 荷载类型 · 点: "POINT" · 线: "LINE" · 面: "AREA" | `"LTYPE"` | String | - | **Required** |
| 4 | 沿 X 方向复制 | `"COPY_X"` | Array \[Number\] | - | Required |
| 5 | 沿 Y 方向复制 | `"COPY_Y"` | Array \[Number\] | - | Required |
| 6 | 序号（唯一） | `"SEQ"` | Integer | Auto | Optional |
| **LTYPE = "POINT"** | | | | | |
| 7 | [仅限点荷载] 点荷载 · 以对象形式输入数据 | `"POINTLOAD"` | Array \[Object\] | - | **Required** |
| (1) | 点 X | `"X"` | Number | 0 | Optional |
| (2) | 点 Y | `"Y"` | Number | 0 | Optional |
| (3) | 力 | `"F"` | Number | 0 | Optional |
| **LTYPE = "LINE"** | | | | | |
| 7 | 线荷载 | `"LINELOAD"` | Object | - | Required |
| (1) | 均布 (true) / 梯形 (false) | `"bUNIFORM"` | Boolean | true | Optional |
| (2) | [仅限线荷载] X1、X2 坐标 · [X1, X2] | `"X"` | Array \[Number, 2\] | 0 | Optional |
| (3) | [仅限线荷载] Y1、Y2 坐标 · [Y1, Y2] | `"Y"` | Array \[Number, 2\] | 0 | Optional |
| (4) | [仅限线荷载] 力 · 均布: [F1] · 梯形: [F1, F2] | `"F"` | Array \[Number, 2\] | 0 | Optional |
| **LTYPE = "AREA"** | | | | | |
| 7 | 面荷载 | `"AREALOAD"` | Object | - | Required |
| (1) | 均布 (true) / 梯形 (false) | `"bUNIFORM"` | Boolean | false | Optional |
| (2) | [仅限面荷载] 点数 · 3 个点: true · 4 个点: false | `"b3PNT"` | Boolean | false | Optional |
| (3) | [仅限面荷载] X1、X2、X3、X4 坐标 · [X1, X2, X3, X4] | `"X"` | Array \[Number, 4\] | 0 | Optional |
| (4) | [仅限面荷载] Y1、Y2、Y3、Y4 坐标 · [Y1, Y2, Y3, Y4] | `"Y"` | Array \[Number, 4\] | 0 | Optional |
| (5) | [仅限面荷载] 荷载 · 均布: [F1] · 梯形: [F1, F2, F3, F4] | `"LOAD"` | Array \[Number, 4\] | 0 | Optional |

### Python 示例

```python
# 평면 하중 타입 정의 (POST) — 균일 면 하중
pnld_data = {
    "Assign": {
        "1": {
            "NAME": "UniformAreaLoad",
            "DESC": "Uniform load on floor area",
            "LTYPE": "AREA",
            "COPY_X": [0],    # 복사 없음
            "COPY_Y": [0],
            "AREALOAD": {
                "bUNIFORM": True,    # 균일 하중
                "b3PNT": False,      # 4점 정의
                "X": [0, 5, 5, 0],  # 가로 5m
                "Y": [0, 0, 4, 4],  # 세로 4m
                "LOAD": [-5.0, -5.0, -5.0, -5.0]  # -5 kN/m²
            }
        },
        "2": {
            "NAME": "LineLoadOnEdge",
            "DESC": "Line load along beam edge",
            "LTYPE": "LINE",
            "COPY_X": [0],
            "COPY_Y": [0],
            "LINELOAD": {
                "bUNIFORM": True,
                "X": [0, 6],     # X: 0~6m
                "Y": [0, 0],     # Y: 고정
                "F": [-10.0]     # -10 kN/m 균일
            }
        }
    }
}
result = midas_api("POST", "/db/PNLD", pnld_data)

# 조회
all_pnld = midas_api("GET", "/db/PNLD")

# 삭제
midas_api("DELETE", "/db/PNLD", {"Assign": {"2": {}}})
```

---

## 12. /db/PNLA — Assign Plane Loads（分配平面荷载）<a id="db-pnla"></a>

> 将 `/db/PNLD` 中定义的平面荷载类型通过坐标系分配给实际单元。

**Input URI:** `{base url}/db/PNLA`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

```json
{
  "Assign": {
    "1": {
      "LCNAME": "AssignPlaneExample",
      "PNLD_KEY": 1,
      "ELEM_TYPE": "PLATE",
      "POINT_ORIGIN": [18, 2, 0],
      "AXIS_X": [19, 2, 0],
      "AXIS_Y": [19, 3, 0],
      "TOL": 0.0009144,
      "SELECT_TYPE": "ON_PLANE",
      "LOAD_DIR": "GLOBAL_Z",
      "PROJECT_TYPE": "NO"
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| 2 | 荷载组名称 | `"LOAD_GROUP"` | String | - | Required |
| 3 | 已定义的平面荷载 Key | `"PNLD_KEY"` | Integer | - | Required |
| 4 | 单元类型（`"PLATE"` / `"SOLID"`） | `"ELEM_TYPE"` | String | - | Required |
| 5 | 第一点（原点） · [x, y, z] | `"POINT_ORIGIN"` | Array \[Number, 3\] | - | **Required** |
| 6 | 第二点（x 轴上） · [x, y, z] | `"AXIS_X"` | Array \[Number, 3\] | - | **Required** |
| 7 | 第三点（x-y 平面上） · [x, y, z] | `"AXIS_Y"` | Array \[Number, 3\] | - | **Required** |
| 8 | 容差 | `"TOL"` | Number | - | Required |
| 9 | 单元选择（`"ON_PLANE"` / `"IN_GROUP"`） | `"SELECT_TYPE"` | String | - | Required |
| 10 | 荷载方向 · 法向（加载平面）: "NORMAL_PLANE" · 法向（单元）: "NORMAL_ELEM" · 整体 X: "GLOBAL_X" · 整体 Y: "GLOBAL_Y" · 整体 Z: "GLOBAL_Z" | `"LOAD_DIR"` | String | - | **Required** |
| 11 | 投影类型 · 无: "NO" · 荷载方向: "LOAD_DIR" · 加载平面: "LOAD_PLANE" | `"PROJECT_TYPE"` | String | - | **Required** |
| 12 | 说明 | `"DESC"` | String | Blank | Optional |
| **ELEM_TYPE = "PLATE"** | | | | | |
| 13 | 定义加载区域的节点 | `"bDEFINE_NODE"` | Boolean | false | Optional |
| 14 | 加载边界连接节点 | `"CONNECT_NODE"` | Array \[Integer, 15\] | - | Optional |
| **SELECT_TYPE = "IN_GROUP"** | | | | | |
| 13 | 单元组名称 | `"ELEM_GROUP"` | String | - | Optional |
| **ELEM_TYPE = "SOLID"** | | | | | |
| 14 | [单元选择类型 "ELEM_TYPE" 为 "SOLID" 时] 实体面号 (1~6) · 面 #1: 1 · 面 #2: 2 · 面 #3: 3 · 面 #4: 4 · 面 #5: 5 · 面 #6: 6 | `"FACE_NO"` | Integer | - | Optional |

> ⚠️ **2026-09-28 复核 — 原有错误未解决，并发现新错误。** 2026-09-01 的更新已更正 `ELEM_TYPE = "SOLID"` 条件行的 Key 笔误（`"SELECT_TYPE"` → `"ELEM_TYPE"`），但同一行的**说明文字仍为 `Element Select Type`**（原文：`When Element Select Type, "ELEM_TYPE" is "SOLID"`）。同一表的第一个条件行为 `When Element Type, "ELEM_TYPE" is "PLATE"`，是正确的，因此只有这一行的文字尚未改正。
>
> **新的回退 — `SELECT_TYPE = "IN_GROUP"` 条件行的 Key 被污染。** 2026-09-06 时该行为 `When Element Select Type, "SELECT_TYPE" is "IN_GROUP"`，Key 正确地为 `SELECT_TYPE`；但 2026-09-28 复核时**Key 已变为 `"ELEM_TYPE"`**（`When Element Select Type, "ELEM_TYPE" is "IN_GROUP"` — `IN_GROUP` 是 `SELECT_TYPE` 的取值而不是 `ELEM_TYPE` 的取值，语义上不成立）。韩文和英文页面都同样被污染。上表依据实际 Schema 和 Specifications 表第 9 行的说明（`SELECT_TYPE` = Element Selection Type），更正为 `SELECT_TYPE`。

### Python 示例

```python
# 평면 하중 할당 (POST)
pnla_data = {
    "Assign": {
        "1": {
            "LCNAME": "LL",
            "LOAD_GROUP": "LiveLoadGroup",
            "PNLD_KEY": 1,                   # PNLD에서 정의한 키
            "ELEM_TYPE": "PLATE",
            "POINT_ORIGIN": [0.0, 0.0, 3.0], # 하중 평면 원점
            "AXIS_X":       [1.0, 0.0, 3.0], # x축 방향 정의점
            "AXIS_Y":       [1.0, 1.0, 3.0], # x-y 평면 정의점
            "TOL": 0.001,
            "SELECT_TYPE": "ON_PLANE",
            "LOAD_DIR": "GLOBAL_Z",
            "PROJECT_TYPE": "NO",
            "DESC": "3층 바닥 활하중"
        }
    }
}
result = midas_api("POST", "/db/PNLA", pnla_data)

# 조회
all_pnla = midas_api("GET", "/db/PNLA")

# 삭제
midas_api("DELETE", "/db/PNLA", {"Assign": {"1": {}}})
```

---

## 13. /db/FBLD — Define Floor Load Type（定义楼面荷载类型）<a id="db-fbld"></a>

> 定义楼面荷载类型（Floor Load Type），包含各荷载工况的面荷载值。

**Input URI:** `{base url}/db/FBLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

```json
{
  "Assign": {
    "1": {
      "NAME": "Floor_example",
      "DESC": "",
      "ITEM": [
        {"LCNAME": "DC",  "FLOOR_LOAD": 10, "OPT_SUB_BEAM_WEIGHT": true},
        {"LCNAME": "DW",  "FLOOR_LOAD": 20, "OPT_SUB_BEAM_WEIGHT": true}
      ]
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 楼面荷载类型名称 | `"NAME"` | String | - | Required |
| 2 | 说明 | `"DESC"` | String | Blank | Optional |
| 3 | 楼面荷载 · 以对象形式输入数据 | `"ITEM"` | Array \[Object\] | - | **Required** |
| (1) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (2) | 楼面荷载 | `"FLOOR_LOAD"` | Number | - | **Required** |
| (3) | 考虑次梁自重 | `"OPT_SUB_BEAM_WEIGHT"` | Boolean | false | Optional |

### Python 示例

```python
# 바닥 하중 타입 정의 (POST)
fbld_data = {
    "Assign": {
        "1": {
            "NAME": "TypicalFloor",
            "DESC": "일반 층 사하중 + 활하중",
            "ITEM": [
                {"LCNAME": "DL", "FLOOR_LOAD": 4.0,  "OPT_SUB_BEAM_WEIGHT": True},
                {"LCNAME": "LL", "FLOOR_LOAD": 2.5,  "OPT_SUB_BEAM_WEIGHT": False},
            ]
        },
        "2": {
            "NAME": "RoofFloor",
            "DESC": "옥상 하중",
            "ITEM": [
                {"LCNAME": "DL", "FLOOR_LOAD": 3.5,  "OPT_SUB_BEAM_WEIGHT": True},
                {"LCNAME": "LL", "FLOOR_LOAD": 1.0,  "OPT_SUB_BEAM_WEIGHT": False},
                {"LCNAME": "S",  "FLOOR_LOAD": 0.5,  "OPT_SUB_BEAM_WEIGHT": False},
            ]
        }
    }
}
result = midas_api("POST", "/db/FBLD", fbld_data)

# 조회
all_fbld = midas_api("GET", "/db/FBLD")

# 삭제
midas_api("DELETE", "/db/FBLD", {"Assign": {"2": {}}})
```

---

## 14. /db/FBLA — Assign Floor Loads（分配楼面荷载）<a id="db-fbla"></a>

> 将 `/db/FBLD` 中定义的楼面荷载类型分配给由节点围成的区域。

**Input URI:** `{base url}/db/FBLA`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构（One-Way 分配）

```json
{
  "Assign": {
    "1": {
      "FLOOR_LOAD_TYPE_NAME": "Floor_example",
      "FLOOR_DIST_TYPE": 1,
      "LOAD_ANGLE": 0,
      "SUB_BEAM_NUM": 2,
      "SUB_BEAM_ANGLE": 90,
      "UNIT_SELF_WEIGHT": 10,
      "DIR": "GZ",
      "OPT_PROJECTION": false,
      "DESC": "",
      "OPT_EXCLUDE_INNER_ELEM_AREA": true,
      "GROUP_NAME": "LoadGroup2",
      "NODES": [508, 509, 511, 510]
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 楼面荷载类型名称 | `"FLOOR_LOAD_TYPE_NAME"` | String | - | Required |
| 2 | 分配类型 · 单向: 1 · 双向: 2 · 多边形-形心: 3 · 多边形-边长: 4 | `"FLOOR_DIST_TYPE"` | Integer | - | **Required** |
| 3 | 荷载方向 · 局部 x: "LX" · 局部 y: "LY" · 局部 z: "LZ" · 整体 X: "GX" · 整体 Y: "GY" · 整体 Z: "GZ" | `"DIR"` | String | `"LX"` | Optional |
| 4 | 投影（布尔值） | `"OPT_PROJECTION"` | Boolean | false | Optional |
| 5 | 说明 | `"DESC"` | String | Blank | Optional |
| 6 | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| 7 | 定义加载区域的节点 | `"NODES"` | Array \[Integer\] | - | Required |
| **FLOOR_DIST_TYPE = 1** | | | | | |
| 8 | [分配类型 "FLOOR_DIST_TYPE" 为 1 时] 荷载角度(A1) | `"LOAD_ANGLE"` | Number | 0 | Optional |
| **FLOOR_DIST_TYPE = 2** | | | | | |
| 8 | [分配类型 "FLOOR_DIST_TYPE" 为 2 时] 允许多边形类型单位角度 | `"OPT_ALLOW_POLYGON_TYPE_UNIT_AREA"` | Boolean | false | Optional |
| **FLOOR_DIST_TYPE = 1 or 2** | | | | | |
| 9 | 排除区域内部单元 | `"OPT_EXCLUDE_INNER_ELEM_AREA"` | Boolean | false | Optional |
| 10 | 次梁数量 | `"SUB_BEAM_NUM"` | Integer | 0 | Optional |
| 11 | 次梁角度 (A2) | `"SUB_BEAM_ANGLE"` | Number | 0 | Optional |
| 12 | 单位自重 | `"UNIT_SELF_WEIGHT"` | Number | 0 | Optional |

### Python 示例

```python
# 바닥 하중 할당 (POST)
fbla_data = {
    "Assign": {
        "1": {
            "FLOOR_LOAD_TYPE_NAME": "TypicalFloor",  # FBLD에서 정의한 이름
            "FLOOR_DIST_TYPE": 2,    # Two Way 배분
            "DIR": "GZ",
            "OPT_PROJECTION": False,
            "DESC": "3층 바닥 영역",
            "GROUP_NAME": "FloorLoads",
            "NODES": [101, 102, 103, 104],  # 바닥 영역 노드
            "SUB_BEAM_NUM": 0,
            "UNIT_SELF_WEIGHT": 0.0
        },
        "2": {
            "FLOOR_LOAD_TYPE_NAME": "RoofFloor",
            "FLOOR_DIST_TYPE": 3,    # Polygon-Centroid
            "DIR": "GZ",
            "OPT_PROJECTION": False,
            "DESC": "옥상 영역",
            "GROUP_NAME": "RoofLoads",
            "NODES": [201, 202, 203, 204, 205]
        }
    }
}
result = midas_api("POST", "/db/FBLA", fbla_data)

# 조회
all_fbla = midas_api("GET", "/db/FBLA")

# 삭제
midas_api("DELETE", "/db/FBLA", {"Assign": {"2": {}}})
```

<!-- om-fields:35953653792665 -->
**OM 原文补充字段 — Assign Floor Loads ([35953653792665](https://support.midasuser.com/hc/en-us/articles/35953653792665))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 12 | [When Distribution Type, "FLOOR_DIST_TYPE" is 1 or 2] Unit Self Weight | `"UNIT_SELF_WIEGHT"` | Number | 0 | Optional |

<!-- /om-fields -->


---

## 15. /db/FMLD — Finishing Material Loads（装饰材料荷载）<a id="db-fmld"></a>

> 定义柱/梁单元周围的装饰材料荷载（Finishing Material Load）。键（key）为**单元号**。

**Input URI:** `{base url}/db/FMLD`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

```json
{
  "Assign": {
    "448": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "FMLD_examples",
          "GROUP_NAME": "LoadGroups",
          "COVERING_TYPE": "ENVELOP",
          "COVERING_RANGE": ["HALF", "HALF", "FULL", "FULL"],
          "THICKNESS": 0.2,
          "DENSITY": 24.5,
          "DIR": "GZ",
          "SCALE_FACTOR": 1.0
        }
      ]
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 装饰材料荷载 · 以对象形式输入数据 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 序号 | `"ID"` | Integer | 0 | Optional |
| (2) | 荷载工况名称 | `"LCNAME"` | String | - | Required |
| (3) | 荷载组名称 | `"GROUP_NAME"` | String | Blank | Optional |
| (4) | 覆盖类型 · 包覆: "ENVELOP" · 填充: "FILL" · 环绕: "SURROUND" | `"COVERING_TYPE"` | String | `"ENVELOP"` | Optional |
| (5) | 覆盖范围 · 全部: "FULL" · 一半: "HALF" · [+x 方向面, -y 方向面, -x 方向面, +y 方向面] | `"COVERING_RANGE"` | Array \[String, 4\] | - | **Required** |
| (6) | 覆盖厚度 (d) | `"THICKNESS"` | Number | 0 | Optional |
| (7) | 填充材料属性（密度） | `"DENSITY"` | Number | 0 | Optional |
| (8) | 方向 · 整体 X: "GX" · 整体 Y: "GY" · 整体 Z: "GZ" | `"DIR"` | String | `"GZ"` | Optional |
| (9) | 比例系数 | `"SCALE_FACTOR"` | Number | 0 | Required |

### Python 示例

```python
# 마감재 하중 정의 (POST)
fmld_data = {
    "Assign": {
        "200": {   # 요소 200번 (기둥)
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "DL",
                    "GROUP_NAME": "",
                    "COVERING_TYPE": "ENVELOP",   # 외피형
                    "COVERING_RANGE": ["FULL", "FULL", "FULL", "FULL"],  # 4면 전체
                    "THICKNESS": 0.05,     # 50mm 마감재
                    "DENSITY": 20.0,       # 20 kN/m³
                    "DIR": "GZ",
                    "SCALE_FACTOR": 1.0
                }
            ]
        }
    }
}
result = midas_api("POST", "/db/FMLD", fmld_data)

# 조회
all_fmld = midas_api("GET", "/db/FMLD")

# 삭제
midas_api("DELETE", "/db/FMLD", {"Assign": {"200": {}}})
```

---

## 16. /db/POSP — Parameter of Soil Properties（土体特性参数）<a id="db-posp"></a>

> ⚠️ 对照官方表格及英文、韩文原文后，保留以下写法。
> - `ITEMS` 类型（本文 `Array [Object]`，官方表 `Arrary [Object]`）— 官方表中的 Arrary 为拼写错误，同一文章的请求示例使用对象数组。

> 定义土压力计算所用的地基特性参数。

**Input URI:** `{base url}/db/POSP`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

```json
{
  "Assign": {
    "1": {
      "NAME": "Soil-1",
      "DESC": "",
      "OPT_USE_N": false,
      "GROUND_LEVEL": 6,
      "BEDROCK_LEVEL": -21,
      "FOOTING_LEVEL": -17.5,
      "ITEMS": [
        {"HEIGHT": 7,  "ANGLE_OR_N": 30, "DENSITY": 17, "VS": 160, "KH": 11449, "DISP": 0.001},
        {"HEIGHT": 1,  "ANGLE_OR_N": 30, "DENSITY": 17, "VS": 160, "KH": 11449, "DISP": 0.001}
      ]
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 土体特性参数名称 | `"NAME"` | String | - | **Required** |
| 2 | 说明 | `"DESC"` | String | Blank | Optional |
| 3 | 使用 N 值 · True : 使用土的 N 值 · False : 使用土的内摩擦角 | `"OPT_USE_N"` | Number | false | Optional |
| 4 | 地表标高 | `"GROUND_LEVEL"` | Number | - | **Required** |
| 5 | 基岩标高 | `"BEDROCK_LEVEL"` | Number | - | Required |
| 6 | 基础底面标高 | `"FOOTING_LEVEL"` | Number | - | **Required** |
| 7 | 土体特性 · 以对象形式输入数据 | `"ITEMS"` | Array \[Object\] | - | **Required** |
| (1) | 土层厚度 | `"HEIGHT"` | Number | - | **Required** |
| (2) | 土的内摩擦角或 N 值 | `"ANGLE_OR_N"` | Number | - | **Required** |
| (3) | 土的单位体积重量 | `"DENSITY"` | Number | - | **Required** |
| (4) | 剪切波速 | `"VS"` | Number | - | Required |
| (5) | 水平地基反力系数 | `"KH"` | Number | - | **Required** |
| (6) | 相对位移 | `"DISP"` | Number | - | Required |

### Python 示例

```python
# 지반 특성 파라미터 정의 (POST)
posp_data = {
    "Assign": {
        "1": {
            "NAME": "SiteA-Soil",
            "DESC": "A 부지 지반 특성",
            "OPT_USE_N": False,       # 내부마찰각 기준
            "GROUND_LEVEL": 0.0,      # GL±0
            "BEDROCK_LEVEL": -25.0,   # 기반암 GL-25m
            "FOOTING_LEVEL": -10.0,   # 기초저면 GL-10m
            "ITEMS": [
                # [층두께, 내부마찰각(°), 단위중량(kN/m³), 전단파속도, 수평지반반력계수, 상대변위]
                {"HEIGHT": 5.0,  "ANGLE_OR_N": 28, "DENSITY": 17.0, "VS": 150, "KH": 10000, "DISP": 0.001},
                {"HEIGHT": 5.0,  "ANGLE_OR_N": 32, "DENSITY": 18.0, "VS": 200, "KH": 20000, "DISP": 0.001},
                {"HEIGHT": 15.0, "ANGLE_OR_N": 35, "DENSITY": 19.0, "VS": 300, "KH": 50000, "DISP": 0.001},
            ]
        }
    }
}
result = midas_api("POST", "/db/POSP", posp_data)

# 조회
all_posp = midas_api("GET", "/db/POSP")

# 삭제
midas_api("DELETE", "/db/POSP", {"Assign": {"1": {}}})
```

---

## 17. /db/EPST — Static Earth Pressure（静止土压力）<a id="db-epst"></a>

> ⚠️ 对照官方表格及英文、韩文原文后，保留以下写法。
> - `DIR` 类型（本文 `String`，官方表 `Stringr`）— 官方 Value 类型的拼写或括号有误。依据同一文章的 Schema 和请求示例补充。
> - `EP_TYPE` 类型（本文 `String`，官方表 `Number`）— 官方文章 49511059178521 的请求示例「Import to Json」中 `Assign.1.EP_TYPE` 使用 `"AT_REST"`（string）。

> 计算静止土压力并施加到墙体单元上。

**Input URI:** `{base url}/db/EPST`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

```json
{
  "Assign": {
    "1": {
      "LOADCASE": "HsX(+)",
      "DIR": "XY",
      "ANGLE": 0,
      "IN_PT": [5000, 0, 0],
      "SF": 1,
      "EP_TYPE": "AT_REST",
      "SURCHARGE_LOAD": 16,
      "WATER_LEVEL": -4.7,
      "SOIL_PROP": "Soil-1",
      "SEL_TYPE": "GRUP",
      "ELEM_TYPE": "FRAME",
      "LOADING_AREA_GROUP": 1,
      "PRES_PROFILE_ITEMS": [
        {"LEVEL": 6,   "SOIL_PRES": 8,   "ADD_PRES": 0},
        {"LEVEL": -1,  "SOIL_PRES": 12,  "ADD_PRES": 0}
      ]
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载工况名称 | `"LOADCASE"` | String | - | Required |
| 2 | 荷载方向（`"XY"` / `"NORMAL"`） | `"DIR"` | String | `"XY"` | Optional |
| 3 | 静止土压力角度 | `"ANGLE"` | Number | - | Required |
| 4 | 内部点 | `"IN_PT"` | Array \[Number\] | - | Optional |
| 5 | 比例系数 | `"SF"` | Number | - | Required |
| 6 | 土压力类型（`"AT_REST"` / `"ACTIVE"`） | `"EP_TYPE"` | String | - | Required |
| 7 | 超载 | `"SURCHARGE_LOAD"` | Number | - | Required |
| 8 | 水位 | `"WATER_LEVEL"` | Number | - | Required |
| 9 | 土体特性名称 | `"SOIL_PROP"` | String | - | Required |
| 10 | 选择类型（`"GRUP"` / `"ELEMENT"`） | `"SEL_TYPE"` | String | - | Required |
| 11 | 单元类型（`"FRAME"` / `"PLANAR"`） | `"ELEM_TYPE"` | String | - | Required |
| 12 | 节点列表 | `"NODE_LIST"` | Array(Integer) | - | Optional |
| 13 | 单元列表 | `"ELEM_LIST"` | Array(Integer) | - | Optional |
| 14 | 加载区域组名称 | `"LOADING_AREA_GROUP"` | Integer | - | Optional |
| 15 | 压力分布项 | `"PRES_PROFILE_ITEMS"` | Array(Object) | - | Optional |
| (1) | 压力分布点标高 | `"LEVEL"` | Number | - | Required |
| (2) | 该标高处的土压力 | `"SOIL_PRES"` | Number | - | Required |
| (3) | 该标高处的附加压力 | `"ADD_PRES"` | Number | - | Required |

### Python 示例

```python
# 정적 토압 부가 (POST)
epst_data = {
    "Assign": {
        "1": {
            "LOADCASE": "EP",
            "DIR": "XY",
            "ANGLE": 0.0,
            "IN_PT": [0, 0, 0],
            "SF": 1.0,
            "EP_TYPE": "AT_REST",         # 정지 토압
            "SURCHARGE_LOAD": 10.0,       # 상재하중 10 kN/m²
            "WATER_LEVEL": -5.0,          # 지하수위 GL-5m
            "SOIL_PROP": "SiteA-Soil",    # POSP에서 정의
            "SEL_TYPE": "ELEMENT",
            "ELEM_TYPE": "FRAME",
            "ELEM_LIST": [501, 502, 503, 504],  # 대상 요소
            "PRES_PROFILE_ITEMS": [
                {"LEVEL": 0.0,  "SOIL_PRES": 0.0,  "ADD_PRES": 5.0},
                {"LEVEL": -5.0, "SOIL_PRES": 42.5, "ADD_PRES": 5.0},
                {"LEVEL": -10.0,"SOIL_PRES": 90.0, "ADD_PRES": 5.0},
            ]
        }
    }
}
result = midas_api("POST", "/db/EPST", epst_data)

# 조회
all_epst = midas_api("GET", "/db/EPST")

# 삭제
midas_api("DELETE", "/db/EPST", {"Assign": {"1": {}}})
```

---

## 18. /db/EPSE — Seismic Earth Pressure（地震土压力）<a id="db-epse"></a>

> ⚠️ 对照官方表格及英文、韩文原文后，保留以下写法。
> - `DIR` 类型（本文 `String`，官方表 `Stringr`）— 官方 Value 类型的拼写或括号有误。依据同一文章的 Schema 和请求示例补充。

> 计算地震时的动土压力并施加到墙体单元上。

**Input URI:** `{base url}/db/EPSE`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

```json
{
  "Assign": {
    "1": {
      "LOADCASE": "HaX(+)",
      "DIR": "XY",
      "ANGLE": 0,
      "IN_PT": [0, 0, 0],
      "SF": 1,
      "CODE": "KDS(41-17-00:2019)",
      "SEIS_LOAD": "KDS(2019)",
      "LAYER_PARAM": "SINGLE",
      "LAYER_LV": 0,
      "SOIL_PROP": "Soil-1",
      "SEL_TYPE": "ELEMENT",
      "ELEM_TYPE": "PLANAR",
      "NODE_LIST": [3461, 3831, 4856, 5597],
      "ELEM_LIST": [18451],
      "PRES_PROFILE_ITEMS": []
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 荷载工况名称 | `"LOADCASE"` | String | - | Required |
| 2 | 荷载方向 · "XY" : 沿水平方向施加荷载 · "NORMAL" : 垂直于表面施加荷载 | `"DIR"` | String | `"XY"` | Optional |
| 3 | 地震土压力角度 | `"ANGLE"` | Number | 0 | Optional |
| 4 | 内部点 | `"IN_PT"` | Number | - | Optional |
| 5 | 比例系数 | `"SF"` | Number | - | Optional |
| 6 | 设计规范 | `"CODE"` | String | - | Optional |
| 7 | 地震荷载规范 | `"SEIS_LOAD"` | String | - | **Required** |
| 8 | 土层参数 · "SINGLE" :按单层计算地基位移。 · "DOUBLE" :按两层计算地基位移。 | `"LAYER_PARAM"` | String | `"SINGLE"` | Optional |
| 9 | 第二土层标高（用于 Double Cosine 方法） | `"LAYER_LV"` | Number | 0 | Optional |
| 10 | 土体特性参数 | `"SOIL_PROP"` | String | - | **Required** |
| 11 | 选择类型 · GROUP: 使用加载区域平面的区域组 · ELEMENT: 使用所选边界单元 | `"SEL_TYPE"` | String | - | **Required** |
| 12 | 单元类型 · FRAME: 将荷载施加到框架节点 · PLANAR: 将荷载施加到平面单元节点 | `"ELEM_TYPE"` | String | `"ELEM"` | Optional |
| 13 | 节点列表 | `"NODE_LIST"` | Array \[Integer\] | - | Optional |
| 14 | 单元列表 | `"ELEM_LIST"` | Array(Integer) | - | Optional |
| 15 | 加载区域组名称 | `"LOADING_AREA_GROUP"` | Integer | - | Optional |
| 16 | 压力分布项 | `"PRES_PROFILE_ITEMS"` | Array(Object) | - | Optional |
| (1) | 标高 | `"LEVEL"` | Number | - | Required |
| (2) | 水平系数 KH | `"KH"` | Number | - | Required |
| (3) | 相对位移 | `"REL_DISP"` | Number | - | Required |
| (4) | 地震压力 | `"SEIS_PRES"` | Number | - | Required |
| (5) | 附加压力 | `"ADD_PRES"` | Number | - | Optional |

### Python 示例

```python
# 지진 토압 부가 (POST)
epse_data = {
    "Assign": {
        "1": {
            "LOADCASE": "EEP",             # 지진 토압 하중 케이스
            "DIR": "XY",
            "ANGLE": 0.0,
            "IN_PT": [0, 0, 0],
            "SF": 1.0,
            "CODE": "KDS(41-17-00:2019)",
            "SEIS_LOAD": "KDS(2019)",       # POSL에서 정의한 이름
            "LAYER_PARAM": "SINGLE",
            "LAYER_LV": 0.0,
            "SOIL_PROP": "SiteA-Soil",
            "SEL_TYPE": "ELEMENT",
            "ELEM_TYPE": "FRAME",
            "ELEM_LIST": [501, 502, 503],
            "PRES_PROFILE_ITEMS": [
                {"LEVEL": 0.0,  "KH": 0.15, "REL_DISP": 0.01, "SEIS_PRES": 12.5, "ADD_PRES": 0.0},
                {"LEVEL": -10.0,"KH": 0.15, "REL_DISP": 0.01, "SEIS_PRES": 37.5, "ADD_PRES": 0.0},
            ]
        }
    }
}
result = midas_api("POST", "/db/EPSE", epse_data)

# 조회
all_epse = midas_api("GET", "/db/EPSE")

# 삭제
midas_api("DELETE", "/db/EPSE", {"Assign": {"1": {}}})
```

---

## 19. /db/POSL — Parameter of Seismic Loads（地震荷载参数）<a id="db-posl"></a>

> 定义计算静力地震荷载所需的地震荷载参数（基于 KDS 41-17-00:2019）。

**Input URI:** `{base url}/db/POSL`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 请求体结构

```json
{
  "Assign": {
    "1": {
      "NAME": "KDS(2019)",
      "CODE": "KDS(41-17-00:2019)",
      "METHOD": "RES_DISP",
      "SZ": "1",
      "EPA": 0.22,
      "SC": "S1",
      "FA": 1.12,
      "FV": 0.84,
      "SDS": 0.41066666666666674,
      "SD1": 0.12319999999999999,
      "USER_GROUP": "1",
      "IF": 1.2,
      "RMF": 3
    }
  }
}
```

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 地震参数名称 | `"NAME"` | String | - | **Required** |
| 2 | 地震荷载规范 | `"CODE"` | String | - | Optional |
| 3 | 地震计算方法 · RES_DISP: 反应位移法 · EQV_STATIC: 等效静力法 | `"METHOD"` | String | - | Optional |
| 4 | 地震分区 | `"SZ"` | String | - | Required |
| 5 | 有效峰值地面加速度 | `"EPA"` | Number | - | Required |
| 6 | 场地类别 | `"SC"` | String | - | Required |
| 7 | 短周期场地系数 | `"FA"` | Number | - | **Required** |
| 8 | 长周期场地系数 | `"FV"` | Number | - | Required |
| 9 | 短周期设计谱加速度 | `"SDS"` | Number | - | Required |
| 10 | 1 秒周期设计谱加速度 | `"SD1"` | Number | - | Required |
| 11 | 抗震设防分类 | `"USER_GROUP"` | String | - | Optional |
| 12 | 重要性系数 | `"IF"` | Number | - | Required |
| 13 | 地震反应修正系数 | `"RMF"` | Number | - | Required |

> ⚠️ 官方 Specifications 表将 `FV` 的说明写为 `Soil layer thickness`、必填栏写为 `Requirel`，将 `SDS`·`SD1`·`IF`·`RMF` 的必填栏写为 `Require`，`USER_GROUP` 的必填栏为空。同一文章的 Schema 将 `FV` 写作 `Fv`，且紧邻的前一行是 `Short-period site coefficient`(Fa)，因此判断 `FV` 的说明为笔误，保留原有说明。必填栏按笔误处理，写为 `Required`/`Optional`。

### Python 示例

```python
# 지진 하중 파라미터 정의 (POST) — KDS 41-17-00:2019
posl_data = {
    "Assign": {
        "1": {
            "NAME": "KDS2019",
            "CODE": "KDS(41-17-00:2019)",
            "METHOD": "EQV_STATIC",    # 등가정적법
            "SZ": "1",                 # 지진구역 I
            "EPA": 0.22,               # 유효지반가속도
            "SC": "S2",                # 지반종류 (S2)
            "FA": 1.0,                 # 단주기 지반 증폭계수
            "FV": 1.4,                 # 장주기 지반 증폭계수
            "SDS": 0.2933,             # 단주기 설계스펙트럼
            "SD1": 0.1467,             # 1초 설계스펙트럼
            "USER_GROUP": "1",         # 내진등급 I
            "IF": 1.5,                 # 중요도 계수
            "RMF": 3.0                 # 반응수정계수
        }
    }
}
result = midas_api("POST", "/db/POSL", posl_data)

# 조회
all_posl = midas_api("GET", "/db/POSL")

# 삭제
midas_api("DELETE", "/db/POSL", {"Assign": {"1": {}}})
```

<!-- om-fields:49511410691609 -->
**OM 原文补充字段 — Parameter of Seismic Loads ([49511410691609](https://support.midasuser.com/hc/en-us/articles/49511410691609))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`CALC_OPT`

<!-- /om-fields -->


---

## 20. /db/SWIND — Static Wind Load（静力风荷载）<a id="db-swind"></a>

> 定义基于 KDS 41-12:2022 的静力风荷载。根据 `INPUT_METHOD` 选择 Simplified / General / Vortex Shedding 方法。将 `WIND_CODE` 设为 `"USER TYPE"` 时，也可以直接输入各楼层的风压（参见下文 ADDITIONAL）。

**Input URI:** `{base url}/db/SWIND`  
**Active Methods:** `POST, GET, PUT, DELETE`

> **注意：** URL 路径中使用 `DB/SWIND`（大写）。

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 风荷载规范（`"KDS(41-12: 2022)"`） | `"WIND_CODE"` | string (enum) | - | Required |
| 2 | 可选说明。 | `"DESC"` | string | `""` | Optional |
| 3 | X 方向比例系数。 | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 4 | Y 方向比例系数。 | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 5 | KDS(41-12:2022) 风荷载参数。 | `"PARAMETERS"` | object | - | **Required** |
| (1) | KDS(41-12:2022) 风荷载参数的输入方法。 · 0 : 简化方法 · 1 : 一般方法 · 2 : 一般方法 - 涡激振动 | `"INPUT_METHOD"` | integer (enum) | - | **Required** |
| **INPUT_METHOD = 0 (Simplified)** | | | | | |
| | 基本风速 | `"WIND_SPEED"` | number | - | Required |
| | 屋顶高度 | `"ROOF_HEIGHT"` | number | system | Optional |
| | [INPUT_METHOD = 0 时] 暴露系数。 | `"CE"` | number | 1 | Optional |
| **INPUT_METHOD = 1 (General)** | | | | | |
| | [INPUT_METHOD = 1 时] 地面粗糙度类别。 · 0 : A · 1 : B · 2 : C · 3 : D | `"EXP_CATEGORY"` | integer (enum) | - | **Required** |
| | 基本风速 | `"WIND_SPEED"` | number | - | Required |
| | [INPUT_METHOD = 1 时] 重要性系数。 | `"IMPORTANCE_FACTOR"` | number | - | **Required** |
| | 屋顶高度 | `"ROOF_HEIGHT"` | number | system | Optional |
| | [INPUT_METHOD = 1 时] 可选的地形效应。 | `"TOPOGRAPHIC_EFFECT"` | object | - | Optional |
| a | 使用地形效应 | `"OPT_USE"` | boolean | false | Optional |
| a | [TOPOGRAPHIC_EFFECT.OPT_USE = true 时] 地形系数。 | `"KZT"` | number | - | Conditional |
| | [TOPOGRAPHIC_EFFECT.OPT_USE = true 时] X 方向的方向系数。 | `"DIRECTION_FACTOR_X"` | number | 1 | Optional |
| | [TOPOGRAPHIC_EFFECT.OPT_USE = true 时] Y 方向的方向系数。 | `"DIRECTION_FACTOR_Y"` | number | 1 | Optional |
| | [TOPOGRAPHIC_EFFECT.OPT_USE = true 时] 刚度分类。 | `"RIGIDITY"` | integer | - | **Required** |
| | [TOPOGRAPHIC_EFFECT.OPT_USE = true 时] X 方向阵风系数。 | `"GUST_FACTOR_X"` | number | - | **Required** |
| | [TOPOGRAPHIC_EFFECT.OPT_USE = true 时] Y 方向阵风系数。 | `"GUST_FACTOR_Y"` | number | - | **Required** |
| | 风力系数 | `"FORCE_COEF"` | object | - | Optional |
| a | 使用用户定义风力系数 | `"OPT_USE"` | boolean | false | Optional |
| a | [FORCE_COEF.OPT_USE = true 时] 风力系数值。 | `"FORCE_COEF"` | number | - | Conditional |
| | [FORCE_COEF.OPT_USE = true 时] 建筑类型。 · 0 : 中低层建筑 · 1 : 高层建筑 | `"BUILDING_TYPE"` | integer (enum) | - | Optional |
| | [FORCE_COEF.OPT_USE = true 时] 条件振动参数。 | `"VIBRATION_PARAMS"` | object | - | Optional |
| a | [FORCE_COEF.OPT_USE = true 时] 横风向振动选项。 | `"ACROSS_WIND"` | boolean | false | Optional |
| b | [FORCE_COEF.OPT_USE = true 时] 扭转风振动选项。 | `"TORSIONAL_WIND"` | boolean | false | Optional |
| c | [FORCE_COEF.OPT_USE = true 时] 风响应选项。 | `"WIND_RESPONSE"` | boolean | false | Optional |
| d | [FORCE_COEF.OPT_USE = true 时] 建筑 X 向长度。 | `"BL_X"` | number | - | **Required** |
| e | [FORCE_COEF.OPT_USE = true 时] 建筑 Y 向长度。 | `"BL_Y"` | number | - | **Required** |
| f | [FORCE_COEF.OPT_USE = true 时] X 方向自振频率。 | `"NO_X"` | number | - | **Required** |
| g | [FORCE_COEF.OPT_USE = true 时] Y 方向自振频率。 | `"NO_Y"` | number | - | **Required** |
| h | [FORCE_COEF.OPT_USE = true 时] 扭转自振频率。 | `"NO_T"` | number | - | **Required** |
| i | [FORCE_COEF.OPT_USE = true 时] 质量。 | `"M"` | number | system | Optional |
| j | [FORCE_COEF.OPT_USE = true 时] X 方向质量。 | `"MX"` | number | system | Optional |
| k | [FORCE_COEF.OPT_USE = true 时] Y 方向质量。 | `"MY"` | number | system | Optional |
| l | [FORCE_COEF.OPT_USE = true 时] 质量惯性矩。 | `"MI"` | number | system | Optional |
| m | [FORCE_COEF.OPT_USE = true 时] 阻尼比。 | `"ZF"` | number | - | **Required** |
| n | [FORCE_COEF.OPT_USE = true 时] 振型系数。 | `"VIBRATION_MODE"` | number | - | **Required** |
| **INPUT_METHOD = 2 (General + Vortex Shedding)** | | | | | |
| | 屋顶高度 | `"ROOF_HEIGHT"` | number | system | Optional |
| | [INPUT_METHOD = 2 时] 涡激振动参数 DM。 | `"DM"` | number | - | **Required** |
| | [INPUT_METHOD = 2 时] 涡激振动参数 DB。 | `"DB"` | number | - | **Required** |
| | [INPUT_METHOD = 2 时] 涡激振动验算用自振频率。 | `"N"` | number | - | **Required** |
| | 涡激振动验算用质量 | `"M"` | number | system | Optional |
| | 涡激振动阻尼比 | `"ZF"` | number | - | Required |
| 6 | 各楼层附加风荷载列表。 | `"ADDITIONAL_LOAD"` | array \[object\] | - | Optional |
| (1) | 楼层名称 | `"STORY_NAME"` | string | - | Required |
| (2) | X 方向附加顺风向荷载。 | `"ALONG_X"` | number | - | Optional |
| (3) | Y 方向附加顺风向荷载。 | `"ALONG_Y"` | number | - | Optional |
| (4) | X 方向附加横风向荷载。 | `"ACROSS_X"` | number | - | Optional |
| (5) | Y 方向附加横风向荷载。 | `"ACROSS_Y"` | number | - | Optional |
| (6) | 附加扭转风荷载 RZ。 | `"TORSIONAL_RZ"` | number | - | Optional |
| (7) | X 方向附加扭转风荷载 RZ。 | `"TORSIONAL_RZ_X"` | number | - | Optional |
| (8) | Y 方向附加扭转风荷载 RZ。 | `"TORSIONAL_RZ_Y"` | number | - | Optional |

### Python 示例

```python
# 정적 풍하중 정의 (POST) — INPUT_METHOD=0: Simplified
swind_simplified = {
    "Assign": {
        "1": {
            "WIND_CODE": "KDS(41-12: 2022)",
            "DESC": "Simplified Method",
            "SCALE_FACTOR_X": 1.0,
            "SCALE_FACTOR_Y": 1.0,
            "PARAMETERS": {
                "INPUT_METHOD": 0,          # Simplified Method
                "WIND_SPEED": 30.0,         # 기본풍속 30 m/s
                "ROOF_HEIGHT": 45.0,        # 건물 높이 45m
                "CE": 1.0                   # 노출계수
            }
        }
    }
}
result = midas_api("POST", "/db/SWIND", swind_simplified)

# General Method (INPUT_METHOD=1)
swind_general = {
    "Assign": {
        "2": {
            "WIND_CODE": "KDS(41-12: 2022)",
            "DESC": "General Method",
            "SCALE_FACTOR_X": 1.0,
            "SCALE_FACTOR_Y": 1.0,
            "PARAMETERS": {
                "INPUT_METHOD": 1,
                "EXP_CATEGORY": 1,          # 노출범주 B
                "WIND_SPEED": 30.0,
                "IMPORTANCE_FACTOR": 1.1,
                "ROOF_HEIGHT": 45.0,
                "TOPOGRAPHIC_EFFECT": {"OPT_USE": False},
                "DIRECTION_FACTOR_X": 1.0,
                "DIRECTION_FACTOR_Y": 1.0,
                "RIGIDITY": 1,              # 강성 분류
                "GUST_FACTOR_X": 1.8,
                "GUST_FACTOR_Y": 1.8,
                "BUILDING_TYPE": 1          # 고층 건물
            }
        }
    }
}
midas_api("POST", "/db/SWIND", swind_general)

# 조회
all_swind = midas_api("GET", "/db/SWIND")

# 삭제
midas_api("DELETE", "/db/SWIND", {"Assign": {"1": {}}})
```

### ADDITIONAL — `WIND_CODE = "USER TYPE"` 变体（2026-08-07 官方更新）<a id="additional-wind-code-user-type"></a>

> 不使用 KDS(41-12:2022) 计算公式，而是直接输入各楼层风压的方式。将 `WIND_CODE` 设为 `"USER TYPE"` 时，使用 `STORY_WIND_PRESSURE` 数组代替上文的 `PARAMETERS` 对象。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 风荷载规范。 | `"WIND_CODE"` | string (enum) | - | **Required** |
| 2 | 可选说明。 | `"DESC"` | string | `""` | Optional |
| 3 | X 方向风荷载偏心选项。 · 0 : 正向 · 1 : 负向 · 2 : 无 | `"WIND_ECCEN_X"` | integer (enum) | `2` | Optional |
| 4 | Y 方向风荷载偏心选项。 · 0 : 正向 · 1 : 负向 · 2 : 无 | `"WIND_ECCEN_Y"` | integer (enum) | `2` | Optional |
| 5 | X 方向比例系数。 | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 6 | Y 方向比例系数。 | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 7 | 用户定义的各楼层风压列表。 | `"STORY_WIND_PRESSURE"` | array [object] | - | **Required** |
| (1) | 楼层名称。 | `"STORY_NAME"` | string | - | **Required** |
| (2) | 用户定义的 X 方向风压。 | `"PRESS_X"` | number | - | **Required** |
| (3) | 用户定义的 Y 方向风压。 | `"PRESS_Y"` | number | - | **Required** |
| 8 | 各楼层附加风荷载列表。 | `"ADDITIONAL_LOAD"` | array [object] | - | Optional |
| (1) | 楼层名称。 | `"STORY_NAME"` | string | - | **Required** |
| (2) | X 方向附加顺风向荷载。 | `"ALONG_X"` | number | - | Optional |
| (3) | Y 方向附加顺风向荷载。 | `"ALONG_Y"` | number | - | Optional |
| (4) | 附加扭转风荷载 RZ。 | `"TORSIONAL_RZ"` | number | - | Optional |

> ⚠️ `ELEV`、`LOAD_H`、`LOAD_BX`、`LOAD_BY` 等只出现在 GET 响应中的楼层几何字段，原文 JSON Schema 明确规定不得在请求负载中发送，因此已从上表中排除。

```json
{
  "Assign": {
    "1": {
      "LC_NAME": "WX",
      "WIND_CODE": "USER TYPE",
      "DESC": "",
      "WIND_ECCEN_X": 2,
      "WIND_ECCEN_Y": 2,
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "STORY_WIND_PRESSURE": [
        {"STORY_NAME": "RF", "PRESS_X": 1.2, "PRESS_Y": 1},
        {"STORY_NAME": "3F", "PRESS_X": 1, "PRESS_Y": 0.8},
        {"STORY_NAME": "2F", "PRESS_X": 0.8, "PRESS_Y": 0.6},
        {"STORY_NAME": "1F", "PRESS_X": 0.6, "PRESS_Y": 0.4}
      ],
      "ADDITIONAL_LOAD": [
        {"STORY_NAME": "RF", "ALONG_X": 10, "ALONG_Y": 8, "TORSIONAL_RZ": 2.5},
        {"STORY_NAME": "3F", "ALONG_X": 7, "ALONG_Y": 5, "TORSIONAL_RZ": 1.5}
      ]
    }
  }
}
```

### ADDITIONAL — `WIND_CODE = "DPT.1311-50:2007"` 变体（2026-11-30 官方更新）<a id="additional-wind-code-dpt-1311-50-2007"></a>

> 基于泰国 DPT.1311-50:2007 的静力风荷载。通过 `PARAMETERS.INPUT_METHOD` 选择 Simplified Method(0) 或 General Method(1)；条件行（**When …**）按官方表格原样照录。

- **Source**: [Static Wind Load - DPT(1311-50:2007) ↗](https://support.midasuser.com/hc/en-us/articles/64860426152729)

#### Specifications — DPT.1311-50:2007

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 键值对象（字典）。每个属性名都是 ID 字符串（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 风荷载规范 · DPT.1311-50:2007: "DPT.1311-50:2007" | `"WIND_CODE"` | string (enum) | - | **Required** |
| 2 | 说明 | `"DESC"` | string | - | Optional |
| 3 | 风荷载参数 | `"PARAMETERS"` | object | - | **Required** |
| (1) | └ 计算方法 · 简化方法: 0 · 一般方法: 1 | `"INPUT_METHOD"` | integer (enum) | - | **Required** |
| (2) | └ 风区 · Zone 1: 0 · Zone 2: 1 · Zone 3: 2 · Zone 4A: 3 · Zone 4B: 4 | `"WIND_ZONE"` | integer (enum) | - | **Required** |
| (3) | └ 基本风速 范围: \> 0 单位: m/sec（固定 — 不随模型单位制换算） | `"WIND_SPEED"` | number | - | **Required** |
| (4) | └ 地形类别 · A: 0 · B: 1 · C: 2 WHEN INPUT_METHOD = 1 | `"EXP_CATEGORY"` | integer (enum) | - | **Required** |
| (5) | └ 重要性系数 | `"IMPORTANCE_FACTOR"` | number | - | **Required** |
| (6) | └ 地形效应 | `"TOPOGRAPHIC_EFFECT"` | object | - | **Required** |
| a | 　└ 考虑地形效应 | `"OPT_USE"` | boolean | - | **Required** |
|  | **When OPT_USE = true** |  |  |  |  |
| b | 　└ 山体形状 · 2D 山脊或山谷: 0 · 2D 陡坡: 1 · 3D 轴对称山丘: 2 | `"HILL_SHAPE"` | integer (enum) | - | Conditional |
| c | 　└ 建筑位置 · 上风侧: 0 · 下风侧: 1 | `"BUILDING_LOCATION"` | integer (enum) | - | Conditional |
| d | 　└ 山体高度 | `"HILL_HEIGHT"` | number | - | Conditional |
| e | 　└ 山体长度 | `"HILL_LENGTH"` | number | - | Conditional |
| f | 　└ 山顶至建筑距离 | `"BUILDING_DISTANCE"` | number | - | Conditional |
| (7) | └ 阵风系数和风压系数 | `"GUST_FACTORS"` | object | - | **Required** |
| a | 　└ X 方向 | `"GUST_FACTOR_X"` | number | - | **Required** |
| b | 　└ Y 方向 | `"GUST_FACTOR_Y"` | number | - | **Required** |
|  | **When INPUT_METHOD = 1** |  |  |  |  |
| (8) | └ 附加参数 | `"ADDITIONAL_PARAMETERS"` | object | - | Conditional |
| a | 　└ 横风向 | `"ACROSS_WIND"` | boolean | - | **Required** |
| b | 　└ 扭转风 | `"TORSIONAL_WIND"` | boolean | - | **Required** |
|  | **When ACROSS_WIND = true** |  |  |  |  |
| c | 　└ 风振参数 | `"VIBRATION_PARAMS"` | object | - | Conditional |
| (a) | 　　└ 第 1 阶自振频率 | `"NATURAL_FREQUENCY"` | object | - | **Required** |
| ⅰ | 　　　└ 顺风向 范围: \>= 0 单位: Hz | `"ALONG_WIND"` | number | - | Conditional |
| ⅱ | 　　　└ 横风向 范围: \>= 0 单位: Hz | `"CROSS_WIND"` | number | - | Conditional |
| (b) | 　　└ 阻尼比 | `"DAMPING_RATIO"` | object | - | **Required** |
| ⅰ | 　　　└ 顺风向 范围: \>= 0 | `"ALONG_WIND"` | number | - | Conditional |
| ⅱ | 　　　└ 横风向 范围: \>= 0 | `"CROSS_WIND"` | number | - | Conditional |
|  | **When TORSIONAL_WIND = true** |  |  |  |  |
| d | 　└ 风振参数 | `"VIBRATION_PARAMS"` | object | - | Conditional |
| (a) | 　　└ 第 1 阶自振频率 | `"NATURAL_FREQUENCY"` | object | - | **Required** |
| ⅰ | 　　　└ 扭转风 范围: \>= 0 单位: Hz | `"TORSIONAL_WIND"` | number | - | Conditional |
| (b) | 　　└ 阻尼比 | `"DAMPING_RATIO"` | object | - | **Required** |
| ⅰ | 　　　└ 扭转风 范围: \>= 0 | `"TORSIONAL_WIND"` | number | - | Conditional |
|  | **When INPUT_METHOD = 0** |  |  |  |  |
| (9) | └ 风荷载偏心 | `"WIND_ECCENTRICITY"` | object | - | Conditional |
| a | 　└ X 方向 (Wx) · 正向: "POS" · 负向: "NEG" · 无: "NONE" | `"X_DIR"` | string (enum) | - | **Required** |
| b | 　└ Y 方向 (Wy) · 正向: "POS" · 负向: "NEG" · 无: "NONE" | `"Y_DIR"` | string (enum) | - | **Required** |
| 4 | X 方向比例系数 | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 5 | Y 方向比例系数 | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 6 | 附加风荷载 范围: 1 项或以上 | `"ADDITIONAL_LOAD"` | array [object] | - | Optional |
| (1) | └ 楼层 | `"STORY_NAME"` | string | - | **Required** |
|  | **When PARAMETERS.INPUT_METHOD = 0** |  |  |  |  |
| (2) | └ 附加 X | `"ALONG_X"` | number | - | **Required** |
| (3) | └ 附加 Y | `"ALONG_Y"` | number | - | **Required** |
| (4) | └ 附加 RZ | `"TORSIONAL_RZ"` | number | - | Conditional |
|  | **When PARAMETERS.INPUT_METHOD = 1** |  |  |  |  |
| (5) | └ 顺风向附加 X | `"ALONG_X"` | number | - | **Required** |
| (6) | └ 顺风向附加 Y | `"ALONG_Y"` | number | - | **Required** |
|  | **When PARAMETERS.ADDITIONAL_PARAMETERS.ACROSS_WIND = true** |  |  |  |  |
| (7) | └ 横风向附加 X | `"ACROSS_X"` | number | - | Conditional |
| (8) | └ 横风向附加 Y | `"ACROSS_Y"` | number | - | Conditional |
|  | **When PARAMETERS.ADDITIONAL_PARAMETERS.TORSIONAL_WIND = true** |  |  |  |  |
| (9) | └ 扭转附加 RZ(X) | `"TORSIONAL_RZ_X"` | number | - | Conditional |
| (10) | └ 扭转附加 RZ(Y) | `"TORSIONAL_RZ_Y"` | number | - | Conditional |

#### Request Examples — DPT.1311-50:2007

**简化方法**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 0,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 0,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "WIND_ECCENTRICITY": {
          "X_DIR": "NONE",
          "Y_DIR": "NONE"
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ": 0
        }
      ]
    }
  }
}
```

**简化方法 - 地形效应**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 0,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 0,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": true,
          "HILL_SHAPE": 0,
          "BUILDING_LOCATION": 0,
          "HILL_HEIGHT": 0,
          "HILL_LENGTH": 0,
          "BUILDING_DISTANCE": 0
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "WIND_ECCENTRICITY": {
          "X_DIR": "NONE",
          "Y_DIR": "NONE"
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ": 0
        }
      ]
    }
  }
}
```

**一般方法**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": false,
          "TORSIONAL_WIND": false
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0
        }
      ]
    }
  }
}
```

**一般方法 - 横风向**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": true,
          "TORSIONAL_WIND": false,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0
            },
            "DAMPING_RATIO": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "ACROSS_X": 0,
          "ACROSS_Y": 0
        }
      ]
    }
  }
}
```

**一般方法 - 扭转风**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": false,
          "TORSIONAL_WIND": true,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "TORSIONAL_WIND": 0
            },
            "DAMPING_RATIO": {
              "TORSIONAL_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ_X": 0,
          "TORSIONAL_RZ_Y": 0
        }
      ]
    }
  }
}
```

**一般方法 - 横风向、扭转风和地形效应**

```json
{
  "Assign": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": true,
          "HILL_SHAPE": 0,
          "BUILDING_LOCATION": 0,
          "HILL_HEIGHT": 0,
          "HILL_LENGTH": 0,
          "BUILDING_DISTANCE": 0
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": true,
          "TORSIONAL_WIND": true,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0,
              "TORSIONAL_WIND": 0
            },
            "DAMPING_RATIO": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0,
              "TORSIONAL_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "ACROSS_X": 0,
          "ACROSS_Y": 0,
          "TORSIONAL_RZ_X": 0,
          "TORSIONAL_RZ_Y": 0
        }
      ]
    }
  }
}
```

#### Response Examples — DPT.1311-50:2007

**简化方法**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 0,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 0,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "WIND_ECCENTRICITY": {
          "X_DIR": "NONE",
          "Y_DIR": "NONE"
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ": 0
        }
      ]
    }
  }
}
```

**简化方法 - 地形效应**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 0,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 0,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": true,
          "HILL_SHAPE": 0,
          "BUILDING_LOCATION": 0,
          "HILL_HEIGHT": 0,
          "HILL_LENGTH": 0,
          "BUILDING_DISTANCE": 0
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "WIND_ECCENTRICITY": {
          "X_DIR": "NONE",
          "Y_DIR": "NONE"
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ": 0
        }
      ]
    }
  }
}
```

**一般方法**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": false,
          "TORSIONAL_WIND": false
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0
        }
      ]
    }
  }
}
```

**一般方法 - 横风向**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": true,
          "TORSIONAL_WIND": false,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0
            },
            "DAMPING_RATIO": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "ACROSS_X": 0,
          "ACROSS_Y": 0
        }
      ]
    }
  }
}
```

**一般方法 - 扭转风**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": false
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": false,
          "TORSIONAL_WIND": true,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "TORSIONAL_WIND": 0
            },
            "DAMPING_RATIO": {
              "TORSIONAL_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "TORSIONAL_RZ_X": 0,
          "TORSIONAL_RZ_Y": 0
        }
      ]
    }
  }
}
```

**一般方法 - 横风向、扭转风和地形效应**

```json
{
  "SWIND": {
    "1": {
      "WIND_CODE": "DPT.1311-50:2007",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "PARAMETERS": {
        "INPUT_METHOD": 1,
        "WIND_ZONE": 2,
        "WIND_SPEED": 29,
        "EXP_CATEGORY": 2,
        "IMPORTANCE_FACTOR": 1,
        "TOPOGRAPHIC_EFFECT": {
          "OPT_USE": true,
          "HILL_SHAPE": 0,
          "BUILDING_LOCATION": 0,
          "HILL_HEIGHT": 0,
          "HILL_LENGTH": 0,
          "BUILDING_DISTANCE": 0
        },
        "GUST_FACTORS": {
          "GUST_FACTOR_X": 2.5,
          "GUST_FACTOR_Y": 2.5
        },
        "ADDITIONAL_PARAMETERS": {
          "ACROSS_WIND": true,
          "TORSIONAL_WIND": true,
          "VIBRATION_PARAMS": {
            "NATURAL_FREQUENCY": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0,
              "TORSIONAL_WIND": 0
            },
            "DAMPING_RATIO": {
              "ALONG_WIND": 0,
              "CROSS_WIND": 0,
              "TORSIONAL_WIND": 0
            }
          }
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "Roof",
          "ALONG_X": 0,
          "ALONG_Y": 0,
          "ACROSS_X": 0,
          "ACROSS_Y": 0,
          "TORSIONAL_RZ_X": 0,
          "TORSIONAL_RZ_Y": 0
        }
      ]
    }
  }
}
```

<!-- om-fields:58908673370521 -->
**OM 原文补充字段 — Static Wind Load - KDS(41-12:2022) ([58908673370521](https://support.midasuser.com/hc/en-us/articles/58908673370521))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`$comment`

<!-- /om-fields -->


---

## 21. /db/SSEIS — Static Seismic Load（静力地震荷载）<a id="db-sseis"></a>

> 定义基于 KDS 41-17-00:2019 的等效静力地震荷载。将 `SEIS_CODE` 设为 `"USER TYPE"` 时，也可以直接输入各楼层的地震力（参见下文 ADDITIONAL）。

**Input URI:** `{base url}/db/SSEIS`  
**Active Methods:** `POST, GET, PUT, DELETE`

### 参数

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
|-----|-------------|-----|-----------|---------|----------|
| 1 | 地震荷载规范（`"KDS(41-17-00:2019)"`） | `"SEIS_CODE"` | string (enum) | - | Required |
| 2 | 说明 | `"DESC"` | string | `""` | Optional |
| 3 | X 方向比例系数。 | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 4 | Y 方向比例系数。 | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 5 | X 方向偶然偏心选项。 · 0 : 正向 · 1 : 负向 · 2 : 无 | `"ACCIDENT_ECCEN_X"` | integer (enum) | 0 | Optional |
| 6 | Y 方向偶然偏心选项。 · 0 : 正向 · 1 : 负向 · 2 : 无 | `"ACCIDENT_ECCEN_Y"` | integer (enum) | 0 | Optional |
| 7 | 是否考虑偶然扭转。 | `"ACCIDENT_TORSION"` | boolean | false | Optional |
| 8 | KDS(41-17-00:2019) 参数 | `"PARAMETERS"` | object | - | Required |
| (1) | 地震分区。 · 0 : Zone 1 · 1 : Zone 2 | `"SEIS_ZONE"` | integer (enum) | - | **Required** |
| (2) | 有效峰值加速度。 | `"EPA"` | number | - | **Required** |
| (3) | 场地类别。 · 0 : S1 · 1 : S2 · 2 : S3 · 3 : S4 · 4 : S5 · 5 : S6 | `"SITE_CLASS"` | integer (enum) | - | **Required** |
| (4) | 短周期场地系数。 | `"FA"` | number | system | Optional |
| (5) | 长周期场地系数。 | `"FV"` | number | system | Optional |
| (6) | 短周期设计反应谱加速度。 | `"SDS"` | number | system | Optional |
| (7) | 1 秒周期设计反应谱加速度。 | `"SD1"` | number | system | Optional |
| (8) | 抗震设防分类。 · 0 : 特级 · 1 : I · 2 : II | `"SEIS_USE_GROUP"` | integer (enum) | - | **Required** |
| (9) | 重要性系数。 | `"IMPORTANCE_FACTOR"` | number | - | **Required** |
| (10) | 周期输入方法。 · 0 : 分析周期 · 1 : 近似周期 | `"PERIOD_METHOD"` | integer (enum) | - | **Required** |
| **PERIOD_METHOD = 0** | | | | | |
| | [PERIOD_METHOD = 0 时] X 方向分析周期。 | `"PERIOD_ANALYSIS_X"` | number | - | **Required** |
| | [PERIOD_METHOD = 0 时] Y 方向分析周期。 | `"PERIOD_ANALYSIS_Y"` | number | - | **Required** |
| | 近似周期 X | `"PERIOD_APPR_X"` | number | - | Required |
| | 近似周期 Y | `"PERIOD_APPR_Y"` | number | - | Required |
| **PERIOD_METHOD = 1** | | | | | |
| | 近似周期 X | `"PERIOD_APPR_X"` | number | - | Required |
| | 近似周期 Y | `"PERIOD_APPR_Y"` | number | - | Required |
| | [PERIOD_METHOD = 1 时] X 方向地震反应修正系数。 | `"RESPONSE_MOD_FACTOR_X"` | number | - | **Required** |
| | [PERIOD_METHOD = 1 时] Y 方向地震反应修正系数。 | `"RESPONSE_MOD_FACTOR_Y"` | number | - | **Required** |
| 9 | 各楼层附加地震荷载。 | `"ADDITIONAL_LOAD"` | object | - | Optional |
| (1) | 楼层名称 | `"STORY_NAME"` | string | - | Required |
| (2) | X 方向附加地震荷载。 | `"ALONG_X"` | number | - | **Required** |
| (3) | Y 方向附加地震荷载。 | `"ALONG_Y"` | number | - | **Required** |
| (4) | 附加扭转地震荷载 RZ。 | `"TORSIONAL_RZ"` | number | - | **Required** |

### Python 示例

```python
# 등가정적 지진하중 정의 (POST) — KDS 41-17-00:2019
sseis_data = {
    "Assign": {
        "1": {
            "SEIS_CODE": "KDS(41-17-00:2019)",
            "DESC": "X방향 지진하중",
            "SCALE_FACTOR_X": 1.0,
            "SCALE_FACTOR_Y": 0.0,         # X방향만 적용
            "ACCIDENT_ECCEN_X": 0,          # X방향 우발 편심 (+)
            "ACCIDENT_ECCEN_Y": 2,          # Y방향 우발 편심 없음
            "ACCIDENT_TORSION": True,
            "PARAMETERS": {
                "SEIS_ZONE": 0,             # 지진구역 I
                "EPA": 0.22,
                "SITE_CLASS": 1,            # S2 지반
                "FA": 1.0,
                "FV": 1.4,
                "SDS": 0.2933,
                "SD1": 0.1467,
                "SEIS_USE_GROUP": 1,        # 내진등급 I
                "IMPORTANCE_FACTOR": 1.5,
                "PERIOD_METHOD": 1,         # 근사주기법
                "PERIOD_APPR_X": 1.2,       # X방향 근사주기 (초)
                "PERIOD_APPR_Y": 1.0,       # Y방향 근사주기 (초)
                "RESPONSE_MOD_FACTOR_X": 5.0,  # X방향 반응수정계수
                "RESPONSE_MOD_FACTOR_Y": 5.0   # Y방향 반응수정계수
            }
        },
        "2": {
            "SEIS_CODE": "KDS(41-17-00:2019)",
            "DESC": "Y방향 지진하중",
            "SCALE_FACTOR_X": 0.0,
            "SCALE_FACTOR_Y": 1.0,
            "ACCIDENT_ECCEN_X": 2,
            "ACCIDENT_ECCEN_Y": 0,
            "ACCIDENT_TORSION": True,
            "PARAMETERS": {
                "SEIS_ZONE": 0,
                "EPA": 0.22,
                "SITE_CLASS": 1,
                "FA": 1.0,
                "FV": 1.4,
                "SEIS_USE_GROUP": 1,
                "IMPORTANCE_FACTOR": 1.5,
                "PERIOD_METHOD": 1,
                "PERIOD_APPR_X": 1.2,
                "PERIOD_APPR_Y": 1.0,
                "RESPONSE_MOD_FACTOR_X": 5.0,
                "RESPONSE_MOD_FACTOR_Y": 5.0
            }
        }
    }
}
result = midas_api("POST", "/db/SSEIS", sseis_data)

# 조회
all_sseis = midas_api("GET", "/db/SSEIS")

# 삭제
midas_api("DELETE", "/db/SSEIS", {"Assign": {"2": {}}})
```

### ADDITIONAL — `SEIS_CODE = "USER TYPE"` 变体（2026-08-07 官方更新）<a id="additional-seis-code-user-type"></a>

> 不使用 KDS(41-17-00:2019) 计算公式，而是直接输入各楼层地震力的方式。将 `SEIS_CODE` 设为 `"USER TYPE"` 时，使用 `SEISMIC_FORCE` 数组代替上文的 `PARAMETERS` 对象。

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 地震荷载规范（`"USER TYPE"`） | `"SEIS_CODE"` | string (enum) | - | Required |
| 2 | 说明 | `"DESC"` | string | `""` | Optional |
| 3 | X 方向比例系数。 | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 4 | Y 方向比例系数。 | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 5 | X 方向偶然偏心选项。 · 0 : 正向 · 1 : 负向 · 2 : 无 | `"ACCIDENT_ECCEN_X"` | integer (enum) | `0` | Optional |
| 6 | Y 方向偶然偏心选项。 · 0 : 正向 · 1 : 负向 · 2 : 无 | `"ACCIDENT_ECCEN_Y"` | integer (enum) | `0` | Optional |
| 7 | 是否考虑偶然扭转。 | `"ACCIDENT_TORSION"` | boolean | `false` | Optional |
| 8 | 考虑固有扭转 | `"INHERENT_TORSION"` | boolean | `false` | Optional |
| 9 | 用户定义的各楼层地震力 | `"SEISMIC_FORCE"` | array [object] | - | Required |
| (1) | 楼层名称。 | `"STORY_NAME"` | string | - | **Required** |
| (2) | 用户定义的 X 方向地震力。 | `"FORCE_X"` | number | - | **Required** |
| (3) | 用户定义的 Y 方向地震力。 | `"FORCE_Y"` | number | - | **Required** |
| 10 | 各楼层附加地震荷载。 | `"ADDITIONAL_LOAD"` | object | - | Optional |
| (1) | 楼层名称。 | `"STORY_NAME"` | string | - | **Required** |
| (2) | X 方向附加地震荷载。 | `"ALONG_X"` | number | - | **Required** |
| (3) | Y 方向附加地震荷载。 | `"ALONG_Y"` | number | - | **Required** |
| (4) | 附加扭转地震荷载 RZ。 | `"TORSIONAL_RZ"` | number | - | **Required** |

> ⚠️ **原文 ko 语言版本污染 — 2026-09-28 复核仍未解决（仅形式改变）。** 2026-09-06 首次发现的污染表现为“KDS 与 User Type 两篇文章的 ko 正文完全相同（56,247 字）”。复核 2026-09-28 的更新版后，**KDS 文章（`58908676674585`）的 ko 页面内部仍不一致** — 只是症状变了：
>
> | 文章 | 语言版本 | 最后编辑 | JSON Schema 部分 | Examples·表格 |
> | --- | --- | --- | --- | --- |
> | KDS (`58908676674585`) | en-us | 2026-06-18（未变更） | KDS Schema（`const: "KDS(41-17-00:2019)"`，`PARAMETERS` required）— 正常 | KDS 示例·表格 — 正常 |
> | KDS (`58908676674585`) | **ko** | **2026-09-28** | **仍为 User Type Schema**（`const: "USER TYPE"`，`SEISMIC_FORCE`/`INHERENT_TORSION` required，无 `PARAMETERS` 属性）— **污染持续** | 已更正为 KDS 示例·表格（`SEIS_CODE: "KDS(41-17-00: 2019)"`，存在 `PARAMETERS` 行） |
> | User Type (`58908928576153`) | ko / en-us | 2026-09-28 | User Type Schema — 正常 | 正常 |
>
> 也就是说，以前是“整个页面被替换为 User Type 正文”，现在则是“Examples·表格已改为 KDS，只有 JSON Schema 部分仍为 User Type Schema”，属于**形式不同的同一种不一致**。仅看 KDS ko 页面仍无法构造正确的请求 — 因为 Schema 部分要求的字段（`SEISMIC_FORCE`、`INHERENT_TORSION`）与 Examples·表格实际使用的字段（`PARAMETERS`）不同。
>
> 此外，**`IINHERENT_TORSION`（I 重复）· `NHERENT_TORSION`（缺 I）的笔误在 User Type 文章（`58908928576153`，ko·en-us 共同）中仍然存在** — JSON Schema 说明文字中 `IINHERENT_TORSION` 出现 1 次，两个示例之一中 `NHERENT_TORSION` 出现 1 次。
>
> 下表和示例仍由 **USER TYPE JSON Schema**（`SEISMIC_FORCE` 数组，`INHERENT_TORSION` boolean 默认值 `false`）支持，因此保持不变。原文完全恢复后需要重新对照。`scripts/manual_sync` 只获取 `SYNC_LOCALE`（= **en-us**）正文，因此获取的正文中不会出现 KDS ko 污染 — 由于文章级 `updated_at` 取各语言版本时间戳的最大值，仅 ko 编辑也会触发 changed 标记，本问题因此被发现。`check_diff.py` 的 `locale_note` 会给出 `en-us did NOT` 判定，遇到这种情况务必直接打开 ko 页面进行对照。

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "USER TYPE",
      "DESC": "",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "ACCIDENT_TORSION": false,
      "INHERENT_TORSION": false,
      "SEISMIC_FORCE": [
        {"STORY_NAME": "Roof", "FORCE_X": 1250.5, "FORCE_Y": 1180.75},
        {"STORY_NAME": "Story3", "FORCE_X": 980.25, "FORCE_Y": 925.5},
        {"STORY_NAME": "Story2", "FORCE_X": 710, "FORCE_Y": 665.25},
        {"STORY_NAME": "Story1", "FORCE_X": 420.75, "FORCE_Y": 390.5}
      ],
      "ADDITIONAL_LOAD": {
        "STORY_NAME": "Roof",
        "ALONG_X": 35.5,
        "ALONG_Y": 28.25,
        "TORSIONAL_RZ": 12.75
      }
    }
  }
}
```

### ADDITIONAL — `SEIS_CODE = "DPT.1301/1302-61:2018"` 变体（2026-11-30 官方更新）<a id="additional-seis-code-dpt-1301-1302-61-2018"></a>

> 基于泰国 DPT.1301/1302-61:2018 的静力地震荷载。通过 `PARAMETERS.REGION` 选择 Bangkok(0) 或 Region except Bangkok(1)；条件行（**When …**）按官方表格原样照录。

- **Source**: [Static Seismic Load - DPT(1301/1302-61:2018) ↗](https://support.midasuser.com/hc/en-us/articles/64860474605081)

#### Specifications — DPT.1301/1302-61:2018

| No. | 说明 | Key | 值类型 | 默认值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 1 | 键值对象（字典）。每个属性名都是静力荷载工况 ID（例如 "1"）。 | `"Assign"` | object | - | **Required** |
| 1 | 地震荷载规范 · DPT.1301/1302-61:2018: "DPT.1301/1302-61:2018" | `"SEIS_CODE"` | string (enum) | - | **Required** |
| 2 | 说明 | `"DESC"` | string | "" | Optional |
| 3 | X 方向比例系数 | `"SCALE_FACTOR_X"` | number | - | **Required** |
| 4 | Y 方向比例系数 | `"SCALE_FACTOR_Y"` | number | - | **Required** |
| 5 | X 方向偶然偏心 · 正向: 0 · 负向: 1 · 无: 2 | `"ACCIDENT_ECCEN_X"` | integer (enum) | 0 | Optional |
| 6 | Y 方向偶然偏心 · 正向: 0 · 负向: 1 · 无: 2 | `"ACCIDENT_ECCEN_Y"` | integer (enum) | 0 | Optional |
| 7 | 地震荷载参数 | `"PARAMETERS"` | object | - | **Required** |
| (1) | └ 地区 · Bangkok: 0 · Bangkok 以外地区: 1 | `"REGION"` | integer (enum) | - | **Required** |
| (2) | └ 地震分区 · Zone 1: 0 · Zone 2: 1 · Zone 3: 2 · Zone 4: 3 · Zone 5: 4 · Zone 6: 5 · Zone 7: 6 · Zone 8: 7 · Zone 9: 8 · Zone 10: 9 WHEN REGION = 0 | `"SEIS_ZONE"` | integer (enum) | - | Conditional |
|  | **When REGION = 1** |  |  |  |  |
| (3) | └ 设计谱加速度 | `"DESIGN_SPECTRAL_ACCELERATION"` | object | - | Conditional |
| a | 　└ 场地类别 · Sa: 0 · Sb: 1 · Sc: 2 · Sd: 3 · Se: 4 | `"SITE_CLASS"` | integer (enum) | - | **Required** |
| b | 　└ 按规范 | `"BY_CODE"` | boolean | - | **Required** |
| c | 　└ Ss 单位: g | `"SS"` | number | - | **Required** |
| d | 　└ S1 单位: g | `"S1"` | number | - | **Required** |
|  | **When BY_CODE = false** |  |  |  |  |
| e | 　└ Fa | `"FA"` | number | - | Conditional |
| f | 　└ Fv | `"FV"` | number | - | Conditional |
| g | 　└ Sds 单位: g | `"SDS"` | number | - | Conditional |
| h | 　└ Sd1 单位: g | `"SD1"` | number | - | Conditional |
| (4) | └ 类别 | `"CATEGORY"` | object | - | **Required** |
| a | 　└ 风险类别 · I: 0 · II: 1 · III: 2 · IV: 3 | `"RISK_CATEGORY"` | integer (enum) | - | **Required** |
| b | 　└ 重要性 | `"IMPORTANCE_FACTOR"` | number | - | **Required** |
| (5) | └ 结构参数 | `"STRUCTURAL_PARAMETERS"` | object | - | **Required** |
| a | 　└ 周期 · 分析周期: 0 · 近似周期: 1 | `"PERIOD_METHOD"` | integer (enum) | - | **Required** |
|  | **When PERIOD_METHOD = 0** |  |  |  |  |
| b | 　└ 分析周期 - 主方向 单位: sec | `"PERIOD_ANALYSIS_MAJOR"` | number | - | Conditional |
| c | 　└ 分析周期 - 正交方向 单位: sec | `"PERIOD_ANALYSIS_ORTHO"` | number | - | Conditional |
| d | 　└ 近似周期 - 主方向 单位: sec | `"PERIOD_APPR_MAJOR"` | number | - | **Required** |
| e | 　└ 近似周期 - 正交方向 单位: sec | `"PERIOD_APPR_ORTHO"` | number | - | **Required** |
| f | 　└ 地震反应修正系数 - 主方向 | `"RESPONSE_MOD_FACTOR_MAJOR"` | number | - | **Required** |
| g | 　└ 地震反应修正系数 - 正交方向 | `"RESPONSE_MOD_FACTOR_ORTHO"` | number | - | **Required** |
| h | 　└ 阻尼比 | `"DAMPING"` | number | - | **Required** |
| 8 | 附加地震荷载 | `"ADDITIONAL_LOAD"` | array [object] | - | Optional |
| (1) | └ 楼层 | `"STORY_NAME"` | string | - | **Required** |
| (2) | └ 附加 X | `"ALONG_X"` | number | - | **Required** |
| (3) | └ 附加 Y | `"ALONG_Y"` | number | - | **Required** |
| (4) | └ 附加 RZ | `"TORSIONAL_RZ"` | number | - | **Required** |

#### Request Examples — DPT.1301/1302-61:2018

**Bangkok - 分析周期**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 0,
        "SEIS_ZONE": 0,
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok - 近似周期**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 0,
        "SEIS_ZONE": 0,
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      }
    }
  }
}
```

**Bangkok 以外地区 - 按规范 - 分析周期**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": true,
          "SS": 0.75,
          "S1": 0.3
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok 以外地区 - 按规范 - 近似周期**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": true,
          "SS": 0.75,
          "S1": 0.3
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok 以外地区 - 用户系数 - 分析周期**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": false,
          "SS": 0.75,
          "S1": 0.3,
          "FA": 1.2,
          "FV": 1.8,
          "SDS": 0.9,
          "SD1": 0.45
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok 以外地区 - 用户系数 - 近似周期**

```json
{
  "Assign": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": false,
          "SS": 0.75,
          "S1": 0.3,
          "FA": 1.2,
          "FV": 1.8,
          "SDS": 0.9,
          "SD1": 0.45
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

#### Response Examples — DPT.1301/1302-61:2018

**Bangkok - 分析周期**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 0,
        "SEIS_ZONE": 0,
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok - 近似周期**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 0,
        "SEIS_ZONE": 0,
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      }
    }
  }
}
```

**Bangkok 以外地区 - 按规范 - 分析周期**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": true,
          "SS": 0.75,
          "S1": 0.3
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok 以外地区 - 按规范 - 近似周期**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": true,
          "SS": 0.75,
          "S1": 0.3
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok 以外地区 - 用户系数 - 分析周期**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": false,
          "SS": 0.75,
          "S1": 0.3,
          "FA": 1.2,
          "FV": 1.8,
          "SDS": 0.9,
          "SD1": 0.45
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 0,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025,
          "PERIOD_ANALYSIS_MAJOR": 1.2,
          "PERIOD_ANALYSIS_ORTHO": 1.1
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

**Bangkok 以外地区 - 用户系数 - 近似周期**

```json
{
  "SSEIS": {
    "1": {
      "SEIS_CODE": "DPT.1301/1302-61:2018",
      "DESC": "DPT 2018 example",
      "SCALE_FACTOR_X": 1,
      "SCALE_FACTOR_Y": 1,
      "ACCIDENT_ECCEN_X": 0,
      "ACCIDENT_ECCEN_Y": 0,
      "PARAMETERS": {
        "REGION": 1,
        "DESIGN_SPECTRAL_ACCELERATION": {
          "SITE_CLASS": 3,
          "BY_CODE": false,
          "SS": 0.75,
          "S1": 0.3,
          "FA": 1.2,
          "FV": 1.8,
          "SDS": 0.9,
          "SD1": 0.45
        },
        "CATEGORY": {
          "RISK_CATEGORY": 1,
          "IMPORTANCE_FACTOR": 1
        },
        "STRUCTURAL_PARAMETERS": {
          "PERIOD_METHOD": 1,
          "PERIOD_APPR_MAJOR": 1,
          "PERIOD_APPR_ORTHO": 0.9,
          "RESPONSE_MOD_FACTOR_MAJOR": 3,
          "RESPONSE_MOD_FACTOR_ORTHO": 3,
          "DAMPING": 0.025
        }
      },
      "ADDITIONAL_LOAD": [
        {
          "STORY_NAME": "RF",
          "ALONG_X": 10,
          "ALONG_Y": 5,
          "TORSIONAL_RZ": 1
        }
      ]
    }
  }
}
```

<!-- om-fields:58908676674585 -->
**OM 原文补充字段 — Static Seismic Load - KDS(41-17-00:2019) ([58908676674585](https://support.midasuser.com/hc/en-us/articles/58908676674585))**

将官方文章 Specifications 表中上文未包含的行按原文照录。

仅出现在 Schema 或请求示例中的 Key（可能含原文笔误）：`$comment`

<!-- /om-fields -->


---

## 完整工作流示例<a id="workflow-example"></a>

下面是为典型建筑结构批量输入静力荷载数据的完整示例。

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

# ─── Step 1: 정적 하중 케이스 정의 ───────────────────────────────
stld_data = {
    "Assign": {
        "1": {"NAME": "DL",  "TYPE": "D",  "DESC": "사하중"},
        "2": {"NAME": "LL",  "TYPE": "L",  "DESC": "활하중"},
        "3": {"NAME": "WX",  "TYPE": "W",  "DESC": "풍하중 +X"},
        "4": {"NAME": "WY",  "TYPE": "W",  "DESC": "풍하중 +Y"},
        "5": {"NAME": "EX",  "TYPE": "E",  "DESC": "지진하중 X"},
        "6": {"NAME": "EY",  "TYPE": "E",  "DESC": "지진하중 Y"},
        "7": {"NAME": "EP",  "TYPE": "EP", "DESC": "토압"},
        "8": {"NAME": "STL", "TYPE": "STL","DESC": "지점 침하"},
    }
}
midas_api("POST", "/db/STLD", stld_data)

# ─── Step 2: 자중 (Self-Weight) ──────────────────────────────────
midas_api("POST", "/db/BODF", {
    "Assign": {
        "1": {"LCNAME": "DL", "GROUP_NAME": "", "FV": [0, 0, -1]}
    }
})

# ─── Step 3: 하중→질량 변환 ──────────────────────────────────────
midas_api("POST", "/db/LTOM", {
    "Assign": {
        "1": {
            "DIR": "XYZ",
            "bNODAL": True, "bBEAM": True, "bFLOOR": True, "bPRES": False,
            "GRAV": 9.806,
            "vLC": [
                {"LCNAME": "DL", "FACTOR": 1.0},
                {"LCNAME": "LL", "FACTOR": 0.25},
            ]
        }
    }
})

# ─── Step 4: 노드 집중하중 ────────────────────────────────────────
midas_api("POST", "/db/CNLD", {
    "Assign": {
        "50": {   # 노드 50번
            "ITEMS": [{"ID": 1, "LCNAME": "LL", "GROUP_NAME": "",
                       "FX": 0, "FY": 0, "FZ": -200.0, "MX": 0, "MY": 0, "MZ": 0}]
        }
    }
})

# ─── Step 5: 보 분포하중 ──────────────────────────────────────────
midas_api("POST", "/db/BMLD", {
    "Assign": {
        "100": {   # 요소 100번
            "ITEMS": [{"ID": 1, "LCNAME": "LL", "GROUP_NAME": "",
                       "CMD": "BEAM", "TYPE": "UNILOAD", "DIRECTION": "GZ",
                       "USE_PROJECTION": False, "USE_ECCEN": False,
                       "D": [0, 1, 0, 0], "P": [-25.0, -25.0, 0, 0]}]
        }
    }
})

# ─── Step 6: 바닥 하중 타입 정의 후 할당 ────────────────────────
midas_api("POST", "/db/FBLD", {
    "Assign": {
        "1": {
            "NAME": "TypFloor",
            "DESC": "",
            "ITEM": [
                {"LCNAME": "DL", "FLOOR_LOAD": 3.5, "OPT_SUB_BEAM_WEIGHT": True},
                {"LCNAME": "LL", "FLOOR_LOAD": 2.5, "OPT_SUB_BEAM_WEIGHT": False},
            ]
        }
    }
})
midas_api("POST", "/db/FBLA", {
    "Assign": {
        "1": {
            "FLOOR_LOAD_TYPE_NAME": "TypFloor",
            "FLOOR_DIST_TYPE": 2,           # Two Way
            "DIR": "GZ",
            "OPT_PROJECTION": False,
            "GROUP_NAME": "FloorGroup",
            "NODES": [11, 12, 13, 14],      # 바닥 영역 노드
        }
    }
})

# ─── Step 7: 지반 파라미터 + 정적 토압 ──────────────────────────
midas_api("POST", "/db/POSP", {
    "Assign": {
        "1": {
            "NAME": "SiteA",
            "OPT_USE_N": False,
            "GROUND_LEVEL": 0.0,
            "BEDROCK_LEVEL": -20.0,
            "FOOTING_LEVEL": -8.0,
            "ITEMS": [
                {"HEIGHT": 8.0, "ANGLE_OR_N": 30, "DENSITY": 18.0,
                 "VS": 200, "KH": 20000, "DISP": 0.001},
                {"HEIGHT": 12.0,"ANGLE_OR_N": 35, "DENSITY": 19.0,
                 "VS": 350, "KH": 60000, "DISP": 0.001},
            ]
        }
    }
})
midas_api("POST", "/db/EPST", {
    "Assign": {
        "1": {
            "LOADCASE": "EP",
            "DIR": "XY", "ANGLE": 0, "IN_PT": [0, 0, 0], "SF": 1.0,
            "EP_TYPE": "AT_REST",
            "SURCHARGE_LOAD": 10.0, "WATER_LEVEL": -3.0,
            "SOIL_PROP": "SiteA",
            "SEL_TYPE": "ELEMENT", "ELEM_TYPE": "FRAME",
            "ELEM_LIST": [201, 202, 203],
            "PRES_PROFILE_ITEMS": [
                {"LEVEL": 0.0,  "SOIL_PRES": 0.0,  "ADD_PRES": 5.0},
                {"LEVEL": -8.0, "SOIL_PRES": 72.0, "ADD_PRES": 5.0},
            ]
        }
    }
})

# ─── Step 8: 지진하중 파라미터 + 정적 지진하중 ──────────────────
midas_api("POST", "/db/POSL", {
    "Assign": {
        "1": {
            "NAME": "KDS2019",
            "CODE": "KDS(41-17-00:2019)",
            "METHOD": "EQV_STATIC",
            "SZ": "1", "EPA": 0.22, "SC": "S2",
            "FA": 1.0, "FV": 1.4,
            "SDS": 0.2933, "SD1": 0.1467,
            "USER_GROUP": "1", "IF": 1.5, "RMF": 5.0
        }
    }
})
midas_api("POST", "/db/SSEIS", {
    "Assign": {
        "1": {
            "SEIS_CODE": "KDS(41-17-00:2019)",
            "DESC": "EX", "SCALE_FACTOR_X": 1.0, "SCALE_FACTOR_Y": 0.0,
            "ACCIDENT_ECCEN_X": 0, "ACCIDENT_ECCEN_Y": 2, "ACCIDENT_TORSION": True,
            "PARAMETERS": {
                "SEIS_ZONE": 0, "EPA": 0.22, "SITE_CLASS": 1,
                "SEIS_USE_GROUP": 1, "IMPORTANCE_FACTOR": 1.5,
                "PERIOD_METHOD": 1,
                "PERIOD_APPR_X": 1.2, "PERIOD_APPR_Y": 1.0,
                "RESPONSE_MOD_FACTOR_X": 5.0, "RESPONSE_MOD_FACTOR_Y": 5.0
            }
        }
    }
})

# ─── Step 9: 정적 풍하중 (KDS 41-12:2022) ───────────────────────
midas_api("POST", "/db/SWIND", {
    "Assign": {
        "1": {
            "WIND_CODE": "KDS(41-12: 2022)",
            "DESC": "Wind X+Y", "SCALE_FACTOR_X": 1.0, "SCALE_FACTOR_Y": 1.0,
            "PARAMETERS": {
                "INPUT_METHOD": 0,       # Simplified
                "WIND_SPEED": 30.0,
                "ROOF_HEIGHT": 45.0,
                "CE": 1.0
            }
        }
    }
})

print("정적 하중 데이터 입력 완료")
```
