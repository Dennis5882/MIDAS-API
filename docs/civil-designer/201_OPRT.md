# OPRT 操作

| 序号 | 接口 | 名称 | 支持的方法 |
| --- | --- | --- | --- |
| 1 | [/OPRT/DESIGN](#oprt-design) | 运行设计 | POST |
| 2 | [/OPRT/LCOM](#oprt-lcom) | 自动生成荷载组合 | POST |
| 3 | [/OPRT/EFFSECTION](#oprt-effsection) | 自动生成有效截面 | POST |
| 4 | [/OPRT/CAPSIZE](#oprt-capsize) | 自动生成倾覆参数 | POST |
| 5 | [/OPRT/DETAILREPORT](#oprt-detailreport) | 生成详细计算书 | POST |
| 6 | [/OPRT/TOTALREPORT](#oprt-totalreport) | 生成整体计算书 | POST |

## 1. /OPRT/DESIGN — 运行设计<a id="oprt-design"></a>

![运行设计](images/oprt-design.png)

### 接口 URL

`{base url} + /OPRT/DESIGN`

### 支持的方法

Post

### 请求示例

**运行设计-全部构件**

```json
{
  "Type": 0,
  "MultiCore": true
}
```

**运行设计-指定构件号**

```json
{
  "Type": 1,
  "SubType": 0,
  "KeyList": [
    5,
    6
  ],
  "MultiCore": true
}
```

**运行设计-指定单元号对应构件**

```json
{
  "Type": 1,
  "SubType": 1,
  "KeyList": [
    5,
    6
  ],
  "MultiCore": true
}
```

**运行设计-指定构件名称**

```json
{
  "Type": 1,
  "SubType": 2,
  "NameList": [
    "梁1",
    "梁2"
  ],
  "MultiCore": true
}
```

### Post 请求参数

| 参数名 | 数据类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| Type | integer | 是 | 设计的目标构件<br>\*0-全部构件<br>1-选择目标 |
| SubType | integer | 否 | 目标构件类型<br>\*Type==1 时有效；<br>\*0-构件 Key<br>1-单元 Key 对应构件 2-构件名称 |
| NameList | array | 否 | 构件名称<br>\*Type==1 且 SubType==2 时有效 |
| KeyList | array | 否 | 构件/单元 Key<br>\*Type==1 且 SubType==0,1 时有效 |
| MultiCore | boolean | 否 | 是否多核计算 |

<details>
<summary>注：</summary>

当"Type"值为 1 时，目标构件信息不全，则无法运行设计。

</details>

## 2. /OPRT/LCOM — 自动生成荷载组合<a id="oprt-lcom"></a>

![自动生成荷载组合](images/oprt-lcom.png)

### 接口 URL

`{base url} + /OPRT/LCOM`

### 支持的方法

Post

### 请求示例

**自动生成荷载组合-JTGD602004**

```json
{
  "Option": 0,
  "CSLoad": 2,
  "JTGD602004": {
    "CZNLBase": true,
    "CZNLAcdn": true,
    "ServiceStage": true,
    "ElasticStage": true
  }
}
```

**自动生成荷载组合-JTGD602015**

```json
{
  "Option": 0,
  "CSLoad": 2,
  "JTGD602015": {
    "LifeFactor": true,
    "GamaL": 1.1,
    "CZNLBase": true,
    "CZNLAcdnFreq": true,
    "CZNLAcdnPer": true,
    "CZNLSeis": true,
    "ZCSYFreq": true,
    "ZCSYPer": true,
    "ZCSYDeflect": true,
    "YLBase": true,
    "QFBase": true,
    "QFStandard": true,
    "PLFatigue": true
  }
}
```

**自动生成荷载组合-JTGD602015Foundation**

```json
{
  "Option": 0,
  "CSLoad": 2,
  "JTGD602015Foundation": {
    "LifeFactor": true,
    "GamaL": 1.1,
    "CZNLBase": true,
    "CZNLAcdn": true,
    "CZNLAcdnFreq": true,
    "CZNLAcdnPer": true,
    "JDPXFreq": true,
    "JCWDXFreq": true,
    "JCCJPer": true
  }
}
```

**自动生成荷载组合-JTJ02385**

```json
{
  "Option": 0,
  "CSLoad": 2,
  "JTJ02385": {
    "Mvld": [
      1,
      2
    ],
    "ConsiderZDL": true
  }
}
```

**自动生成荷载组合-TB100922017**

```json
{
  "Option": 0,
  "CSLoad": 2,
  "TB100922017": {
    "Main": true,
    "MainAddition": true,
    "MainSpecial": true,
    "Deflect": true,
    "QFBase": true,
    "QFStandard": true
  }
}
```

### Post请求参数

| 参数名 | 数据类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| Option | integer | 是 | 选项<br>\*0-替换<br>1-添加 |
| CSLoad | integer | 是 | 施工阶段荷载<br>\*0-ST<br>1-CS<br>2-ST+CS |
| JTGD602004 | object | 否 | JTGD60-2004规范 |
| JTGD602015 | object | 否 | JTGD60-2015规范 |
| JTGD602015Foundation | object | 否 | JTGD60-2015 基础规范 |
| JTJ02385 | object | 否 | JTG023-1985规范 |
| TB100922017 | object | 否 | TB10092-2017规范 |

#### JTGD602004(JTGD60-2004 规范)

| 参数名 | 数据类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| CZNLBase | boolean | 承载能力极限状态设计-基本组合<br>否 | 承载能力极限状态设计-基本组合 |
| CZNLAcdn | boolean | 否 | 承载能力极限状态设计-偶然组合 |
| ServiceStage | boolean | 否 | 正常使用极限状态设计 |
| ElasticStage | boolean | 否 | 弹性阶段应力计算 |

#### JTGD602015(JTGD60-2015规范)

| 参数名 | 数据类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| LifeFactor | boolean | 否 | 设计使用年限荷载调整选项 |
| GamaL | number | 否 | 设计使用年限荷载调整系数<br>设计使用年限荷载调整系数<br>\*"LifeFactor"为 true 时，"GamaL"值生效 |
| CZNLBase | boolean | 否 | 承载能力极限状态设计-基本组合<br>承载能力极限状态设计-基本组合 |
| CZNLAcdnFreq | boolean | 否 | 承载能力极限状态设计-偶然-频遇组合<br>承载能力极限状态设计-偶然-频遇组合 |
| CZNLAcdnPer | boolean | 否 | 承载能力极限状态设计-偶然-准永久组合 |
| CZNLSeis | boolean | 否 | 承载能力极限状态设计-地震组合 |
| ZCSYFreq | boolean | 否 | 正常使用极限状态设计-频遇组合 |
| ZCSYPer | boolean | 否 | 正常使用极限状态设计-准永久组合 |
| ZCSYDeflect | boolean | 否 | 正常使用极限状态设计-挠度与预拱度组合 |
| YLBase | boolean | 否 | 弹性阶段应力计算-标准组合 |
| QFBase | boolean | 否 | 倾覆-基本组合 |
| QFStandard | boolean | 否 | 倾覆-标准组合 |
| PLFatigue | boolean | 否 | 疲劳组合 |

#### JTGD602015Foundation(JTGD60-2015 基础规范)

| 参数名 | 数据类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| LifeFactor | boolean | 否 | 设计使用年限荷载调整选项 |
| GamaL | number | 否 | 设计使用年限荷载调整系数<br>\*"LifeFactor"为 true 时，"GamaL"值生效 |
| CZNLBase | boolean | 否 | 基础验算-基本组合 |
| CZNLAcdn | boolean | 否 | 基础验算-偶然组合 |
| CZNLAcdnFreq | boolean | 否 | 基础验算-频遇组合 |
| CZNLAcdnPer | boolean | 否 | 基础验算-准永久组合 |
| JDPXFreq | boolean | 否 | 基础偏心距验算-频遇组合 |
| JCWDXFreq | boolean | 否 | 基础稳定性验算-频遇组合<br>基础稳定性验算-频遇组合 |
| JCCJPer | boolean | 否 | 基础沉降验算-频遇组合<br>基础沉降验算-频遇组合 |

#### JTJ02385(JTG023-1985规范)

| 参数名 | 数据类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| Mvld | array | 否 | 移动荷载工况<br>\*数字 1 开始排列 |
| ConsiderZDL | boolean | 否 | 考虑弯桥汽车制动力选项 |

#### TB100922017(TB10092-2017规范)

| 参数名 | 数据类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| Main | boolean | 否 | 主力组合 |
| MainAddition | boolean | 否 | 主力-附加力组合 |
| MainSpecial | boolean | 否 | 主力-特殊荷载组合 |
| Deflect | boolean | 否 | 挠度组合 |
| QFBase | boolean | 否 | 倾覆-基本组合 |
| QFStandard | boolean | 否 | 倾覆-标准组合 |

<details>
<summary>注：</summary>

"JTGD602004":{} 参数名对应的设计规范：

JTGD62-04

CJJ 11-2011

JTG/TB02-01-2008

CJJ 166-2011

"JTGD602015":{}参数名对应的设计规范：

JTG D64-2015

JTG/T D64-01-2015

JTG/T D65-06-2015

JTG 3362-2018

CJJ 11-2019

JTG/T J22-2008

JTG/T 5431-2025

"JTGD602015Foundation":{}参数名对应的设计规范：

JTG 3362-2019

"JTJ02385":{}参数名对应的设计规范：

JTJ 023-85

"TB100922017":{}参数名对应的设计规范：

TB100922017

JTG/T 2231-01-2020 不需要输入规范

</details>

## 3. /OPRT/EFFSECTION — 自动生成有效截面<a id="oprt-effsection"></a>

![自动生成有效截面](images/oprt-effsection.png)

### 接口 URL

`{base url} + /OPRT/EFFSECTION`

### 支持的方法

Post

### 请求示例

**自动生成有效截面-钢结构桥梁**

```json
{
  "StiffenerType": 0,
  "MCFType": 0,
  "BucklFactor": 1,
  "ScaleFactor": 1,
  "Centroid": true
}
```

**自动生成有效截面-钢混组合桥梁**

```json
{
  "StiffenerType": 0,
  "BucklFactor": 1,
  "ScaleFactor": 1,
  "QMBScaleFactor": 1,
  "ShearConnectorDist": 250,
  "Centroid": true
}
```

**自动生成有效截面-混凝土桥梁**

```json
{
  "ScaleFactor": 1,
  "Centroid": false
}
```

### Post请求参数

| 参数名 | 数据类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| StiffenerType | integer | 否 | 加劲肋类型 |
| BucklFactor | number | 否 | 弹性屈曲系数 |
| ScaleFactor | number | 否 | 比例系数（公用） |
| QMBScaleFactor | number | 否 | 比例系数（仅组合梁桥面板） |
| ShearConnectorDist | number | 否 | 剪力连接件的距离 |
| Centroid | boolean | 否 | 考虑截面偏心 |
| MCFType | integer | 否 | 单箱多室加强版类型 |

## 4. /OPRT/CAPSIZE — 自动生成倾覆参数<a id="oprt-capsize"></a>

![自动生成倾覆参数](images/oprt-capsize.png)

### 接口 URL

`{base url} + /OPRT/CAPSIZE`

### 支持的方法

Post

### 请求示例

**自动生成倾覆参数**

```json
{
  "SafeFactor": 2.5
}
```

### Post请求参数

| 参数名 | 数据类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| SafeFactor | number | 是 | 横向抗倾覆稳定系数 |

## 5. /OPRT/DETAILREPORT — 生成详细计算书<a id="oprt-detailreport"></a>

![生成详细计算书](images/oprt-detailreport.png)

### 接口 URL

`{base url} + /OPRT/DETAILREPORT`

### 支持的方法

Post

### 请求示例

**生成详细计算书-全部构件**

```json
{
  "Type": 0,
  "ProjectName": "xxx大桥",
  "Date": "20260603",
  "Company": "MIDAS",
  "Designer": "GE",
  "Checker": "YU",
  "Examiner": "PENG",
  "Content": "抗剪承载能力验算",
  "Other": "第一版",
  "FilePath": "C:\\Report\\DetailReport.docx",
  "Option1": [
    false,
    true
  ],
  "Option2": [
    false,
    true
  ],
  "Open": true
}
```

**生成详细计算书-指定构件号**

```json
{
  "Type": 1,
  "SubType": 0,
  "KeyList": [
    3,
    4
  ],
  "ProjectName": "xxx大桥",
  "Date": "20260603",
  "Company": "MIDAS",
  "Designer": "GE",
  "Checker": "YU",
  "Examiner": "PENG",
  "Content": "抗剪验算",
  "Other": "第一版",
  "FilePath": "C:\\Report\\DetailReport.docx",
  "Option1": [
    false,
    true
  ],
  "Option2": [
    false,
    true
  ],
  "Open": true
}
```

**生成详细计算书-指定单元号对应构件**

```json
{
  "Type": 1,
  "SubType": 1,
  "KeyList": [
    3,
    4
  ],
  "ProjectName": "xxx大桥",
  "Date": "20260603",
  "Company": "MIDAS",
  "Designer": "GE",
  "Checker": "YU",
  "Examiner": "PENG",
  "Content": "抗剪承载能力验算",
  "Other": "第一版",
  "FilePath": "C:\\Report\\DetailReport.docx",
  "Option1": [
    false,
    true
  ],
  "Option2": [
    false,
    true
  ],
  "Open": true
}
```

**生成详细计算书-指定构件名称**

```json
{
  "Type": 1,
  "SubType": 2,
  "NameList": [
    "梁1",
    "梁2"
  ],
  "ProjectName": "xxx大桥",
  "Date": "20260603",
  "Company": "MIDAS",
  "Designer": "GE",
  "Checker": "YU",
  "Examiner": "PENG",
  "Content": "抗剪承载能力验算",
  "Other": "第一版",
  "FilePath": "C:\\Report\\DetailReport.docx",
  "Option1": [
    false,
    true
  ],
  "Option2": [
    false,
    true
  ],
  "Open": true
}
```

### Post请求参数

| 参数名 | 数据类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| Type | integer | 是 | 详细计算书的目标构件<br>\*0-全部构件<br>1-选择目标 |
| SubType | integer | 否 | 目标构件类型<br>\*Type==1 时有效；<br>\*0-构件 Key<br>1-单元 Key 对应构件 2-构件名称 |
| NameList | array | 否 | 构件名称<br>\*Type==1 且 SubType==2 时有效 |
| KeyList | array | 否 | 构件/单元 Key<br>\*Type==1 且 SubType==0,1 时有效 |
| ProjectName | string | 否 | 项目名称 |
| Date | string | 否 | 日期 |
| Company | string | 否 | 公司名 |
| Designer | string | 否 | 设计者 |
| Checker | string | 否 | 复核者 |
| Examiner | string | 否 | 审批者 |
| Content | string | 否 | 计算内容 |
| Other | string | 否 | 其他 |
| FilePath | string | 否 | 输出路径<br>\*未设置时用默认路径 |
| Option1 | array | 否 | 输出选项 1<br>\*两个验算选项列表时，左侧验算选项列表；一个验算选项列表时的验算选项列表 |
| Option2 | array | 否 | 输出选项 2<br>\*两个验算选项列表时，右侧验算选项列表 |
| Open | boolean | 否 | 是否打开报告 |

## 6. /OPRT/TOTALREPORT — 生成整体计算书<a id="oprt-totalreport"></a>

![生成整体计算书](images/oprt-totalreport.png)

### 接口 URL

`{base url} + /OPRT/TOTALREPORT`

### 支持的方法

Post

### 请求示例

**生成整体计算书**

```json
{
  "Type": 0,
  "OutFilePath": "C:\\Report\\TotalReport.docx",
  "Open": true
}
```

**更新整体计算书**

```json
{
  "Type": 1,
  "OutFilePath": "C:\\Report\\TotalReport.docx",
  "RefFilePath": "C:\\Report\\TotalReport1.docx",
  "Open": false
}
```

### Post请求参数

| 参数名 | 数据类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| Type | integer | 生成或更新计算书<br>0：生成计算书<br>1：更新计算书<br>是 | 生成或更新计算书<br>\*0-生成计算书<br>1-更新计算书 |
| OutFilePath | string | 否 | 生成计算书路径及文件名<br>\*未设置时用默认路径 |
| RefFilePath | string | 否 | 模板路径<br>\*Type=1 时必填 |
| Open | boolean | 否 | 是否打开报告 |
