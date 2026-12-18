# 108. DB – Dynamic Loads（動力載重）

> **非官方參考譯文**，原文為 [108_DB_Dynamic_Loads.md](../108_DB_Dynamic_Loads.md)。Key、URI、取值與程式碼保持不變；以原文章節與 MIDAS 官方文章為準。

與動力載重相關的資料庫 API。  
包括反應譜 (Response Spectrum) 函數和載重狀況，以及時程 (Time History) 全局控制、函數、載重狀況。

> **Base URL**
> - MIDAS CIVIL NX : `https://moa-engineers.midasit.com:443/civil`
> - MIDAS GEN NX   : `https://moa-engineers.midasit.com:443/gen`
>
> **認證** : 所有請求頭都要包含 `MAPI-Key: <your-api-key>`

---

## 目錄<a id="contents"></a>

| # | Endpoint | 說明 |
|---|----------|------|
| 1 | [/db/SPFC](#db-spfc) | 反應譜函數 |
| 2 | [/db/SPLC](#db-splc) | 反應譜載重狀況 |
| 3 | [/db/THGC](#db-thgc) | 時程全局控制 |
| 4 | [/db/THGC-M1](#db-thgc-m1) | 時程全局控制 (Hyper-S) |
| 5 | [/db/THOO-M1](#db-thoo-m1) | 時程輸出選項 (Hyper-S) |
| 6 | [/db/THIS](#db-this) | 時程載重狀況 |
| 7 | [/db/THIS-M1](#db-this-m1) | 時程載重狀況 (Hyper-S) |
| 8 | [/db/THFC](#db-thfc) | 時程函數 |
| 9 | [/db/THGA](#db-thga) | 地面加速度 |
| 10 | [/db/THNL](#db-thnl) | 動力節點載重 |
| 11 | [/db/THSL](#db-thsl) | 時變靜力載重 |
| 12 | [/db/THMS](#db-thms) | 多點激勵 |

---

## 1. /db/SPFC – Response Spectrum Functions（反應譜函數）<a id="db-spfc"></a>

定義反應譜函數。  
通過 `STR.SPEC_CODE` 值支持使用者自定義、韓國規範、美國規範、Eurocode、中國、印度、台灣等多種設計規範。

### 1-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/SPFC` | 查詢全部反應譜函數 |
| `GET` | `{base_url}/db/SPFC/{id}` | 查詢指定 ID 的反應譜函數 |
| `POST` | `{base_url}/db/SPFC` | 創建反應譜函數 |
| `PUT` | `{base_url}/db/SPFC` | 整體修改反應譜函數 |
| `PUT` | `{base_url}/db/SPFC/{id}` | 修改指定 ID 的反應譜函數 |
| `DELETE` | `{base_url}/db/SPFC` | 刪除全部反應譜函數 |
| `DELETE` | `{base_url}/db/SPFC/{id}` | 刪除指定 ID 的反應譜函數 |

### 1-2. 通用參數（所有規範類型）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | RS 函數名稱 | `NAME` | String | - | Required |
| 2 | 譜資料類型 (1=歸一化加速度, 2=加速度, 3=速度, 4=位移) | `iTYPE` | Integer | - | Required |
| 3 | 縮放方法 (0=Scale Factor, 1=Max Value) | `iMETHOD` | Integer | 0 | Optional |
| 4 | 縮放值 | `SCALE` | Number | - | Required |
| 5 | 重力加速度（僅適用于歸一化加速度類型） | `GRAV` | Number | - | Required |
| 6 | 阻尼比 | `DRATIO` | Number | 0.05 | Optional |
| 7 | 說明 | `DESC` | String | Blank | Optional |

---

#### 1-2-A. User Type

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 8 | 函數資料陣列 | `aFUNC` | Array[Object] | - | Required |
| (1) | 周期 (sec) | `PERIOD` | Number | - | Required |
| (2) | 值（因資料類型而異） | `VALUE` | Number | - | Required |

**Request Body 範例 (User Type)**

```json
{
  "Assign": {
    "1": {
      "NAME": "RS_func",
      "iTYPE": 1,
      "iMETHOD": 0,
      "SCALE": 1,
      "GRAV": 9.806,
      "DRATIO": 0.05,
      "DESC": "",
      "aFUNC": [
        { "PERIOD": 0,    "VALUE": 0.11  },
        { "PERIOD": 0.06, "VALUE": 0.308 },
        { "PERIOD": 0.12, "VALUE": 0.308 },
        { "PERIOD": 0.3,  "VALUE": 0.308 },
        { "PERIOD": 0.36, "VALUE": 0.2567},
        { "PERIOD": 0.6,  "VALUE": 0.154 },
        { "PERIOD": 1.2,  "VALUE": 0.077 }
      ]
    }
  }
}
```

---

#### 1-2-B. Korea Type

通過 `STR` 物件的 `SPEC_CODE` 值選擇韓國設計規範。

| SPEC_CODE 值 | 說明 |
|---|---|
| `"KDS(41-17-00:2019)"` | KDS 41 17 00 : 2019 耐震設計規範 |
| `"KDS(17-10-00:2018)"` | KDS 17 10 00 : 2018 公路橋梁耐震設計規範 |
| `"KS_BRG"` | 韓國橋梁規範 |
| `"KBC2016"` | KBC 2016 |
| `"KBC2009"` | KBC 2009 |
| `"KBC2005"` | KBC 2005 |
| `"KS2000"` | KS 2000 |

**KDS(41-17-00:2019) 追加參數**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 8 | 規範資料 (STR 物件) | `STR` | Object | - | Required |
| (1) | 設計譜規範 | `SPEC_CODE` | `"KDS(41-17-00:2019)"` | - | Required |
| 9 | 選項資料 (OPT 物件) | `OPT` | Object | - | Optional |
| (1) | 場地分類 (0=S1, 1=S2, 2=S3, 3=S4, 4=S5, 5=S6) | `SC_` | Integer | 0 | Optional |
| (2) | 地震區 (0=分區1, 1=分區2) | `iSEISZONE` | Integer | 0 | Optional |
| 10 | 係數資料 (VAL 物件) | `VAL` | Object | - | Required |
| (1) | 譜反應加速度 [Sds, Sd1] | `aSRA` | Array[Number, 2] | - | Required |
| (2) | 場地放大係數 [Fa, Fv] | `aSCP` | Array[Number, 2] | - | Required |
| (3) | 最大周期 | `PERIOD` | Number | - | Required |
| (4) | 用途係數 (Ie) | `IE` | Number | - | Required |
| (5) | 反應修正係數 (R) | `R_` | Number | - | Required |
| (6) | EPA (分區係數) | `ZONEFACTOR` | Number | - | Required |
| 11 | 計算選項 | `CALC_OPT` | Boolean | false | Create Only |

**KDS(17-10-00:2018) 追加參數**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| (1) | 場地分類 (0=S1 ~ 5=S6) | `SC_` | Integer | 0 | Optional |
| (2) | 地震區 (0=分區1, 1=分區2) | `iSEISZONE` | Integer | 0 | Optional |
| VAL.(1) | 場地放大係數 [Fa, Fv] | `aSCP` | Array[Number, 2] | - | Required |
| VAL.(2) | 最大周期 | `PERIOD` | Number | - | Required |
| VAL.(3) | 地震風險係數 (I) | `IE` | Number | - | Required |

**KS_BRG (韓國橋梁) 追加參數**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| VAL.(1) | 地震區係數 (Ar): Area I=0.11, Area II=0.07 | `EPA` | Number | - | Required |
| VAL.(2) | 最大周期 | `PERIOD` | Number | - | Required |
| VAL.(3) | 場地剖面類型 (S1=1.0, S2=1.2, S3=1.5, S4=2.0) | `SPTYPE` | Number | - | Required |
| VAL.(4) | 用途係數 (I) | `IE` | Number | - | Required |
| VAL.(5) | 反應修正係數 (R) | `R_` | Number | - | Required |

**Request Body 範例 (KDS 41-17-00:2019)**

```json
{
  "Assign": {
    "2": {
      "NAME": "KDS_2019_func",
      "iTYPE": 1,
      "iMETHOD": 0,
      "SCALE": 1,
      "GRAV": 9.806,
      "DRATIO": 0.05,
      "STR": { "SPEC_CODE": "KDS(41-17-00:2019)" },
      "OPT": { "SC_": 2, "iSEISZONE": 0 },
      "VAL": {
        "aSRA": [0.22, 0.154],
        "aSCP": [1.0, 1.5],
        "PERIOD": 4.0,
        "IE": 1.2,
        "R_": 5.0,
        "ZONEFACTOR": 0.22
      }
    }
  }
}
```

---

#### 1-2-C. US Type

| SPEC_CODE 值 | 說明 |
|---|---|
| `"AASHTO-LRFD12"` | AASHTO LRFD 2012 |
| `"IBC2012"` | IBC 2012 |
| `"IBC2009"` | IBC 2009 |
| `"IBC2000"` | IBC 2000 |
| `"UBC97"` | UBC 1997 |
| `"UBC88"` | UBC 1988 |

**Request Body 範例 (IBC 2012)**

```json
{
  "Assign": {
    "3": {
      "NAME": "IBC2012_func",
      "iTYPE": 1,
      "iMETHOD": 0,
      "SCALE": 1,
      "GRAV": 9.806,
      "DRATIO": 0.05,
      "STR": { "SPEC_CODE": "IBC2012" },
      "OPT": { "SC_": 2 },
      "VAL": {
        "aSRA": [0.5, 0.2],
        "aSCP": [1.0, 1.5],
        "PERIOD": 4.0,
        "IE": 1.0,
        "R_": 5.0
      }
    }
  }
}
```

---

#### 1-2-D. Eurocode Type

| SPEC_CODE 值 | 說明 |
|---|---|
| `"EURO2004"` | Eurocode 8 (2004) |
| `"EURO1996"` | Eurocode 8 (1996) |
| `"EURO1996_ELA"` | Eurocode 8 (1996) Elastic |

**EURO2004 主要追加參數**

| 說明 | Key | 備註 |
|------|-----|------|
| 譜類型 (1=Elastic, 2=Design) | `SPECTYPE` | OPT 物件 |
| 場地類型 (0=A, 1=B, 2=C, 3=D, 4=E) | `GROUTYPE` | OPT 物件 |
| 國家附錄代碼 | `NATIONALANNEX` | OPT 物件 |

**Request Body 範例 (EURO2004)**

```json
{
  "Assign": {
    "4": {
      "NAME": "EURO2004_func",
      "iTYPE": 1,
      "iMETHOD": 0,
      "SCALE": 1,
      "GRAV": 9.806,
      "DRATIO": 0.05,
      "STR": { "SPEC_CODE": "EURO2004" },
      "OPT": {
        "SPECTYPE": 1,
        "GROUTYPE": 1,
        "NATIONALANNEX": "EN"
      },
      "VAL": {
        "ag": 0.25,
        "PERIOD": 4.0,
        "IE": 1.0
      }
    }
  }
}
```

---

#### 1-2-E. China Type

> ⚠️ 2026-08-25 確認：舊文檔完全沒有記錄 China/Japan/Taiwan/India/Other Countries Type（與 MVHL 相同類型的遺漏）。依據原文 [Response Spectrum Functions - China](https://support.midasuser.com/hc/en-us/articles/39473334759065)，在 9 個規範中僅對最新且最具代表性的 GB50011-2010 完整記錄全部字段，其餘 8 個整理為 SPEC_CODE 對應表（SECT/TDMT 原則）。

| SPEC_CODE 值 | 說明 |
| --- | --- |
| `"CH2010"` | China (GB50011-2010) — 見下方代表範例 |
| `"GB50111_2006"` | China (GB50111-2006) |
| `"CH2001"` | China (GB50011-2001) |
| `"CHSH2003"` | China Shanghai (DGJ08-9-2003) |
| `"CH_BRG89"` | China (JTJ004-89) |
| `"JTG/T 2231-01-2020"` | China (JTG/T 2231-01-2020) |
| `"JTG/T B02-01-2008"` | China (JTG/T B02-01-2008) |
| `"CH_GBJ111_87"` | China (GBJ11-87) |
| `"CJJ 166-2011"` | China (CJJ 166-2011) |

**GB50011-2010 追加參數**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 8-(2) | 設計地震烈度 (Seismic Fortification Intensity) | `SFI`(STR) | String | `"0.05g"` | Optional |
| 8-(3) | 場地類别 (I0/I1/II/III/IV) | `SC_`(STR) | String | `"I0"` | Optional |
| 8-(4) | 地震影響 (Frequent/Middle/Scarce) | `EQ_`(STR) | String | – | Required |
| 9-(1) | 震源類型 (0/1/2) | `NSC`(OPT) | Integer | 0 | Optional |
| 9-(2) | 名義橫向力 (0=剪力差, 1=慣性力) | `nLForce`(OPT) | Integer | 0 | Optional |
| 10-(1) | 設計特徵周期 [Tg, Tg1, Tg2]（GB50011-2010 僅使用 Tg） | `aTG`(VAL) | Array[Number,3] | – | Required |
| 10-(2) | 阻尼比 | `DP`(VAL) | Number | – | Required |
| 10-(3) | 最大地震影響係數 | `MaxEQ`(VAL) | Number | – | Required |
| 10-(4) | 最大周期 | `PERIOD`(VAL) | Number | – | Required |

**Request Body 範例 (GB50011-2010)**

```json
{
  "Assign": {
    "5": {
      "NAME": "China(GB50011-10)",
      "iTYPE": 1,
      "iMETHOD": 0,
      "SCALE": 1,
      "GRAV": 9.806,
      "DRATIO": 0.05,
      "STR": { "SPEC_CODE": "CH2010", "SFI": "0.10g", "SC_": "II", "EQ_": "MIDDLE" },
      "OPT": { "NSC": 1, "nLForce": 0 },
      "VAL": { "aTG": [0.4, 0, 0], "DP": 0.05, "MaxEQ": 0.23, "PERIOD": 6 },
      "CALC_OPT": true
    }
  }
}
```

---

#### 1-2-F. Japan Type

| SPEC_CODE 值 | 說明 |
| --- | --- |
| `"JPN2000"` | Japan (Arch. 2000) |
| `"JP_BRG2017"` | Japan (Bridge 2017, 僅限 MIDAS CIVIL NX JP 版本) |
| `"JP_BRG2012"` | Japan (Bridge 2012, 僅限 MIDAS CIVIL NX JP 版本) |
| `"JP_BRG2002"` | Japan (Bridge 2002) |

**JPN2000(Arch.2000) 追加參數**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9-(1) | 地震地區係數 (Z) 0=1.0/1=0.9/2=0.8/3=0.7 | `iSEISZONEFACTOR`(OPT) | Integer | 0 | Optional |
| 9-(2) | 場地類别 (I/II/III) | `SOILCLASS`(OPT) | Integer | 0 | Optional |
| 10-(1) | 最大周期 | `PERIOD`(VAL) | Number | – | Required |
| 10-(2) | 底部剪力係數 (Co) | `CO`(VAL) | Number | – | Required |

**Bridge2017/2012/2002 通用追加參數**（僅 SPEC_CODE 不同）

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9-(1) | 場地類别 (I/II/III) | `SOILCLASS`(OPT) | Integer | 0 | Optional |
| 9-(2) | 地震地區 (Bridge2017/2012: A1/A2/B1/B2/C, Bridge2002: A/B/C) | `iSEISZONE`(OPT) | Integer | 0 | Optional |
| 9-(3) | 地震輸入方法 (Level1/Level2 Type I/Level2 Type II) | `iEQMETHOD`(OPT) | Integer | 0 | Optional |
| 10-(1) | 最大周期 | `PERIOD`(VAL) | Number | – | Required |
| 10-(2) | 修正係數 (Cz) — ⚠️ MIDAS 會以其他值自動計算，輸入值被忽略 | `CZ`(VAL) | Number | – | Required |

**Request Body 範例 (JPN2000)**

```json
{
  "Assign": {
    "6": {
      "NAME": "JP2000",
      "iTYPE": 1,
      "iMETHOD": 0,
      "SCALE": 1,
      "GRAV": 9.806,
      "DRATIO": 0.05,
      "STR": { "SPEC_CODE": "JPN2000" },
      "OPT": { "iSEISZONEFACTOR": 2, "SOILCLASS": 1 },
      "VAL": { "PERIOD": 6, "CO": 0.2 },
      "CALC_OPT": true
    }
  }
}
```

---

#### 1-2-G. Taiwan Type

> ⚠️ 原文 [Response Spectrum Functions - Taiwan](https://support.midasuser.com/hc/en-us/articles/39473471043737) 本身是涵蓋 7 個規範的大型文章，因此僅對最新的 Taiwan(2022) 完整記錄全部字段。

| SPEC_CODE 值 | 說明 |
| --- | --- |
| `"TAIWAN(2022)"` | Taiwan 2022 — 見下方代表範例 |
| `"TAIWAN06"` | Taiwan 2006 |
| `"TAIWAN99H"` | Taiwan 1999 Horizontal |
| `"TAIWAN99V"` | Taiwan 1999 Vertical |
| `"TAIWAN(2011)"` | Taiwan Bridge 98 |
| `"TAIWAN89H_BRG"` | Taiwan Bridge 89 Horizontal |
| `"TAIWAN89V_BRG"` | Taiwan Bridge 89 Vertical |

**Taiwan(2022) 追加參數**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9-(1) | 場地類别 (Type1/2/3/User Input) | `SOILCLASS`(OPT) | Integer | 0 | Optional |
| 9-(2) | 地震區 (General/Near Fault/Taipei Basin) | `iSEISZONE`(OPT) | Integer | 0 | Optional |
| 9-(3) | 譜方向 (0=水平/1=豎向) | `iSPECTYPE`(OPT) | Integer | 0 | Optional |
| 9-(4) | 譜用途 (0=Design/1=Small-Medium/2=Maximum) | `iSPECUSE`(OPT) | Integer | 0 | Optional |
| 9-(5) | 細分區 (Taipei Basin I~IV/User Input，分區為 Taipei Basin 時) | `iSUBZONE`(OPT) | Integer | 0 | Optional |
| 10-(1) | 水平譜加速度 [Sds,Sd1,Sms,Sm1] (General/Near Fault 分區) | `aSRA`(VAL) | Array[Number,4] | – | Required |
| 10-(2) | 台北盆地譜加速度 [Sds_t,Sd1_t,Sms_t,Sm1_t] (Taipei Basin 分區) | `aSRA_T`(VAL) | Array[Number,4] | – | Required |
| 10-(3) | 近斷層地震影響 [Nda,Ndv,Nma,Nmv] (Near Fault 分區) | `aNSF`(VAL) | Array[Number,4] | – | Required |
| 10-(4) | 場地放大係數 [Fda,Fdv,Fma,Fmv] (General/Near Fault 分區) | `aSMF`(VAL) | Array[Number,4] | – | Required |
| 10-(5) | 阻尼比 (%) | `DP`(VAL) | Number | – | Required |
| 10-(6) | 最大周期 | `PERIOD`(VAL) | Number | – | Required |
| 10-(7) | 用途係數 (I) | `IF`(VAL) | Number | – | Required |
| 10-(8) | 地震放大係數 (ay) | `SMFACTOR`(VAL) | Number | – | Required |
| 10-(9) | 反應修正係數 (R) | `RMFACTOR`(VAL) | Number | – | Required |
| 10-(10) | 基本周期 (T1) | `FUNDAMENTAL_PERIOD`(VAL) | Number | – | Required |

**Request Body 範例 (Taiwan 2022, Near Fault Zone)**

```json
{
  "Assign": {
    "7": {
      "NAME": "Taiwan(2022)",
      "iTYPE": 1,
      "iMETHOD": 0,
      "SCALE": 1,
      "GRAV": 9.806,
      "DRATIO": 0.05,
      "STR": { "SPEC_CODE": "TAIWAN(2022)" },
      "OPT": {"SOILCLASS": 0, "iSEISZONE": 1, "iSPECTYPE": 0, "iSPECUSE": 1, "iSUBZONE": 0},
      "VAL": {
        "aSRA": [0.5, 0.3, 0.7, 0.4],
        "aSRA_T": [0.6, 0.8, 1.6, 1.6],
        "aNSF": [0.8, 0.45, 1, 0.6],
        "aSMF": [1, 1, 1, 1],
        "DP": 5, "PERIOD": 6, "IF": 1, "SMFACTOR": 1, "RMFACTOR": 1.6,
        "FUNDAMENTAL_PERIOD": 0.09
      },
      "CALC_OPT": true
    }
  }
}
```

---

#### 1-2-H. India Type

| SPEC_CODE 值 | 說明 |
| --- | --- |
| `"IS1893(2016)"` | India (IS1893:2016) |
| `"IS2002"` | India (IS1893:2002) |
| `"IRC:SP:114-2018"` | India (IRC:SP:114-2018) |

**通用追加參數（3 個規範通用）**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9-(1) | 場地類别 (I=Rock/Hard·II=Medium·III=Soft) | `SOILCLASS`(OPT) | Integer | 0 | Optional |
| 9-(2) | 地震區 (II 0.10/III 0.16/IV 0.24/V 0.36，IRC:SP:114-2018 另支持 User Defined=4) | `iSEISZONE`(OPT) | Integer | 0 | Optional |
| 10-(1) | 阻尼比 (%) | `DP`(VAL) | Number | – | Required |
| 10-(2) | 最大周期 | `PERIOD`(VAL) | Number | – | Required |
| 10-(3) | 用途係數 (I) | `IE`(VAL) | Number | – | Required |
| 10-(4) | 反應折減係數 (R) | `R_`(VAL) | Number | – | Required |
| 10-(5) | 阻尼放大係數（固定為 1） | `DPFAC`(VAL) | Integer | – | Required |
| 10-(6) | 使用者自定義地震區值 (IRC:SP:114-2018，僅當 `iSEISZONE`=4 時) | `USERDEFSEISZONE`(VAL) | Number | – | Required |

**Request Body 範例 (IS1893:2016)**

```json
{
  "Assign": {
    "8": {
      "NAME": "IS1893(2016)",
      "iTYPE": 1,
      "iMETHOD": 0,
      "SCALE": 1,
      "GRAV": 9.806,
      "DRATIO": 0.05,
      "STR": { "SPEC_CODE": "IS1893(2016)" },
      "OPT": { "SOILCLASS": 0, "iSEISZONE": 0 },
      "VAL": { "DP": 5, "PERIOD": 6, "IE": 1, "R_": 3, "DPFAC": 1 },
      "CALC_OPT": true
    }
  }
}
```

---

#### 1-2-I. Other Countries Type

> ⚠️ 原文 [Response Spectrum Functions - Other Countries](https://support.midasuser.com/hc/en-us/articles/39508838720153) 是涵蓋 8 個國家規範的大型文章，因此僅對字段最簡單的 Canada(NBC95) 完整記錄，其餘只保留 SPEC_CODE 對應關係。

| SPEC_CODE 值 | 說明 |
| --- | --- |
| `"NBC95"` | Canada (NBC 1995) — 見下方代表範例 |
| `"NTC2018"` | Italy (NTC 2018) |
| `"DPWH-LRFD BSDS(2013)"` | Philippines (DPWH-LRFD BSDS 2013) |
| `"AS 5100.2(2017)"` | Australia (AS 5100.2:2017) |
| `"NSR-10"` | Colombia (NSR-10) |
| `"P100-1(2013)"` | Romania (P100-1:2013) |
| `"SP 268.1325800.2016"` | Russia (SP 268.1325800.2016) |
| `"DPT.1301/1302-61:2018"` | Thailand (DPT.1301/1302-61:2018) |

**Canada NBC95 追加參數**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| 9-(1) | 加速度分區 (Za, 0~6) | `ZA`(OPT) | Integer | 0 | Optional |
| 9-(2) | 速度分區 (Zv, 0~6) | `ZV`(OPT) | Integer | 0 | Optional |
| 10-(1) | 最大周期 | `PERIOD`(VAL) | Number | – | Required |
| 10-(2) | 分區速度比 (v) | `V`(VAL) | Number | – | Required |

**Request Body 範例 (Canada NBC95)**

```json
{
  "Assign": {
    "9": {
      "NAME": "NBC1995",
      "iTYPE": 1,
      "iMETHOD": 0,
      "SCALE": 1,
      "GRAV": 9.806,
      "DRATIO": 0.05,
      "STR": { "SPEC_CODE": "NBC95" },
      "OPT": { "ZA": 2, "ZV": 3 },
      "VAL": { "PERIOD": 6, "V": 0.15 },
      "CALC_OPT": true
    }
  }
}
```

---

### 1-3. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 1) User Type 응답 스펙트럼 함수 생성 ────────────────────────────────────
payload_user = {
    "Assign": {
        "1": {
            "NAME": "RS_UserDefined",
            "iTYPE": 1,       # Normalized Acceleration
            "iMETHOD": 0,     # Scale Factor
            "SCALE": 1.0,
            "GRAV": 9.806,
            "DRATIO": 0.05,
            "aFUNC": [
                {"PERIOD": 0.0,  "VALUE": 0.110},
                {"PERIOD": 0.06, "VALUE": 0.308},
                {"PERIOD": 0.12, "VALUE": 0.308},
                {"PERIOD": 0.30, "VALUE": 0.308},
                {"PERIOD": 0.60, "VALUE": 0.154},
                {"PERIOD": 1.20, "VALUE": 0.077},
                {"PERIOD": 4.00, "VALUE": 0.023}
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/SPFC", json=payload_user, headers=HEADERS)
print("User SPFC POST:", resp.status_code)

# ── 2) KDS 41-17-00:2019 응답 스펙트럼 함수 생성 ────────────────────────────
payload_kds = {
    "Assign": {
        "2": {
            "NAME": "RS_KDS2019",
            "iTYPE": 1,
            "iMETHOD": 0,
            "SCALE": 1.0,
            "GRAV": 9.806,
            "DRATIO": 0.05,
            "STR": {"SPEC_CODE": "KDS(41-17-00:2019)"},
            "OPT": {"SC_": 2, "iSEISZONE": 0},
            "VAL": {
                "aSRA": [0.22, 0.154],
                "aSCP": [1.0, 1.5],
                "PERIOD": 4.0,
                "IE": 1.2,
                "R_": 5.0,
                "ZONEFACTOR": 0.22
            }
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/SPFC", json=payload_kds, headers=HEADERS)
print("KDS SPFC POST:", resp.status_code)

# ── 3) 전체 조회 ─────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/SPFC", headers=HEADERS)
print("SPFC GET:", resp.status_code, resp.json())

# ── 4) 특정 ID 삭제 ──────────────────────────────────────────────────────────
resp = requests.delete(f"{BASE_URL}/db/SPFC/1", headers=HEADERS)
print("SPFC DELETE/1:", resp.status_code)
```

<!-- om-fields:35963686253593 -->
**OM 原文補充字段 — Response Spectrum Functions - User Type ([35963686253593](https://support.midasuser.com/hc/en-us/articles/35963686253593))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`AG`, `AGR`, `ALPHA`, `BT`, `BYCODE`, `CDISTANCE`, `DEPTH`, `DIV`, `DP2`, `ETA1`, `ETA2`, `FO`, `GAMMA`, `IMPORTANT_BRIDGE`, `I_`, `K1`, `K2`, `K3`, `K4`, `KD`, `KH`, `KP`, `KPSI`, `KR`, `KW`, `LARGEBRIDEGE`, `METHOD`, `MU`, `PARATYPE`, `PGA`, `PHI`, `Q`, `Q0`, `REGION`, `RESIONTYPE`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `RMF`, `SCCOPT`, `SI`, `SMAX`, `SOILFACTOR`, `SOIL_CATEGORY`, `ST`, `TB`, `TC`, `TCSTAR`, `TD`, `TL`, `TS`, `XI`, `ZM`, `aEP`, `aIF`, `aMSRACC`, `aSC`, `bE2_005`, `bRELIEVE`, `bVACC`, `iGROUTYPE`, `iSEISSOURCETYPE`, `iSPTYPE`, `iVACC`

<!-- /om-fields -->

<!-- om-fields:39235144118297 -->
**OM 原文補充字段 — Response Spectrum Functions - Korea ([39235144118297](https://support.midasuser.com/hc/en-us/articles/39235144118297))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (7) | [KBC(2016)] Depth to MR | `"DEPTH"` | Number | - | **Required** |
| (4) | [KBC(2005)] Relieve Design Spectrum Acceleration | `"bRELIEVE"` | Boolean | false | Optional |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`AG`, `AGR`, `ALPHA`, `BT`, `BYCODE`, `CDISTANCE`, `DIV`, `DP2`, `ETA1`, `ETA2`, `FO`, `GAMMA`, `IMPORTANT_BRIDGE`, `I_`, `K1`, `K2`, `K3`, `K4`, `KD`, `KH`, `KP`, `KPSI`, `KR`, `KW`, `LARGEBRIDEGE`, `METHOD`, `MU`, `PARATYPE`, `PGA`, `PHI`, `Q`, `Q0`, `REGION`, `RESIONTYPE`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `SCCOPT`, `SI`, `SMAX`, `SOILFACTOR`, `SOIL_CATEGORY`, `ST`, `TB`, `TC`, `TCSTAR`, `TD`, `TL`, `TS`, `XI`, `ZM`, `aEP`, `aIF`, `aMSRACC`, `aSC`, `bE2_005`, `bVACC`, `iGROUTYPE`, `iSEISSOURCETYPE`, `iSPTYPE`, `iVACC`

<!-- /om-fields -->

<!-- om-fields:39235469691033 -->
**OM 原文補充字段 — Response Spectrum Functions - US ([39235469691033](https://support.midasuser.com/hc/en-us/articles/39235469691033))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | [AASHTO-LRFD6th(2012)] Peak Ground Acceleration Coefficient(PGA) ¹⁾ · Preset Value: 0.1, 0.2, 0.3, 0.4, 0.5 | `"PGA"` | Number | - | **Required** |
| (2) | [IBC2012(ASCE7-10)] Mapped Spectral Response Acceleration ¹⁾ · [Ss, S1] · Preset Value | `"aMSRACC"` | Array [Number,2] | - | **Required** |
| (4) | Long Transition Period(TL) | `"TL"` | Number | - | **Required** |
| (1) | [IBC2000(ASCE7-98)] Mapped Spectral Response Acceleration ¹⁾ · [Ss, S1] · Preset Value | `"aMSRACC"` | Array [Number,2] | - | **Required** |
| (1) | [UBC(1997)] Seismic Coefficients Calculation Option · Automatic: 0 · User Defined: 1 | `"SCCOPT"` | Integer | 0 | Optional |
| (2) | Soil Profile Type(S) · Sa: 0 · Sb: 1 · Sc: 2 · Sd: 3 · Se: 4 | `"iSPTYPE"` | Integer | 0 | Optional |
| (4) | Seismic Source Type · When Seismic Zone Factor is Zone4 · A: 0 · B: 1 · C: 2 | `"iSEISSOURCETYPE"` | Integer | 0 | Optional |
| (1) | Seismic Coefficients ²⁾ · [Ca, Cv] · Automatic: Value calculated · User Defined: Value input required | `"aSC"` | Array [Number,2] | - | **Required** |
| (3) | Closest Distance to Known Seismic Source(km) · When Seismic Zone Factor is Zone4 | `"CDISTANCE"` | Number | - | **Required** |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`AG`, `AGR`, `ALPHA`, `BT`, `BYCODE`, `DEPTH`, `DIV`, `DP2`, `ETA1`, `ETA2`, `FO`, `GAMMA`, `IMPORTANT_BRIDGE`, `I_`, `K1`, `K2`, `K3`, `K4`, `KD`, `KH`, `KP`, `KPSI`, `KR`, `KW`, `LARGEBRIDEGE`, `METHOD`, `MU`, `PARATYPE`, `PHI`, `Q`, `Q0`, `REGION`, `RESIONTYPE`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `SI`, `SMAX`, `SOILFACTOR`, `SOIL_CATEGORY`, `ST`, `TB`, `TC`, `TCSTAR`, `TD`, `TS`, `XI`, `ZM`, `aEP`, `aIF`, `bE2_005`, `bRELIEVE`, `bVACC`, `iGROUTYPE`, `iVACC`

<!-- /om-fields -->

<!-- om-fields:39235490544281 -->
**OM 原文補充字段 — Response Spectrum Functions - Eurocode ([39235490544281](https://support.midasuser.com/hc/en-us/articles/39235490544281))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | [Eurocode-8(2004)] Spectrum Parameters · When National Annex is Recommended / Type1: "TYPE_1" / Type2: "TYPE_2" / User Defined: "USER" | `"PARATYPE"` | String | "TYPE_1" | Optional |
| (5) | Region · When National Annex is Malaysia / Peninsular: "RG1" / Sabah: "RG2" / Sarawak: "RG3" | `"RESIONTYPE"` | String | "RG1" | Optional |
| (2) | Soil Factor(S) ²⁾ | `"SOILFACTOR"` | Number | - | **Required** |
| (3) | Tb ²⁾ · "TYPE_1", "TYPE2": Value calculated · User Defined: Value input required | `"TB"` | Number | - | **Required** |
| (4) | Tc ²⁾ · "TYPE_1", "TYPE2": Value calculated · User Defined: Value input required | `"TC"` | Number | - | **Required** |
| (5) | Td ²⁾ · "TYPE_1", "TYPE2": Value calculated · User Defined: Value input required | `"TD"` | Number | - | **Required** |
| (6) | Ref. Peak Ground Acceleration(AgR) | `"AGR"` | Number | - | **Required** |
| (7) | Importance Factor(I) ¹⁾ · Preset Value: 0.8, 1.0, 1.2, 1.4 | `"I_"` | Number | - | **Required** |
| (8) | Viscous Damping Ratio(xi) · When Spectrum Type is Horizontal(Vertical) Elastic Spectrum | `"XI"` | Number | - | **Required** |
| (9) | Behavior Factor(q) · When Spectrum Type is Horizontal(Vertical) Design Spectrum | `"Q"` | Number | - | **Required** |
| (2) | [Eurocode-8(1996) Design] Ductility Class(Kd) · High(1.0): 0 · Medium(0.75): 1 · Low(0.5): 2 | `"KD"` | Integer | 0 | Optional |
| (3) | Structural Regularity in Elevation(Kr) · Regular(1.0): 1 · Irregular(0.8): 1 | `"KR"` | Integer | 0 | Optional |
| (2) | Basic Behavior Factor(qo) ¹⁾ · Preset Value: 5.0, 4.5, 4.0, 3.5, 2.0 | `"Q0"` | Number | - | **Required** |
| (3) | Failure Mode Factor(Kw) | `"KW"` | Number | - | **Required** |
| (4) | Ratio of design ground acceleration to gravity acceleration(alpha) | `"ALPHA"` | Number | - | **Required** |
| (3) | [Eurocode-8(1996) Elastic] Design Ground Acceleration(g) | `"AG"` | Number | - | **Required** |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`BT`, `BYCODE`, `CDISTANCE`, `DEPTH`, `DIV`, `DP2`, `ETA1`, `ETA2`, `FO`, `GAMMA`, `IMPORTANT_BRIDGE`, `K1`, `K2`, `K3`, `K4`, `KH`, `KP`, `KPSI`, `LARGEBRIDEGE`, `METHOD`, `MU`, `PGA`, `PHI`, `REGION`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `SCCOPT`, `SI`, `SMAX`, `SOIL_CATEGORY`, `ST`, `TCSTAR`, `TL`, `TS`, `TYPE2`, `ZM`, `aEP`, `aIF`, `aMSRACC`, `aSC`, `bE2_005`, `bRELIEVE`, `bVACC`, `iGROUTYPE`, `iSEISSOURCETYPE`, `iSPTYPE`, `iVACC`

<!-- /om-fields -->

<!-- om-fields:39473334759065 -->
**OM 原文補充字段 — Response Spectrum Functions - China ([39473334759065](https://support.midasuser.com/hc/en-us/articles/39473334759065))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | [China(GB50111-2006)] Division of Characteristic period · 1: "1" · 2: "2" · 3: "3" | `"DIV"` | String | "1" | Optional |
| (1) | Important Bridge | `"IMPORTANT_BRIDGE"` | Boolean | false | Optional |
| (2) | [China(JTJ004-89)] Importance Factor(Ci) ¹⁾ · [Ci, Cs, Cd] · In China(JTJ004-89) only Ci is needed. · Preset Value: 0.6, 1.0, 1.3, 1.7 | `"aIF"` | Array [Number,3] | - | **Required** |
| (4) | Horizontal Seismic Coefficient(Kh) | `"KH"` | Number | - | **Required** |
| (3) | [China(JTG/T 2231-01-2020)] Bridge Type · A: "A" · B: "B" · C: "C" · D: "D" | `"BT"` | String | "A" | Optional |
| (4) | Characteristic period of zoning map · 0.35: "0.35" · 0.4: "0.4" · 0.45: "0.45" | `"ZM"` | String | "0.35" | Optional |
| (5) | Site Type · I0: "1" · I1: "2" · II: "3" · III: "4" · IV: "5" | `"ST"` | String | "1" | Optional |
| (6) | Seismic intensity · VI(0.05g): "6(0.05g)" · VII(0.1g): "7(0.1g)" · VII(0.15g): "7(0.15g)" · VIII(0.2g): "8(0.2g)" · VIII(0.3g): "8(0.3g)" · IX(0.4g): "9(0.4g)" | `"SI"` | String | "6(0.05g)" | Optional |
| (1) | Large or super large bridge(Express or first class highway) | `"LARGEBRIDEGE"` | Boolean | false | Optional |
| (2) | Vertical Response Spectrum | `"bVACC"` | Boolean | false | Optional |
| (2) | Important Coefficient(Ci) Site Coefficient(Cs) Damping Modify Coefficient(Cd) · [Ci, Cs, Cd] | `"aIF"` | Array [Number,3] | - | **Required** |
| (4) | Smax(=2.5*Ci*Cs*Cd*A) | `"SMAX"` | Number | - | **Required** |
| (5) | Site Type · I: "1" · II: "2" · III: "3" · IV: "4" | `"ST"` | String | "1" | Optional |
| (6) | Seismic intensity · 6(0.05g): "6(0.05g)" · 7(0.1g): "7(0.1g)" · 7(0.15g): "7(0.15g)" · 8(0.2g): "8(0.2g)" · 8(0.3g): "8(0.3g)" · 9(0.4g): "9(0.4g)" | `"SI"` | String | "6(0.05g)" | Optional |
| (2) | Vertical Spectrum Ratio(R) | `"bVACC"` | Boolean | false | Optional |
| (3) | When "bVACC" is True · BedRock: 0 · Soil: 1 | `"iVACC"` | Integer | 0 | Optional |
| (4) | Smax(=2.25*Ci*Cs*Cd*EPA) | `"SMAX"` | Number | - | **Required** |
| (6) | Damping Ratio | `"DP2"` | Number | - | **Required** |
| (3) | [China(GBJ11-87)] Horizontal Seismic Coefficient(Kh) | `"KH"` | Number | - | **Required** |
| (3) | [China(CJJ 166-2011)] Seismic Classification · b: "A" · c: "B" · d: "C" | `"BT"` | String | "A" | Optional |
| (4) | Design Characteristic Period · 0.35: "0.35" · 0.4: "0.4" · 0.45: "0.45" | `"ZM"` | String | "0.35" | Optional |
| (5) | Site Class · I: "1" · II: "2" · III: "3" · IV: "4" | `"ST"` | String | "1" | Optional |
| (1) | Vertical Response Spectrum | `"bVACC"` | Boolean | false | Optional |
| (2) | Increase 0.05s of characteristic period for Design Criteria E2 with Intensity 8 or 9 | `"bE2_005"` | Boolean | false | Optional |
| (2) | Seismic Wave Adjustment Factor(Ci) · [Ci, Cs, Cd] · In China(CJJ 166-2011) only Ci is needed | `"aIF"` | Array [Number,3] | - | **Required** |
| (3) | Smax(=2.25*A) | `"SMAX"` | Number | - | **Required** |
| (5) | Damping Ratio | `"DP2"` | Number | - | **Required** |
| (6) | Slope Adjustment Factor(eta1) | `"ETA1"` | Number | - | **Required** |
| (7) | Damping Adjustment Factor(eta2) | `"ETA2"` | Number | - | **Required** |
| (8) | Curve Decaying Exponential(gamma) | `"GAMMA"` | Number | - | **Required** |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`AG`, `AGR`, `ALPHA`, `BYCODE`, `CDISTANCE`, `DEPTH`, `FO`, `I_`, `K1`, `K2`, `K3`, `K4`, `KD`, `KP`, `KPSI`, `KR`, `KW`, `METHOD`, `MU`, `PARATYPE`, `PGA`, `PHI`, `Q`, `Q0`, `REGION`, `RESIONTYPE`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `SCCOPT`, `SOILFACTOR`, `SOIL_CATEGORY`, `TB`, `TC`, `TCSTAR`, `TD`, `TL`, `TS`, `XI`, `aEP`, `aMSRACC`, `aSC`, `bRELIEVE`, `iGROUTYPE`, `iSEISSOURCETYPE`, `iSPTYPE`

<!-- /om-fields -->

<!-- om-fields:39473375938969 -->
**OM 原文補充字段 — Response Spectrum Functions - Japan ([39473375938969](https://support.midasuser.com/hc/en-us/articles/39473375938969))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`AG`, `AGR`, `ALPHA`, `BT`, `BYCODE`, `CDISTANCE`, `DEPTH`, `DIV`, `DP2`, `ETA1`, `ETA2`, `FO`, `GAMMA`, `IMPORTANT_BRIDGE`, `I_`, `K1`, `K2`, `K3`, `K4`, `KD`, `KH`, `KP`, `KPSI`, `KR`, `KW`, `LARGEBRIDEGE`, `METHOD`, `MU`, `PARATYPE`, `PGA`, `PHI`, `Q`, `Q0`, `REGION`, `RESIONTYPE`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `SCCOPT`, `SI`, `SMAX`, `SOILFACTOR`, `SOIL_CATEGORY`, `ST`, `TB`, `TC`, `TCSTAR`, `TD`, `TL`, `TS`, `XI`, `ZM`, `aEP`, `aIF`, `aMSRACC`, `aSC`, `bE2_005`, `bRELIEVE`, `bVACC`, `iGROUTYPE`, `iSEISSOURCETYPE`, `iSPTYPE`, `iVACC`

<!-- /om-fields -->

<!-- om-fields:39473471043737 -->
**OM 原文補充字段 — Response Spectrum Functions - Taiwan ([39473471043737](https://support.midasuser.com/hc/en-us/articles/39473471043737))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (5) | [Taiwan(1999) Horizontal] Seismic Magnify Factor(ay) ¹⁾ · Preset Value: 1.2, 1.5 | `"ALPHA"` | Number | - | **Required** |
| (5) | [TaiwanBrg(89) Horizontal] Seismic Magnify Factor(ay) ¹⁾ · Preset Value: 1.65, 1.70, 1.90 | `"ALPHA"` | Number | - | **Required** |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`AG`, `AGR`, `BT`, `BYCODE`, `CDISTANCE`, `DEPTH`, `DIV`, `DP2`, `ETA1`, `ETA2`, `FO`, `GAMMA`, `IMPORTANT_BRIDGE`, `I_`, `K1`, `K2`, `K3`, `K4`, `KD`, `KH`, `KP`, `KPSI`, `KR`, `KW`, `LARGEBRIDEGE`, `METHOD`, `MU`, `PARATYPE`, `PGA`, `PHI`, `Q`, `Q0`, `REGION`, `RESIONTYPE`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `SCCOPT`, `SI`, `SMAX`, `SOILFACTOR`, `SOIL_CATEGORY`, `ST`, `TB`, `TC`, `TCSTAR`, `TD`, `TL`, `TS`, `XI`, `ZM`, `aEP`, `aIF`, `aMSRACC`, `aSC`, `bE2_005`, `bRELIEVE`, `bVACC`, `iGROUTYPE`, `iSEISSOURCETYPE`, `iSPTYPE`, `iVACC`

<!-- /om-fields -->

<!-- om-fields:39508760179097 -->
**OM 原文補充字段 — Response Spectrum Functions - India ([39508760179097](https://support.midasuser.com/hc/en-us/articles/39508760179097))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`AG`, `AGR`, `ALPHA`, `BT`, `BYCODE`, `CDISTANCE`, `DEPTH`, `DIV`, `DP2`, `ETA1`, `ETA2`, `FO`, `GAMMA`, `IMPORTANT_BRIDGE`, `I_`, `K1`, `K2`, `K3`, `K4`, `KD`, `KH`, `KP`, `KPSI`, `KR`, `KW`, `LARGEBRIDEGE`, `METHOD`, `MU`, `PARATYPE`, `PGA`, `PHI`, `Q`, `Q0`, `REGION`, `RESIONTYPE`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `SCCOPT`, `SI`, `SMAX`, `SOILFACTOR`, `SOIL_CATEGORY`, `ST`, `TB`, `TC`, `TCSTAR`, `TD`, `TL`, `TS`, `XI`, `ZM`, `aEP`, `aIF`, `aMSRACC`, `aSC`, `bE2_005`, `bRELIEVE`, `bVACC`, `iGROUTYPE`, `iSEISSOURCETYPE`, `iSPTYPE`, `iVACC`

<!-- /om-fields -->

<!-- om-fields:39508838720153 -->
**OM 原文補充字段 — Response Spectrum Functions - Other Countries ([39508838720153](https://support.midasuser.com/hc/en-us/articles/39508838720153))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| (4) | [Italy_NTC2018 H-ELASTIC] Spectrum Parameters · Standard Parameters: "T1", "T2", "T3", "T4" · User Defined: "USER" | `"PARATYPE"` | String | - | **Required** |
| (2) | Maximum Horizontal Acc. (ag) | `"AG"` | Number | - | **Required** |
| (3) | Amplification Factor (Fo) | `"FO"` | Number | - | **Required** |
| (4) | Period of Constant Hor.Acc. (Tc*) | `"TCSTAR"` | Number | - | **Required** |
| (5) | [Elastic Spectrum Type] Behavior Factor (q) | `"Q"` | Number | - | **Required** |
| (5) | [Design Spectrum Type] Viscous Damping Ratio (q) | `"XI"` | Number | - | **Required** |
| (7) | [User Define of Spectrum Parameter] Period of Constant Acceleration | `"TB"` | Number | - | **Required** |
| (8) | Period of Constant Velocity | `"TC"` | Number | - | **Required** |
| (9) | Period of Constant Displacement | `"TD"` | Number | - | **Required** |
| (1) | [Philippines_DPWH-LRFD BSDS(2013)] Ground Type · I: 0 · II: 1 · III: 2 | `"iGROUTYPE"` | Integer | 0 | Optional |
| (1) | Spectral Acceleration Coefficient at Period · [Ss, S1] | `"aMSRACC"` | Array [Number,2] | - | **Required** |
| (4) | Peak Ground Acceleration Coefficient(PGA) | `"PGA"` | Number | - | **Required** |
| (2) | [Australia_AS 5100.2(2017)] Probability Factor(kp) | `"KP"` | Number | - | **Required** |
| (4) | Design Ductility Factor(μ) | `"MU"` | Number | - | **Required** |
| (2) | [Colombia_NSR-10] Effective Peak Acc./Vel. ¹⁾ · [Aa, Av] · Preset Value | `"aEP"` | Array [Number,2] | - | **Required** |
| (6) | Phi | `"PHI"` | Number | - | **Required** |
| (3) | [Romania_P100-1(2013)] Spectrum Parameters · Tc=0.7s: "Tc=0.7s" · Tc=1.0s: "Tc=1.0s" · Tc=1.6s: "Tc=1.6s" · User Defined: "USER" | `"PARATYPE"` | String | - | **Required** |
| (2) | Tb ²⁾ · "Tc=0.7s", "Tc=1.0s", "Tc=1.6s": Value calculated · User Defined: Value input required | `"TB"` | Number | - | **Required** |
| (3) | Tc ²⁾ · "Tc=0.7s", "Tc=1.0s", "Tc=1.6s": Value calculated · User Defined: Value input required | `"TC"` | Number | - | **Required** |
| (4) | Td ²⁾ · "Tc=0.7s", "Tc=1.0s", "Tc=1.6s": Value calculated · User Defined: Value input required | `"TD"` | Number | - | **Required** |
| (5) | Design Ground Acceleration | `"AGR"` | Number | - | **Required** |
| (6) | Importance Factor ¹⁾ · Preset Value: 0.8, 1.0, 1.2, 1.4 | `"I_"` | Number | - | **Required** |
| (7) | Viscous Damping Ratio(xi) · When Spectrum Type is Horizontal(Vertical) Elastic Spectrum | `"XI"` | Number | - | **Required** |
| (8) | Behavior Factor(q) · When Spectrum Type is Horizontal(Vertical) Design Spectrum | `"Q"` | Number | - | **Required** |
| (1) | [Russia_SP 268.1325800.2016] Region Seismicity · 7: 0 · 8: 1 · 9: 2 · 10: 3 | `"RESION_SEISMICITY"` | Integer | 0 | Optional |
| (2) | Soil Category · I: 0 · II: 1 · III: 2 | `"SOIL_CATEGORY"` | Integer | 0 | Optional |
| (2) | K1 Factor | `"K1"` | Number | - | **Required** |
| (3) | K2 Factor | `"K2"` | Number | - | **Required** |
| (4) | K3 Factor | `"K3"` | Number | - | **Required** |
| (5) | K4 Factor | `"K4"` | Number | - | **Required** |
| (6) | KPsi Factor | `"KPSI"` | Number | - | **Required** |
| (3) | [Thailand_DPT.1301/1302-61:2018] Region · Bangkok: "Bangkok" · Region except Bangkok: "Region except Bangkok" | `"REGION"` | String | - | **Required** |
| (4) | Method · "By Table 1.4-4-5" | `"METHOD"` | String | - | **Required** |
| (2) | By Code · When Region is Region except Bangkok | `"BYCODE"` | Boolean | false | Optional |
| (3) | Risk Category · I: 0 · II: 1 · III: 2 · IV: 3 | `"RISK_CATEGORY"` | Integer | 0 | Optional |
| (2) | [Ss, S1] ¹⁾ · When Region is Region except Bangkok <strong> · </strong>Preset Value / Ss: 0.25, 0.50, 0.75, 1.00, 1.25 / S1: 0.10, 0.20, 0.30, 0.40, 0.50 | `"aMSRACC"` | Array [Number,2] | - | **Required** |

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`ALPHA`, `BT`, `CDISTANCE`, `DEPTH`, `DIV`, `DP2`, `ETA1`, `ETA2`, `GAMMA`, `IMPORTANT_BRIDGE`, `KD`, `KH`, `KR`, `KW`, `LARGEBRIDEGE`, `Q0`, `RESIONTYPE`, `SCCOPT`, `SI`, `SMAX`, `SOILFACTOR`, `ST`, `TL`, `TS`, `ZM`, `aIF`, `aSC`, `bE2_005`, `bRELIEVE`, `bVACC`, `iSEISSOURCETYPE`, `iSPTYPE`, `iVACC`

<!-- /om-fields -->


---

## 2. /db/SPLC – Response Spectrum Load Cases（反應譜載重狀況）<a id="db-splc"></a>

定義反應譜載重狀況。

### 2-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/SPLC` | 全部查詢 |
| `GET` | `{base_url}/db/SPLC/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/SPLC` | 創建 |
| `PUT` | `{base_url}/db/SPLC` | 全部修改 |
| `PUT` | `{base_url}/db/SPLC/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/SPLC` | 全部刪除 |
| `DELETE` | `{base_url}/db/SPLC/{id}` | 刪除指定 ID |

### 2-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 載重狀況名稱 | `NAME` | String | - | Required |
| 2 | 說明 | `DESC` | String | Blank | Optional |
| 3 | 方向 (`"XY"` 或 `"Z"`) | `DIR` | String | `"XY"` | Optional |
| 4 | 激勵角度 | `ANGLE` | Number | 0 | Optional |
| 5 | 比例係數 | `SCALE` | Number | - | Required |
| 6 | 周期修正係數 | `PMFT` | Number | - | Required |
| 7 | 譜函數名稱列表 | `aFUNCNAME` | Array[String] | - | Required |
| 8 | 譜資料插值方法 (`"LINEAR"` / `"LOG"`) | `INTERP` | String | `"LINEAR"` | Optional |
| 9 | 振型組合方法 (`"SRSS"` / `"CQC"` / `"ABS"` / `"Linear"`) | `COMTYPE` | String | `"CQC"` | Optional |
| 10 | 結果中添加符號 | `bADDSIGN` | Boolean | false | Optional |
| 11 | 符號添加方法 (0=主振型方向, 1=絕對最大值方向) | `iSIGNTYPE` | Integer | 1 | Optional |
| 12 | 振型選擇 | `bMODE` | Boolean | - | Optional |
| 13 | 使用的振型列表 | `aUSEMODE` | Array[Object] | - | Optional |
| (1) | 是否使用該振型 | `bUSE` | Boolean | - | Optional |
| (2) | 振型係數 | `MSFACTOR` | Number | - | Optional |
| 14 | 是否應用阻尼方法 | `bDAMP` | Boolean | false | Optional |
| 15 | 是否修正阻尼比 | `bCDAMP` | Boolean | false | Optional |
| 16 | 阻尼方法 (1=Modal, 2=Mass&Stiff, 3=StrainEnergy) | `iMDTYPE` | Integer | - | Required (bDAMP=true 時) |

**Modal 阻尼追加參數**

| 說明 | Key | 值類型 |
|------|-----|------------|
| 全部振型阻尼比 | `DALL` | Number |
| 各振型阻尼比列表 | `aDAMPING` | Array[Object] |
| - 振型號 | `iMODE` | Integer |
| - 阻尼比 | `DAMPING` | Number |

**Mass & Stiffness Proportional 阻尼追加參數**

| 說明 | Key | 值類型 | 備註 |
|------|-----|------------|------|
| 阻尼類型 (1=直接指定, 2=由振型阻尼計算) | `iCOEF` | Integer | 必填 |
| 是否質量比例 | `bMASSP` | Boolean | - |
| 是否勁度比例 | `bSTIFFP` | Boolean | - |
| 質量比例係數 (iCOEF=1) | `MASSC` | Number | - |
| 勁度比例係數 (iCOEF=1) | `STIFFC` | Number | - |
| 計算方法 (1=頻率, 2=周期) | `iCALC` | Integer | iCOEF=2 時 |
| 振型 1 頻率/周期 | `FP1` | Number | iCOEF=2 時 |
| 振型 2 頻率/周期 | `FP2` | Number | iCOEF=2 時 |
| 振型 1 阻尼比 | `DR1` | Number | iCOEF=2 時 |
| 振型 2 阻尼比 | `DR2` | Number | iCOEF=2 時 |

**偶然偏心 (Accidental Eccentricity) 參數** *(GEN NX only)*

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 24 | 應用偶然偏心 | `bACCECC` | Boolean | false | Optional |
| 25 | 偏心資料 (true=自動, false=使用者自訂) | `bACCECC_AUTO` | Boolean | - | Required |
| 26 | 偏心比 | `ACCECC_PERCENT` | Number | - | Required |
| 27 | 是否考慮 GL 以下偏心 | `bACCECC_CONSIDER_GL` | Boolean | - | Required |
| 28 | 最小偶然扭矩限制 | `bACCECC_MINIMUM_TORSION` | Boolean | - | Required |
| 29 | 偏心列表 | `aACCECC_ECCEN_LIST` | Array[Object] | - | Required |
| (1) | 樓層名稱 | `STORY` | String | - | Required |
| (2) | Cross 方向位置 | `CROSS` | Number | - | Required |
| (3) | Along 方向位置 | `ALONG` | Number | - | Required |

> ✅ **2026-09-06 確認已解決：** 此前（2026-08-25）原文 Specifications 表格把 `ACCECC_PERTCENT`（筆誤）寫成這樣，並將第 28 項 Key 與第 27 項重複誤寫為同一個 `bACCECC_CONSIDER_GL`；由于該字段沒有範例，當時依據 JSON Schema 做了更正。2026-09-01 原文更新後**這兩處均已修正**（複核：`ACCECC_PERCENT` 出現 2 次、`PERTCENT` 出現 0 次，`bACCECC_MINIMUM_TORSION` 出現 2 次）。上表原本就是正確寫法，因此無需修改（原文 [Response Spectrum Load Cases](https://support.midasuser.com/hc/en-us/articles/35963719599641)）。
>
> ✅ **2026-09-28 官方已更新確認：** 原文 Specifications 表格中偏心列表的 Key 由 `"Along"` 更正為 `"ALONG"`，表格與 Schema 一致。上表保持有效。

**非耗散單元設計參數** *(GEN NX only)*

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 30 | 非耗散單元設計 | `bNDP` | Boolean | false | Optional |
| (1) | 非耗散係數 | `NDP` | Number | - | Required |

### 2-3. Request Body 範例

**基本（無阻尼）**

```json
{
  "Assign": {
    "1": {
      "NAME": "LC_RS_XY",
      "DIR": "XY",
      "ANGLE": 0,
      "SCALE": 1,
      "PMFT": 1,
      "bDAMP": false,
      "INTERP": "LOG",
      "COMTYPE": "CQC",
      "bADDSIGN": true,
      "iSIGNTYPE": 0,
      "bMODE": true,
      "aFUNCNAME": ["RS_func"],
      "aUSEMODE": [
        {"bUSE": true, "MSFACTOR": 1},
        {"bUSE": true, "MSFACTOR": 1},
        {"bUSE": true, "MSFACTOR": 1}
      ]
    }
  }
}
```

**應用 Modal 阻尼**

```json
{
  "Assign": {
    "2": {
      "NAME": "LC_RS_Modal_Damp",
      "DIR": "XY",
      "ANGLE": 0,
      "SCALE": 1,
      "PMFT": 1,
      "bDAMP": true,
      "INTERP": "LOG",
      "COMTYPE": "CQC",
      "bADDSIGN": true,
      "iSIGNTYPE": 0,
      "bMODE": true,
      "aFUNCNAME": ["RS_func"],
      "aUSEMODE": [
        {"bUSE": true, "MSFACTOR": 1},
        {"bUSE": true, "MSFACTOR": 1}
      ],
      "bCDAMP": true,
      "iMDTYPE": 1,
      "DALL": 0.05,
      "aDAMPING": [
        {"iMODE": 1, "DAMPING": 0.06},
        {"iMODE": 2, "DAMPING": 0.07}
      ]
    }
  }
}
```

**Mass & Stiffness Proportional 阻尼（直接指定）**

```json
{
  "Assign": {
    "3": {
      "NAME": "LC_RS_M_S_Direct",
      "DIR": "XY",
      "ANGLE": 0,
      "SCALE": 1,
      "PMFT": 1,
      "bDAMP": true,
      "INTERP": "LOG",
      "COMTYPE": "CQC",
      "bADDSIGN": true,
      "iSIGNTYPE": 0,
      "bMODE": true,
      "aFUNCNAME": ["RS_func"],
      "aUSEMODE": [{"bUSE": true, "MSFACTOR": 1}],
      "bCDAMP": false,
      "iMDTYPE": 2,
      "iCOEF": 1,
      "bMASSP": true,
      "MASSC": 1.1,
      "bSTIFFP": true,
      "STIFFC": 1.2
    }
  }
}
```

**Mass & Stiffness Proportional 阻尼（由振型阻尼計算）**

```json
{
  "Assign": {
    "4": {
      "NAME": "LC_RS_M_S_Calc",
      "DIR": "Z",
      "ANGLE": 0,
      "SCALE": 1,
      "PMFT": 1,
      "bDAMP": true,
      "INTERP": "LOG",
      "COMTYPE": "CQC",
      "bADDSIGN": true,
      "iSIGNTYPE": 0,
      "bMODE": true,
      "aFUNCNAME": ["RS_func"],
      "aUSEMODE": [{"bUSE": true, "MSFACTOR": 1}],
      "bCDAMP": false,
      "iMDTYPE": 2,
      "iCOEF": 2,
      "bMASSP": true,
      "bSTIFFP": true,
      "iCALC": 1,
      "FP1": 0.6,
      "FP2": 0.7,
      "DR1": 0.05,
      "DR2": 0.06
    }
  }
}
```

### 2-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 응답 스펙트럼 하중 케이스 생성 ──────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "RS_EQ_X",
            "DIR": "XY",
            "ANGLE": 0.0,
            "SCALE": 1.0,
            "PMFT": 1.0,
            "bDAMP": True,
            "INTERP": "LOG",
            "COMTYPE": "CQC",
            "bADDSIGN": True,
            "iSIGNTYPE": 0,
            "bMODE": True,
            "aFUNCNAME": ["RS_KDS2019"],
            "aUSEMODE": [
                {"bUSE": True, "MSFACTOR": 1},
                {"bUSE": True, "MSFACTOR": 1},
                {"bUSE": True, "MSFACTOR": 1}
            ],
            "bCDAMP": True,
            "iMDTYPE": 1,      # Modal 감쇠
            "DALL": 0.05,
            "aDAMPING": []
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/SPLC", json=payload, headers=HEADERS)
print("SPLC POST:", resp.status_code)

# ── 전체 조회 ────────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/SPLC", headers=HEADERS)
print("SPLC GET:", resp.json())

# ── 특정 ID 수정 ─────────────────────────────────────────────────────────────
payload["Assign"]["1"]["SCALE"] = 1.2
resp = requests.put(f"{BASE_URL}/db/SPLC/1", json=payload, headers=HEADERS)
print("SPLC PUT/1:", resp.status_code)
```

<!-- om-fields:35963719599641 -->
**OM 原文補充字段 — Response Spectrum Load Cases ([35963719599641](https://support.midasuser.com/hc/en-us/articles/35963719599641))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

僅出現在 Schema 或請求範例中的 Key（可能含原文筆誤）：`bAUTO`, `iAUTOTYPE`

<!-- /om-fields -->


---

## 3. /db/THGC – Time History Global Control（時程全局控制）<a id="db-thgc"></a>

定義時程分析的全局控制參數。

> **僅限 CIVIL NX**（GEN NX 中不可用）

### 3-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/THGC` | 查詢全局控制 |
| `POST` | `{base_url}/db/THGC` | 創建全局控制 |
| `PUT` | `{base_url}/db/THGC` | 修改全局控制 |
| `DELETE` | `{base_url}/db/THGC` | 刪除全局控制 |

### 3-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 幾何非線性類型 (0=None, 1=Large Disp, 2=P-Delta) | `GNT` | Integer | - | Required |
| 2 | 初始載重類型 (0=非線性靜力分析, 1=導入靜力/施工階段結果) | `ILT` | Integer | 0 | Required |
| 3 | 初始載重列表 | `aILL` | Array[Object] | Empty | Optional |
| (1) | Static Load Case Name WHEN Construction stage load case (LCT: 18) · "Dead Load" · "Summation" · "Tendon Primary" · "Tendon Secondary" · "Erection Load" + number (e.g., "Erection Load 1") | `SLC` | String | - | Required |
| (2) | 比例係數 | `SF` | Real | - | Required |
| (3) | 載重狀況類型 (1=Static, 18=Construction) | `LCT` | Integer | - | Required |
| 4 | NL 初始載重忽略單元選項 | `IEPI` | Boolean | true | Optional |
| 5 | 增量步數 | `NSTEP` | Integer | 1 | Optional |
| 6 | 結果輸出方式 (false=僅最終步, true=步增量) | `bROT` | Boolean | false | Optional |
| 7 | 輸出步增量數 | `SNIO` | Integer | 1 | Optional |
| 8 | 允許不收斂 | `bPCF` | Boolean | true | Required |
| 9 | 最大子步數 | `MAXNS` | Integer | 10 | Required |
| 10 | 最大疊代次數 | `MAXIT` | Integer | 10 | Required |
| 11 | 使用位移範數 | `bDN` | Boolean | true | Optional |
| 12 | 使用載重範數 | `bFN` | Boolean | false | Optional |
| 13 | 使用能量範數 | `bEN` | Boolean | false | Optional |
| 14 | 位移範數值 | `DN` | Real | 0.001 | Optional |
| 15 | 載重範數值 | `FN` | Real | 0 | Optional |
| 16 | 能量範數值 | `EN` | Real | 0 | Optional |
| 17 | 使用線搜索方法 | `bULSM` | Boolean | false | Optional |
| 18 | 線搜索起始疊代次數 | `ULSM` | Integer | 5 | Optional |
| 19 | 輸出時程能量結果 | `ENERGYRESULT` | Boolean | true | Optional |
| 20 | 黏滯阻尼器 / 油阻尼器結果 | `SDVI` | Boolean | true | Optional |
| 21 | 黏彈性阻尼器結果 | `SDVE` | Boolean | true | Optional |
| 22 | 鋼阻尼器結果 | `SDST` | Boolean | true | Optional |
| 23 | 滯回隔震裝置結果 | `SDHY` | Boolean | true | Optional |
| 24 | 隔震裝置結果 | `SDIS` | Boolean | true | Optional |
| 25 | 模型降伏狀態 | `bMSSSTATUS` | Boolean | true | Optional |

### 3-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "GNT": 0,
      "ILT": 0,
      "aILL": [
        {"SLC": "Pretension",   "SF": 1.0, "LCT": 1},
        {"SLC": "EarthPressure","SF": 1.2, "LCT": 1}
      ],
      "IEPI": true,
      "NSTEP": 1,
      "bROT": false,
      "SNIO": 1,
      "bPCF": true,
      "MAXNS": 10,
      "MAXIT": 10,
      "bDN": true,
      "bFN": false,
      "bEN": false,
      "DN": 0.001,
      "FN": 0.001,
      "EN": 0.001,
      "bULSM": false,
      "ULSM": 5,
      "ENERGYRESULT": false,
      "SDVI": false,
      "SDVE": false,
      "SDST": false,
      "SDHY": false,
      "SDIS": false,
      "bMSSSTATUS": false
    }
  }
}
```

### 3-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 시간이력 전역 제어 생성 ──────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "GNT": 0,           # 기하 비선형 없음
            "ILT": 0,           # 비선형 정적 해석으로 초기 하중 처리
            "aILL": [
                {"SLC": "DL", "SF": 1.0, "LCT": 1}
            ],
            "IEPI": True,
            "NSTEP": 1,
            "bROT": False,
            "SNIO": 1,
            "bPCF": True,
            "MAXNS": 10,
            "MAXIT": 30,
            "bDN": True,
            "bFN": True,
            "bEN": False,
            "DN": 0.001,
            "FN": 0.001,
            "EN": 0.001,
            "bULSM": True,
            "ULSM": 5,
            "ENERGYRESULT": True,
            "SDVI": True,
            "SDVE": True,
            "SDST": True,
            "SDHY": True,
            "SDIS": True,
            "bMSSSTATUS": True
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/THGC", json=payload, headers=HEADERS)
print("THGC POST:", resp.status_code)
```

---

## 4. /db/THGC-M1 – Time History Global Control (Hyper-S)（時程全局控制 (Hyper-S)）<a id="db-thgc-m1"></a>

定義 Hyper-S 非線性時程全局控制。

> **僅限 CIVIL NX**（GEN NX 中不可用）

### 4-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/THGC-M1` | 查詢 |
| `PUT` | `{base_url}/db/THGC-M1` | 修改 |
| `DELETE` | `{base_url}/db/THGC-M1` | 刪除 |

### 4-2. 參數

**主要參數**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 幾何非線性類型 (0=None, 1=Large Disp, 2=P-Delta) | `GEO_NONL_TYPE` | Integer(enum) | - | Required |
| 2 | 初始載重類型 (0=非線性靜力分析, 0=導入靜力/施工階段結果) | `INIT_LOAD_TYPE` | Integer(enum) | - | Required |
| 3 | 初始載重列表 | `INIT_LOAD_LIST` | Array[Object] | - | Optional |
| (1) | Static Load Case Name WHEN Construction stage load case (LC_TYPE: "CS") · "Dead Load" · "Summation" · "Tendon Primary" · "Tendon Secondary" · "Erection Load" + number (e.g., "Erection Load 1") | `LC_NAME` | String | - | Required |
| (2) | 比例係數 | `SF` | Number | - | Required |
| (3) | Load Case Type · Static Load Case: "ST" · Construction Stage Load Case: "CS" | `LC_TYPE` | String | - | Required |
| 4 | 初始載重狀況增量步 | `INCREMENT_STEP` | Object | - | Optional |
| 5 | 疊代參數 | `ITER_PARAM` | Object | - | Required |
| 6 | NL 分析是否忽略初始載重單元 | `IGNORE_ELEM` | Boolean | false | Optional |
| 7 | 施加位移基准 (0=未變形, 1=變形) | `SEQ_LOAD_TYPE` | Integer(enum) | 1 | Optional |
| 8 | 非彈性鉸資料選項 | `HINGE_OPT` | Object | - | Optional |

**INCREMENT_STEP 子參數**

| 說明 | Key | 值類型 | 預設值 | 必填 |
|------|-----|------------|---------|----------|
| 增量步數 | `NSTEP` | Integer | 1 | Optional |
| 結果輸出類型 (0=僅最終步, 1=步增量) | `OUT_TYPE` | Integer(enum) | 0 | Optional |
| 步增量數 (OUT_TYPE=1 時) | `STEP_INC` | Integer | 1 | Required |

**ITER_PARAM 子參數**

| 說明 | Key | 值類型 | 預設值 | 必填 |
|------|-----|------------|---------|----------|
| 允許不收斂 | `PERMIT_FAIL` | Boolean | true | Optional |
| 最大疊代次數 | `MAX_ITER` | Integer | - | Required |
| 收斂判定准則 (NORM_CTRL) | `NORM_CTRL` | Object | - | Optional |
| - 位移範數 | `DISP` → `{OPT_USE, VALUE}` | Object | - | Optional |
| - 載重範數 | `FORCE` → `{OPT_USE, VALUE}` | Object | - | Optional |
| - 能量範數 | `ENERGY` → `{OPT_USE, VALUE}` | Object | - | Optional |
| 勁度更新方式 (0=Custom, 1=FullNR, 2=InitStiff) | `STIFF_UPD_SCHEME` | Integer(enum) | 1 | Optional |
| 勁度更新前疊代次數 (STIFF_UPD_SCHEME=0 時) | `ITER_BEF_UPDATE` | Integer | 5 | Required |
| 最大二分法層級 | `MAX_BISECT_LEVEL` | Integer | 5 | Optional |
| 智能二分法 | `SMART_BISECT` | Boolean | false | Optional |
| 發散閾值 | `DIVERGENCE_THRESHOLD` | Number | 3 | Optional |
| 線搜索選項 (LINE_SEARCH) | `LINE_SEARCH` | Object | - | Optional |
| - 是否使用線搜索 | `OPT_USE` | Boolean | true | Required |
| - 線搜索選項 (0=自動, 1=使用者自訂) | `LINE_SEARCH_OPT` | Integer(enum) | 0 | Required |
| - 線搜索起始疊代編號 | `START_ITER_NO` | Integer | 3 | Required |
| - 最大線搜索疊代次數 | `MAX_LINE_SEARCH_ITER` | Integer | 4 | Required |
| - 線搜索容差 | `LINE_SEARCH_TOL` | Number | 0.5 | Required |

**HINGE_OPT 子參數**

| 說明 | Key | 值類型 | 預設值 | 必填 |
|------|-----|------------|---------|----------|
| Point Spring Support (0=應用非線性特性, 1=視為線性) | `PSPRING_SUP` | Integer(enum) | 0 | Optional |
| Elastic Link (0=應用非線性特性, 1=視為線性) | `EL` | Integer(enum) | 1 | Optional |

> ⚠️ 2026-08-25 確認：舊文檔把 `PSPRING_SUP` 僅記為“P-彈簧支承處理”、`EL` 僅記為“單元資料”，遺漏了其實際含義（二者均為 0/1 enum——是否應用非線性特性）和預設值。已依據原文 [Time History Global Control (THGC-M1)](https://support.midasuser.com/hc/en-us/articles/56510942223513) 更正。
>
> 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `DISP` 預設值（文檔 `-`，官方表格 `[object Object]`）— 官方表格的預設值欄把物件值顯示為 `[object Object]`。
> - `FORCE` 預設值（文檔 `-`，官方表格 `[object Object]`）— 官方表格的預設值欄把物件值顯示為 `[object Object]`。
> - `ENERGY` 預設值（文檔 `-`，官方表格 `[object Object]`）— 官方表格的預設值欄把物件值顯示為 `[object Object]`。

### 4-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "GEO_NONL_TYPE": 1,
      "INIT_LOAD_TYPE": 0,
      "INIT_LOAD_LIST": [
        {"LC_NAME": "DL", "SF": 0.75, "LC_TYPE": "ST"}
      ],
      "INCREMENT_STEP": {
        "NSTEP": 10,
        "OUT_TYPE": 1,
        "STEP_INC": 1
      },
      "ITER_PARAM": {
        "PERMIT_FAIL": true,
        "MAX_ITER": 30,
        "NORM_CTRL": {
          "DISP":   {"OPT_USE": true, "VALUE": 0.001},
          "FORCE":  {"OPT_USE": true, "VALUE": 0.001},
          "ENERGY": {"OPT_USE": true, "VALUE": 0.001}
        },
        "STIFF_UPD_SCHEME": 0,
        "ITER_BEF_UPDATE": 5,
        "MAX_BISECT_LEVEL": 5,
        "SMART_BISECT": false,
        "DIVERGENCE_THRESHOLD": 3,
        "LINE_SEARCH": {
          "OPT_USE": true,
          "LINE_SEARCH_OPT": 1,
          "START_ITER_NO": 3,
          "MAX_LINE_SEARCH_ITER": 4,
          "LINE_SEARCH_TOL": 0.5
        }
      },
      "IGNORE_ELEM": false,
      "SEQ_LOAD_TYPE": 1,
      "HINGE_OPT": {
        "PSPRING_SUP": 0,
        "EL": 1
      }
    }
  }
}
```

### 4-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── Hyper-S 시간이력 전역 제어 수정 ─────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "GEO_NONL_TYPE": 1,
            "INIT_LOAD_TYPE": 0,
            "INIT_LOAD_LIST": [
                {"LC_NAME": "DL", "SF": 1.0, "LC_TYPE": "ST"}
            ],
            "INCREMENT_STEP": {
                "NSTEP": 10,
                "OUT_TYPE": 1,
                "STEP_INC": 1
            },
            "ITER_PARAM": {
                "PERMIT_FAIL": True,
                "MAX_ITER": 30,
                "NORM_CTRL": {
                    "DISP": {"OPT_USE": True, "VALUE": 0.001}
                },
                "STIFF_UPD_SCHEME": 1,
                "MAX_BISECT_LEVEL": 5,
                "SMART_BISECT": False,
                "DIVERGENCE_THRESHOLD": 3,
                "LINE_SEARCH": {
                    "OPT_USE": False
                }
            },
            "IGNORE_ELEM": False,
            "SEQ_LOAD_TYPE": 1
        }
    }
}

resp = requests.put(f"{BASE_URL}/db/THGC-M1", json=payload, headers=HEADERS)
print("THGC-M1 PUT:", resp.status_code)
```

---

## 5. /db/THOO-M1 – Time History Output Option (Hyper-S)（時程輸出選項 (Hyper-S)）<a id="db-thoo-m1"></a>

定義 Hyper-S 非線性時程輸出選項。

> **僅限 CIVIL NX**（GEN NX 中不可用）

### 5-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/THOO-M1` | 查詢 |
| `PUT` | `{base_url}/db/THOO-M1` | 修改 |
| `DELETE` | `{base_url}/db/THOO-M1` | 刪除 |

### 5-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 非線性分析結果輸出選項 | `OUT_OPT` | Object | - | Required |
| (1) | 非彈性鉸逐步輸出選項 (0=全部單元, 1=選定單元, 2=不輸出) | `HINGE_OUT` | Integer(enum) | - | Required |
| (2) | 是否通用設置 (true=FIBER_OUT 與 HINGE_OUT 相同) | `COMMON_OPT` | Boolean | - | Required |
| (3) | 纖維斷面逐步輸出選項 (0=全部單元, 1=選定單元, 2=不輸出) | `FIBER_OUT` | Integer(enum) | - | Required (COMMON_OPT=false 時) |
| 2 | 時程結果選項 | `RESULT_SELECTION` | Object | - | Required |
| (1) | 輸出能量結果 | `ENERGY_RESULT` | Boolean | true | Optional |
| (2) | 黏滯阻尼器 / 油阻尼器結果 | `SDVI` | Boolean | true | Optional |
| (3) | 黏彈性阻尼器結果 | `SDVE` | Boolean | true | Optional |
| (4) | 鋼阻尼器結果 | `SDST` | Boolean | true | Optional |
| (5) | 滯回隔震裝置結果 | `SDHY` | Boolean | true | Optional |
| (6) | 隔震裝置結果 | `SDIS` | Boolean | true | Optional |

### 5-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "OUT_OPT": {
        "HINGE_OUT": 1,
        "COMMON_OPT": false,
        "FIBER_OUT": 1
      },
      "RESULT_SELECTION": {
        "ENERGY_RESULT": true,
        "SDVI": true,
        "SDVE": true,
        "SDST": true,
        "SDHY": true,
        "SDIS": true
      }
    }
  }
}
```

### 5-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── Hyper-S 출력 옵션 수정 ───────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "OUT_OPT": {
                "HINGE_OUT": 0,    # 전체 비탄성 요소 출력
                "COMMON_OPT": True  # FIBER_OUT = HINGE_OUT 동일
            },
            "RESULT_SELECTION": {
                "ENERGY_RESULT": True,
                "SDVI": True,
                "SDVE": False,
                "SDST": False,
                "SDHY": True,
                "SDIS": True
            }
        }
    }
}

resp = requests.put(f"{BASE_URL}/db/THOO-M1", json=payload, headers=HEADERS)
print("THOO-M1 PUT:", resp.status_code)
```

---

## 6. /db/THIS – Time History Load Cases（時程載重狀況）<a id="db-this"></a>

定義時程載重狀況。  
根據 `COMMON.iATYPE` (Linear/Nonlinear) × `COMMON.iAMETHOD` (Modal/Direct/Static) 的組合，需要不同的追加參數。

### 6-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/THIS` | 全部查詢 |
| `GET` | `{base_url}/db/THIS/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/THIS` | 創建 |
| `PUT` | `{base_url}/db/THIS` | 全部修改 |
| `PUT` | `{base_url}/db/THIS/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/THIS` | 全部刪除 |
| `DELETE` | `{base_url}/db/THIS/{id}` | 刪除指定 ID |

### 6-2. COMMON 通用參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 通用設置物件 | `COMMON` | Object | - | Required |
| (1) | 載重狀況名稱 | `NAME` | String | - | Required |
| (2) | 說明 | `DESC` | String | Blank | Optional |
| (3) | 分析類型 (1=Linear, 2=Nonlinear) | `iATYPE` | Integer | - | Required |
| (4) | 分析方法 (1=Modal, 2=Direct Integration, 3=Static) | `iAMETHOD` | Integer | - | Required |
| (5) | 時程類型 (1=Transient, 2=Periodic) | `iTHTYPE` | Integer | - | Required |

### 6-3. Linear + Modal (Transient / Periodic)

COMMON 追加參數：

| 說明 | Key | 值類型 | 必填 |
|------|-----|------------|----------|
| 結束時間 | `ENDTIME` | Number | Required |
| 時間增量 | `INC` | Number | Required |
| 輸出步增量數 | `iOUT` | Integer | Required |
| 載重施加方法 (`"ORDER"`) | `INITMETHOD` | String | Required |
| 阻尼方法 (1=Modal, 2=M&S, 3=StrainEnergy) | `iMDTYPE` | Integer | Required |

**使用 ORDER 方法時的順序載重參數**

| 說明 | Key | 值類型 | 必填 |
|------|-----|------------|----------|
| 是否使用後續載重選項 | `bSUBSEQ` | Boolean | Optional |
| 後續載重類型 (0=載重狀況, 1=初始單元力) | `SUBSEQ` | Integer | Optional |
| 載重狀況類型 (`"ST"` / `"CS"` / `"TH"`) | `LCTYPE` | String | Optional |
| Load Case Name WHEN Construction stage load case (LCTYPE: "CS") · "Dead Load" · "Summation" · "Tendon Primary" · "Tendon Secondary" · "Erection Load" + number (e.g., "Erection Load 1") | `CASE` | String | Optional |

**使用 INIT 方法時的參數**

| 說明 | Key | 值類型 | 必填 |
|------|-----|------------|----------|
| 是否使用初始載重 (0=使用, 1=不使用) | `INITLOAD` | Integer | Optional |
| D/V/A 結果累加 | `bDVA` | Boolean | Optional |
| 保持最終步載重 | `bKEEP` | Boolean | Optional |

### 6-4. Linear + Direct Integration (Transient)

COMMON 追加參數：`ENDTIME`, `INC`, `iOUT`, `INITMETHOD`, `iMDTYPE`

追加參數：

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 2 | Newmark 方法類型 (1=Constant Accel, 2=Linear Accel, 3=User Input) | `iNMM` | Integer | - | Required |
| 3 | Gamma 值 (User Input 時) | `GAMMA` | Number | 0.5 | Optional |
| 4 | Beta 值 (User Input 時) | `BETA` | Number | 0.25 | Optional |

### 6-5. Nonlinear + Modal (Transient)

COMMON 追加參數：`ENDTIME`, `INC`, `iOUT`, `INITMETHOD`, `iMDTYPE`

追加參數：下方 [6-8. 疊代控制參數](#iteration-control) 的通用字段 +

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 2 | 最小步長 | `MINSSS` | Number | - | Required |

### 6-6. Nonlinear + Direct Integration (Transient)

COMMON 追加參數：`ENDTIME`, `INC`, `iOUT`, `iGEOM`, `INITMETHOD`, `iMDTYPE`(1=Modal, 2=Mass & Stiffness Proportional, 3=Strain Energy Proportional, **4=Element Mass & Stiffness Proportional** — ⚠️ 舊文檔遺漏了第 4 個值)

追加參數：

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 2 | Newmark 方法類型 (1=Constant Accel, 2=Linear Accel, 3=User Input) | `iNMM` | Integer | - | Required |
| 3 | Gamma 值 | `GAMMA` | Number | 0.5 | Optional |
| 4 | Beta 值 | `BETA` | Number | 0.25 | Optional |
| 5 | 是否執行疊代 | `bITER` | Boolean | true | Optional |
| 6 | 是否更新阻尼矩陣 (Modal·Strain Energy: 不使用 / M&S·Element M&S: 使用) | `DMUPDATE` | Boolean | false | Optional |

追加參數（下方 [6-8. 疊代控制參數](#iteration-control) 的通用字段 +）：

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| A | 允許不收斂 | `bCONV` | Boolean | true | Optional |
| B | 最小步長 | `MINSSS` | Number | - | Required |
| C | 使用能量範數 | `bEN` | Boolean | false | Optional |
| D | 能量範數值 (bEN=true 時) | `EN` | Number | 0.001 | Optional |

### 6-7. Nonlinear + Static

COMMON 追加參數：`ENDTIME`, `iISTEP` (增量步), `iOUT`, `iGEOM`, `INITMETHOD`

追加參數：

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 2 | 累計載重增量歷程輸出 | `bCUMULATE` | Boolean | false | Optional |
| 3 | 是否執行疊代 | `bITER` | Boolean | true | Optional |
| 4 | 增量方法 (0=載重控制, 1=位移控制) | `iINCCTRL` | Integer | 0 | Optional |

**增量方法 (iINCCTRL) 詳細參數**

> ⚠️ 2026-08-25 確認：舊文檔只介紹了 `iINCCTRL` 選項，完全沒有記錄各方式（載重控制/位移控制）的實際子字段。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| Load Control (iINCCTRL=0) | | | | | |
| (1) | 比例係數 | `SCALE` | Number | 1 | Required |
| Displacement Control (iINCCTRL=1) | | | | | |
| (1) | Displacement Control Option (0=Global Control, 1=Master Node Control) | `iCTRL` | Integer | - | Required |
| (2) | Displacement (Global: 最大平動位移 / Master Node: 最大位移) | `TINC` | Number | - | Required |
| (3) | Master Node No. (iCTRL=1 時) | `MNODE` | Integer | - | Required |
| (4) | Master Direction (1=DX, 2=DY, 3=DZ, iCTRL=1 時) | `MDIR` | Integer | - | Required |

追加參數（下方 [6-8. 疊代控制參數](#iteration-control) 的通用字段 +）：

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| A | 允許不收斂 | `bCONV` | Boolean | true | Optional |
| B | 最大子步數 | `iMSTEP` | Integer | - | Required |
| C | 使用能量範數 | `bEN` | Boolean | false | Optional |
| D | 能量範數值 (bEN=true 時) | `EN` | Number | 0.001 | Optional |

### 6-8. 疊代控制參數 (Nonlinear 通用)<a id="iteration-control"></a>

> ⚠️ 2026-08-25 確認：適用于 Nonlinear + Modal/Direct Integration/Static 全部 3 種模式的通用疊代控制字段（`iMAXITER`~`dTOL`）在舊文檔中完全缺失。依據原文 [Time History Load Cases](https://support.midasuser.com/hc/en-us/articles/35963903917593) 中“Iteration Control for Nonlinear Type”的腳註補充。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 最大疊代次數 | `iMAXITER` | Integer | - | Required |
| 2 | 使用位移範數 | `bDN` | Boolean | true | Optional |
| 3 | 位移範數值 (bDN=true 時) | `DN` | Number | 0.001 | Optional |
| 4 | 使用載重範數 | `bFN` | Boolean | false | Optional |
| 5 | 載重範數值 (bFN=true 時) | `FN` | Number | 0.001 | Optional |
| 6 | 使用線搜索方法 | `bULSM` | Boolean | false | Optional |
| 7 | 線搜索起始疊代次數 (bULSM=true 時) | `ULSM` | Integer | 5 | Optional |
| 8 | Runge-Kutta 方法 (0=Fehlberg, 1=Cash-Karp) | `iRKM` | Integer | 0 | Optional |
| 9 | 容許誤差 | `dTOL` | Number | 1e-08 | Optional |

除此表之外，Modal(6-5) 另有 `MINSSS`，Direct Integration(6-6) 另有 `bCONV`/`MINSSS`/`bEN`/`EN`，Static(6-7) 另有 `bCONV`/`iMSTEP`/`bEN`/`EN`，按各模式分别追加。

### 6-9. 阻尼參數

**Modal 阻尼 (iMDTYPE=1)**

| 說明 | Key | 值類型 |
|------|-----|------------|
| 全部振型阻尼比 | `DALL` | Number |
| 各振型阻尼比覆蓋列表 | `aDAMP` | Array[Object] |
| - 振型號 | `iMODE` | Integer |
| - 阻尼比 | `DAMPING` | Number |

> ⚠️ 2026-08-25 確認：舊文檔把 Key 誤記為 `aMDAMPING`（原文 Schema 和所有 Request 範例中均為 `aDAMP`）。

**Mass & Stiffness Proportional 阻尼 (iMDTYPE=2)**

> ⚠️ 2026-08-25 確認：舊文檔（§6 THIS）完全沒有記錄該阻尼方式的子字段（僅記錄了 §2 SPLC 中的同類項）。

| No. | 說明 | Key | 值類型 | 必填 |
|-----|------|-----|------------|----------|
| 1 | 係數確定方式 (1=直接指定, 2=由振型阻尼計算) | `iCOEF` | Integer | Required |
| iCOEF=1（直接指定） | | | | |
| 2 | 是否使用質量比例 | `bMASSP` | Boolean | Required |
| 3 | 質量比例係數 (bMASSP=true 時) | `MASSC` | Number | Required |
| 4 | 是否使用勁度比例 | `bSTIFFP` | Boolean | Required |
| 5 | 勁度比例係數 (bSTIFFP=true 時) | `STIFFC` | Number | Required |
| iCOEF=2（由振型阻尼計算） | | | | |
| 2 | 計算方法 (1=頻率, 2=周期) | `iCALC` | Integer | Required |
| 3 | 振型 1 頻率/周期 | `FP1` | Number | Required |
| 4 | 振型 1 阻尼比 | `DR1` | Number | Required |
| 5 | 振型 2 頻率/周期 | `FP2` | Number | Required |
| 6 | 振型 2 阻尼比 | `DR2` | Number | Required |

### 6-10. Request Body 範例

**Linear + Modal + Transient**

```json
{
  "Assign": {
    "1": {
      "COMMON": {
        "NAME": "TH_Linear_Modal",
        "DESC": "선형 모달 시간이력",
        "iATYPE": 1,
        "iAMETHOD": 1,
        "iTHTYPE": 1,
        "ENDTIME": 30.0,
        "INC": 0.01,
        "iOUT": 1,
        "INITMETHOD": "INIT",
        "INITLOAD": 0,
        "bDVA": false,
        "bKEEP": false,
        "iMDTYPE": 1
      },
      "DALL": 0.05
    }
  }
}
```

**Nonlinear + Direct Integration + Transient**

```json
{
  "Assign": {
    "2": {
      "COMMON": {
        "NAME": "TH_NL_Direct",
        "DESC": "비선형 직접적분 시간이력",
        "iATYPE": 2,
        "iAMETHOD": 2,
        "iTHTYPE": 1,
        "ENDTIME": 20.0,
        "INC": 0.005,
        "iOUT": 2,
        "iGEOM": 0,
        "INITMETHOD": "INIT",
        "INITLOAD": 0,
        "bDVA": false,
        "bKEEP": false,
        "iMDTYPE": 2
      },
      "iNMM": 1,
      "bITER": true,
      "DMUPDATE": false
    }
  }
}
```

**Nonlinear + Static (Load Control)**

```json
{
  "Assign": {
    "3": {
      "COMMON": {
        "NAME": "TH_NL_Static",
        "DESC": "비선형 정적 시간이력",
        "iATYPE": 2,
        "iAMETHOD": 3,
        "ENDTIME": 10.0,
        "iISTEP": 100,
        "iOUT": 1,
        "iGEOM": 0,
        "INITMETHOD": "INIT"
      },
      "bCUMULATE": true,
      "iINCCTRL": 0,
      "SCALE": 1,
      "bITER": true,
      "bCONV": true,
      "iMSTEP": 10,
      "iMAXITER": 10,
      "bDN": true,
      "DN": 0.001,
      "bFN": true,
      "FN": 0.001,
      "bEN": true,
      "EN": 0.001,
      "iRKM": 0,
      "dTOL": 1e-08,
      "bULSM": true,
      "ULSM": 5
    }
  }
}
```

**Nonlinear + Static (Displacement Control – Master Node)**

```json
{
  "Assign": {
    "4": {
      "COMMON": {
        "NAME": "TH_NL_Static_Disp",
        "DESC": "",
        "iATYPE": 2,
        "iAMETHOD": 3,
        "iISTEP": 1,
        "iOUT": 1,
        "iGEOM": 0,
        "INITLOAD": 0,
        "INITMETHOD": "ORDER",
        "bSUBSEQ": true,
        "SUBSEQ": 1
      },
      "bCUMULATE": false,
      "iINCCTRL": 1,
      "iCTRL": 1,
      "TINC": 0.02,
      "MNODE": 1,
      "MDIR": 2,
      "bITER": true,
      "bCONV": true,
      "iMSTEP": 10,
      "iMAXITER": 10,
      "bDN": true,
      "DN": 0.001,
      "iRKM": 0,
      "dTOL": 1e-08,
      "bULSM": false,
      "ULSM": 5
    }
  }
}
```

### 6-11. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 1) Linear Modal Transient 생성 ────────────────────────────────────────────
payload_linear_modal = {
    "Assign": {
        "1": {
            "COMMON": {
                "NAME": "TH01_Linear_Modal",
                "iATYPE": 1,       # Linear
                "iAMETHOD": 1,     # Modal
                "iTHTYPE": 1,      # Transient
                "ENDTIME": 30.0,
                "INC": 0.01,
                "iOUT": 1,
                "INITMETHOD": "INIT",
                "INITLOAD": 0,
                "bDVA": False,
                "bKEEP": False,
                "iMDTYPE": 1       # Modal 감쇠
            },
            "DALL": 0.05
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/THIS", json=payload_linear_modal, headers=HEADERS)
print("THIS POST (Linear Modal):", resp.status_code)

# ── 2) Nonlinear Direct Integration Transient 생성 ───────────────────────────
payload_nl_di = {
    "Assign": {
        "2": {
            "COMMON": {
                "NAME": "TH02_NL_DI",
                "iATYPE": 2,       # Nonlinear
                "iAMETHOD": 2,     # Direct Integration
                "iTHTYPE": 1,      # Transient
                "ENDTIME": 20.0,
                "INC": 0.005,
                "iOUT": 2,
                "iGEOM": 0,
                "INITMETHOD": "INIT",
                "INITLOAD": 0,
                "bDVA": False,
                "bKEEP": False,
                "iMDTYPE": 2       # Mass & Stiffness Proportional
            },
            "iNMM": 1,             # Constant Acceleration
            "bITER": True,
            "DMUPDATE": False
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/THIS", json=payload_nl_di, headers=HEADERS)
print("THIS POST (NL DI):", resp.status_code)

# ── 3) 전체 조회 ─────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/THIS", headers=HEADERS)
print("THIS GET:", resp.status_code)
```

---

## 7. /db/THIS-M1 – Time History Load Cases (Hyper-S)（時程載重狀況 (Hyper-S)）<a id="db-this-m1"></a>

定義 Hyper-S 非線性時程載重狀況。  
與現有 THIS 不同，使用嵌套物件結構（ANAL_CASE, DAMPING, NONL_CTRL_PARAM）。

> **僅限 CIVIL NX**（GEN NX 中不可用）

### 7-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/THIS-M1` | 全部查詢 |
| `GET` | `{base_url}/db/THIS-M1/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/THIS-M1` | 創建 |
| `PUT` | `{base_url}/db/THIS-M1` | 全部修改 |
| `PUT` | `{base_url}/db/THIS-M1/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/THIS-M1` | 全部刪除 |
| `DELETE` | `{base_url}/db/THIS-M1/{id}` | 刪除指定 ID |

### 7-2. 參數

**通用參數**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 載重狀況名稱 | `NAME` | String | - | Required |
| 2 | 說明 | `DESC` | String | - | Optional |
| 3 | 分析工況選項 | `ANAL_CASE` | Object | - | Required |
| (1) | 分析類型 (0=Linear, 1=Nonlinear) | `ANAL_TYPE` | Integer(enum) | - | Required |
| (2) | 分析方法 (0=Modal, 1=Direct Integration, **2=Static**) | `ANAL_METHOD` | Integer(enum) | - | Required |
| (3) | 時程類型 (0=Transient, 1=Periodic) — Nonlinear+Direct Integration/Static 拒絕 Periodic | `TH_TYPE` | Integer(enum) | - | Optional |
| 3-a | 幾何非線性類型 (0=None, 1=P-Delta, 2=Large Displacements, ANAL_TYPE=Nonlinear 時) | `GEOM_NL_TYPE` | Integer(enum) | 0 | Optional |
| 4 | 結束時間 | `ENDTIME` | Number | - | Required |
| 5 | 時間增量 | `TIME_INC` | Number | - | Required |
| 6 | 輸出步增量數 | `OUTPUT_STEP` | Integer | 1 | Required |
| 6-a | 增量步數 (Nonlinear+Static 時實際上必填) | `INC_STEP` | Integer | 1 | **Required** |
| 7 | 初始載重方法 (`"INIT"` / `"ORDER"`) | `INIT_METHOD` | String(enum) | - | Required |
| 8 | 使用初始載重 (INIT_METHOD=INIT 時) | `USE_INIT_LOAD` | Boolean | - | Required |
| 9 | D/V/A 結果累加 (USE_INIT_LOAD=true 時) | `CUM_DVA` | Boolean | false | Required |
| 10 | 保持最終步載重 | `KEEP_LOAD` | Boolean | false | Required |
| 11 | 後續載重選項 (INIT_METHOD=ORDER 時) | `SUBSEQ` | Object | - | Required |
| (1) | 使用後續載重 | `OPT_USE` | Boolean | false | Optional |
| (2) | 後續載重類型 (0=載重狀況, 1=初始單元力, 2=幾何勁度初始力) | `SUBSEQ_LOAD` | Integer(enum) | - | Required |
| (3) | 載重狀況類型 (`"ST"` / `"CS"` / `"TH"`) | `LCTYPE` | String(enum) | - | Required |
| (4) | Load Case Name WHEN Construction stage load case (LCTYPE: "CS") · "Dead Load" · "Summation" · "Tendon Primary" · "Tendon Secondary" · "Erection Load" + number (e.g., "Erection Load 1") | `CASE` | String | - | Required |
| 12 | 保持最終步加速度 | `KEEP_ACC` | Boolean | false | Optional |
| 13 | 阻尼設置 | `DAMPING` | Object | - | Required |
| (1) | 阻尼方法 (0=Direct Modal, 1=M&S Proportional, 2=Strain Energy, 3=Element M&S — Modal+Element(3) 組合會被拒絕) | `DAMPING_METHOD` | Integer(enum) | - | Required |
| (2) | 全部振型阻尼比 (DAMPING_METHOD=0 時) | `ALL_DAMPING_RATIO` | Number | - | Required |
| (3) | 各振型阻尼比覆蓋列表 | `MODAL_DAMPING_RATIO` | Array[Object] | - | **Required** |
| - 振型號 | `MODE_NO` | Integer | - | Required |
| - 阻尼比 | `DAMPING` | Number | - | Required |
| 14 | 非線性控制參數 (ANAL_TYPE=1 時) | `NONL_CTRL_PARAM` | Object | - | **Required** |
| (1) | 是否執行疊代 | `PERFORM_ITER` | Boolean | true | Optional |
| (2) | 疊代控制參數 | `ITER_CTRL` | Object | - | Required |
| - 允許收斂失敗 | `PERMIT_FAIL` | Boolean | - | - |
| - 最大疊代次數 | `MAX_ITER` | Integer | - | - |
| - 收斂判定准則 (NORM_CTRL) | `NORM_CTRL` | Object | - | - |
| - 勁度更新方式 | `STIFF_UPD_SCHEME` | Integer | - | - |
| - 勁度更新前疊代次數 (僅當 STIFF_UPD_SCHEME=0 時可指定) | `ITER_BEF_UPDATE` | Integer | - | - |
| - 最大二分法層級 | `MAX_BISECT_LEVEL` | Integer | - | - |
| - 智能二分法 | `SMART_BISECT` | Boolean | - | - |
| - 發散閾值 | `DIVERGENCE_THRESHOLD` | Number | - | - |
| - 線搜索選項 (LINE_SEARCH) | `LINE_SEARCH` | Object | - | - |
| (3) | 阻尼矩陣更新 (0/1/2，僅當 DAMPING_METHOD 為 M&S(1)/Element M&S(3) 時) | `DAMP_UPDATE` | Integer(enum) | 0 | Optional |

> ⚠️ 2026-08-25 確認：舊文檔完全遺漏了以下 3 項（依據原文 [Time History Load Cases (THIS-M1)](https://support.midasuser.com/hc/en-us/articles/56538335819673)）。ANAL_METHOD 的第三個值（Static=2，但伺服器會拒絕 Linear+Static 組合）整體缺失于規格中；`GEOM_NL_TYPE` 的 Schema 說明本身就寫明保存時會出現“Schema 值 1↔DB 值 2，Schema 值 2↔DB 值 1”的互換，已按原文照錄，實際對接前建議再次確認。`DAMPING_METHOD=1`（M&S Proportional）的詳細係數輸入結構也完全缺失。

**M&S Proportional 阻尼詳細字段 (DAMPING_METHOD=1)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 係數確定方式 (0=Direct Specification, 1=Calculate from Modal Damping) | `COEF_INPUT` | Integer(enum) | - | Required |
| COEF_INPUT=0 | | | | | |
| 2 | 使用質量比例 (USE_MASS/USE_STIFF 中至少 1 個為 true) | `USE_MASS` | Boolean | - | Optional |
| 3 | 質量係數 (Rm) | `MASS_VALUE` | Number | - | **Required** |
| 4 | 使用勁度比例 | `USE_STIFF` | Boolean | - | Optional |
| 5 | 勁度係數 (Rk) | `STIFF_VALUE` | Number | - | **Required** |
| COEF_INPUT=1 | | | | | |
| 2 | 計算基准 (0=Frequency, 1=Period) | `COEF_CALC` | Integer(enum) | - | Required |
| 3 | 振型 1 頻率 (COEF_CALC=0) / 周期 (COEF_CALC=1) | `FREQ1`/`PERIOD1` | Number | - | Required |
| 4 | 振型 1 阻尼比 | `DR1` | Number | - | Required |
| 5 | 振型 2 頻率 (FREQ1≠FREQ2) / 周期 (PERIOD1≠PERIOD2) | `FREQ2`/`PERIOD2` | Number | - | Required |
| 6 | 振型 2 阻尼比 | `DR2` | Number | - | Required |

**增量控制 (僅限 ANAL_METHOD=2 Static, `INC_CTRL`)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 增量方法 (0=Load Control, 1=Displacement Control) | `INC_METHOD` | Integer(enum) | - | Required |
| INC_METHOD=0 | | | | | |
| 2 | 比例係數 | `SF` | Number | 1 | **Required** |
| INC_METHOD=1 (`DISP_CTRL` 物件) | | | | | |
| 2 | 控制選項 (0=Global, 1=Master Node Control) | `CTRL_OPT` | Integer(enum) | - | Required |
| 3 | 最大平動位移 (僅限 Global) | `MAX_TRANS_DISP` | Number | - | **Required** |
| 4 | Master Node No. (僅限 Master Node Control) | `MASTER_NODE` | Integer | - | **Required** |
| 5 | Master Direction (0/1/2, 僅限 Master Node Control) | `MASTER_DIR` | Integer(enum) | - | **Required** |
| 6 | 最大位移 (僅限 Master Node Control) | `MAX_DISP` | Number | - | **Required** |

**時間積分方法 (僅限 ANAL_METHOD=1 Direct Integration, `TIME_PARAM`)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 積分方法 (0=Newmark, 1=HHT) | `METHOD` | Integer(enum) | - | Required |
| 2 | Newmark 方法類型 (METHOD=0) 0=Constant/1=Linear Accel./2=User Input | `NEWMARK_METHOD` | Integer(enum) | - | **Required** |
| 3 | Gamma (NEWMARK_METHOD=2 時) | `GAMMA` | Number | 0.5 | **Required** |
| 4 | Beta (NEWMARK_METHOD=2 時) | `BETA` | Number | 0.25 | **Required** |

**非線性邊界單元分析 (`BOUNDARY_NL_ANAL`)**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 積分法 (0=Fehlberg, 1=Cash-Karp, 2=Dormand-Prince) | `METHOD` | Integer(enum) | 0 | Optional |
| 2 | 容許誤差 | `TOL` | Number | 1e-08 | Optional |

### 7-3. Request Body 範例

**Linear + Modal + Transient**

```json
{
  "Assign": {
    "1": {
      "NAME": "LC_LINEAR_MODAL_TRANS",
      "DESC": "Linear Modal Transient case",
      "ANAL_CASE": {
        "ANAL_TYPE": 0,
        "ANAL_METHOD": 0,
        "TH_TYPE": 0
      },
      "ENDTIME": 10,
      "TIME_INC": 0.01,
      "OUTPUT_STEP": 1,
      "INIT_METHOD": "INIT",
      "USE_INIT_LOAD": true,
      "CUM_DVA": true,
      "KEEP_LOAD": true,
      "DAMPING": {
        "DAMPING_METHOD": 0,
        "ALL_DAMPING_RATIO": 0.05,
        "MODAL_DAMPING_RATIO": [
          {"MODE_NO": 1, "DAMPING": 0.05},
          {"MODE_NO": 2, "DAMPING": 0.04}
        ]
      }
    }
  }
}
```

**Nonlinear + Modal + Transient**

```json
{
  "Assign": {
    "2": {
      "NAME": "LC_NONLINEAR_MODAL_TRANS",
      "ANAL_CASE": {
        "ANAL_TYPE": 1,
        "ANAL_METHOD": 0,
        "TH_TYPE": 0
      },
      "ENDTIME": 10,
      "TIME_INC": 0.01,
      "OUTPUT_STEP": 1,
      "INIT_METHOD": "INIT",
      "USE_INIT_LOAD": true,
      "CUM_DVA": true,
      "KEEP_LOAD": true,
      "DAMPING": {
        "DAMPING_METHOD": 0,
        "ALL_DAMPING_RATIO": 0.05,
        "MODAL_DAMPING_RATIO": [
          {"MODE_NO": 1, "DAMPING": 0.05}
        ]
      },
      "NONL_CTRL_PARAM": {
        "PERFORM_ITER": true,
        "ITER_CTRL": {
          "PERMIT_FAIL": true,
          "MAX_ITER": 30,
          "NORM_CTRL": {
            "DISP": {"OPT_USE": true, "VALUE": 0.001}
          },
          "STIFF_UPD_SCHEME": 0,
          "ITER_BEF_UPDATE": 5,
          "MAX_BISECT_LEVEL": 5,
          "SMART_BISECT": false,
          "DIVERGENCE_THRESHOLD": 3,
          "LINE_SEARCH": {
            "OPT_USE": true,
            "LINE_SEARCH_OPT": 1,
            "START_ITER_NO": 3,
            "MAX_LINE_SEARCH_ITER": 4,
            "LINE_SEARCH_TOL": 0.5
          }
        }
      }
    }
  }
}
```

### 7-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── Hyper-S Linear Modal Transient 생성 ─────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "HyperS_Linear_Modal",
            "ANAL_CASE": {
                "ANAL_TYPE": 0,     # Linear
                "ANAL_METHOD": 0,   # Modal
                "TH_TYPE": 0        # Transient
            },
            "ENDTIME": 30.0,
            "TIME_INC": 0.01,
            "OUTPUT_STEP": 1,
            "INIT_METHOD": "INIT",
            "USE_INIT_LOAD": True,
            "CUM_DVA": False,
            "KEEP_LOAD": False,
            "DAMPING": {
                "DAMPING_METHOD": 0,
                "ALL_DAMPING_RATIO": 0.05
            }
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/THIS-M1", json=payload, headers=HEADERS)
print("THIS-M1 POST:", resp.status_code)

# ── 조회 ─────────────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/THIS-M1", headers=HEADERS)
print("THIS-M1 GET:", resp.status_code)
```

<!-- om-fields:56538335819673 -->
**OM 原文補充字段 — Time History Load Cases ([56538335819673](https://support.midasuser.com/hc/en-us/articles/56538335819673))**

將官方文章 Specifications 表中上文未包含的行按原文照錄。

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
| --- | --- | --- | --- | --- | --- |
| b | [When DISP.OPT_USE = true] Force Norm | `"FORCE"` | object | - | Optional |
| c | [When FORCE.OPT_USE = true] Energy Norm | `"ENERGY"` | object | - | Optional |

<!-- /om-fields -->


---

## 8. /db/THFC – Time History Functions（時程函數）<a id="db-thfc"></a>

> ⚠️ 對照官方表格及英文、韓文原文後，保留以下寫法。
> - `aFUNCDATA` 類型（文檔 `Array[Object]`，官方表格 `Object`）— 官方文章 35964507702937 的 JSON Schema 中，`THFC.aFUNCDATA` 明確為 `type: array`。

定義時程函數（時間-值對或正弦波函數）。

### 8-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/THFC` | 全部查詢 |
| `GET` | `{base_url}/db/THFC/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/THFC` | 創建 |
| `PUT` | `{base_url}/db/THFC` | 全部修改 |
| `PUT` | `{base_url}/db/THFC/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/THFC` | 全部刪除 |
| `DELETE` | `{base_url}/db/THFC/{id}` | 刪除指定 ID |

### 8-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 函數名稱 | `NAME` | String | - | Required |
| 2 | 說明 | `DESC` | String | Blank | Optional |
| 3 | 資料類型 (1=歸一化加速度, 2=加速度, 3=力, 4=彎矩, 5=Normal) | `iTYPE` | Integer | - | Required |
| 4 | 重力加速度 | `GRAV` | Number | - | Required |
| 5 | 函數類型 (1=Time Function, 2=Sinusoidal) | `FUNCTYPE` | Integer | - | Required |

**Time Function (FUNCTYPE=1) 追加參數**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 6 | 縮放方法 (0=Scale Factor, 1=Max Value) | `iMETHOD` | Integer | - | Required |
| 7a | 縮放係數 (iMETHOD=0 時) | `SCALE` | Number | - | Required |
| 7b | 最大值 (iMETHOD=1 時) | `MAXVALUE` | Number | 0 | Optional |
| 8 | 時間-值資料列表 | `aFUNCDATA` | Array[Object] | - | Required |
| (1) | 時間 | `TIME` | Number | - | Required |
| (2) | 值 | `VALUE` | Number | - | Required |

**Sinusoidal (FUNCTYPE=2) 追加參數**

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 6 | 常數 A | `CONS_A` | Number | - | Required |
| 7 | 常數 C | `CONS_C` | Number | - | Required |
| 8 | 頻率 | `FREQUENCY` | Number | - | Required |
| 9 | 阻尼係數 | `DAMP_FACTOR` | Number | - | Required |
| 10 | 相位角 | `PHASE_ANGLE` | Number | - | Required |

### 8-3. Request Body 範例

**Time Function (Scale Factor)**

```json
{
  "Assign": {
    "1": {
      "NAME": "ElCentro_Scale",
      "FUNCTYPE": 1,
      "iTYPE": 1,
      "iMETHOD": 0,
      "SCALE": 1.0,
      "GRAV": 9.806,
      "aFUNCDATA": [
        {"TIME": 0.02, "VALUE":  0.00517},
        {"TIME": 0.04, "VALUE":  0.00421},
        {"TIME": 0.06, "VALUE":  0.00324},
        {"TIME": 0.08, "VALUE": -0.00102}
      ],
      "DESC": "1940 El Centro EW"
    }
  }
}
```

**Time Function (Max Value)**

```json
{
  "Assign": {
    "2": {
      "NAME": "ElCentro_MaxVal",
      "FUNCTYPE": 1,
      "iTYPE": 1,
      "iMETHOD": 1,
      "MAXVALUE": 0.2,
      "GRAV": 9.806,
      "aFUNCDATA": [
        {"TIME": 0.02, "VALUE":  0.00517},
        {"TIME": 0.04, "VALUE":  0.00421}
      ]
    }
  }
}
```

**Sinusoidal**

```json
{
  "Assign": {
    "3": {
      "NAME": "Sinusoidal_1Hz",
      "FUNCTYPE": 2,
      "iTYPE": 1,
      "GRAV": 9.806,
      "CONS_A": 0.05,
      "CONS_C": 0.01,
      "FREQUENCY": 1.0,
      "DAMP_FACTOR": 0.1,
      "PHASE_ANGLE": 0.0,
      "DESC": "1Hz Sinusoidal"
    }
  }
}
```

### 8-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 1) Time Function 생성 (Scale Factor) ─────────────────────────────────────
payload_tf = {
    "Assign": {
        "1": {
            "NAME": "EQ_EW",
            "FUNCTYPE": 1,
            "iTYPE": 1,        # Normalized Acceleration
            "iMETHOD": 0,      # Scale Factor
            "SCALE": 1.0,
            "GRAV": 9.806,
            "aFUNCDATA": [
                {"TIME": 0.02, "VALUE":  0.00517},
                {"TIME": 0.04, "VALUE":  0.00421},
                {"TIME": 0.06, "VALUE":  0.00324},
            ],
            "DESC": "El Centro EW Component"
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/THFC", json=payload_tf, headers=HEADERS)
print("THFC POST (Time Function):", resp.status_code)

# ── 2) Sinusoidal 함수 생성 ──────────────────────────────────────────────────
payload_sin = {
    "Assign": {
        "2": {
            "NAME": "SIN_1Hz",
            "FUNCTYPE": 2,
            "iTYPE": 3,        # Force
            "GRAV": 9.806,
            "CONS_A": 100.0,   # 진폭 100 kN
            "CONS_C": 0.0,
            "FREQUENCY": 1.0,
            "DAMP_FACTOR": 0.0,
            "PHASE_ANGLE": 0.0
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/THFC", json=payload_sin, headers=HEADERS)
print("THFC POST (Sinusoidal):", resp.status_code)

# ── 3) 특정 함수 조회 ────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/THFC/1", headers=HEADERS)
print("THFC GET/1:", resp.json())
```

---

## 9. /db/THGA – Ground Acceleration（地面加速度）<a id="db-thga"></a>

定義作用于時程載重狀況的地面加速度。

### 9-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/THGA` | 全部查詢 |
| `GET` | `{base_url}/db/THGA/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/THGA` | 創建 |
| `PUT` | `{base_url}/db/THGA` | 全部修改 |
| `PUT` | `{base_url}/db/THGA/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/THGA` | 全部刪除 |
| `DELETE` | `{base_url}/db/THGA/{id}` | 刪除指定 ID |

### 9-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 時程載重狀況名稱 | `NAME` | String | - | Required |
| 2 | 水平地面加速度角度 | `ANGLE` | Number | 0 | Optional |
| 3 | X 方向函數名稱 | `FUNCX` | String | - | Required |
| 4 | X 方向縮放係數 | `SCALEX` | Number | - | Required |
| 5 | X 方向到達時間 | `ATIMEX` | Number | 0 | Optional |
| 6 | Y 方向函數名稱 | `FUNCY` | String | - | Required |
| 7 | Y 方向縮放係數 | `SCALEY` | Number | - | Required |
| 8 | Y 方向到達時間 | `ATIMEY` | Number | 0 | Optional |
| 9 | Z 方向函數名稱 | `FUNCZ` | String | - | Required |
| 10 | Z 方向縮放係數 | `SCALEZ` | Number | - | Required |
| 11 | Z 方向到達時間 | `ATIMEZ` | Number | 0 | Optional |

### 9-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "NAME": "GA_ElCentro",
      "ANGLE": 0,
      "FUNCX": "ElCentro_EW",
      "SCALEX": 1.0,
      "ATIMEX": 0,
      "FUNCY": "ElCentro_NS",
      "SCALEY": 0.85,
      "ATIMEY": 0,
      "FUNCZ": "ElCentro_UD",
      "SCALEZ": 0.65,
      "ATIMEZ": 0
    }
  }
}
```

### 9-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 지반 가속도 하중 생성 ────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "NAME": "GA_3Dir",
            "ANGLE": 0.0,
            "FUNCX": "EQ_EW",    # X방향 : 수평(EW)
            "SCALEX": 1.0,
            "ATIMEX": 0.0,
            "FUNCY": "EQ_NS",    # Y방향 : 수평(NS)
            "SCALEY": 1.0,
            "ATIMEY": 0.0,
            "FUNCZ": "EQ_UD",    # Z방향 : 수직(UD)
            "SCALEZ": 0.667,
            "ATIMEZ": 0.0
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/THGA", json=payload, headers=HEADERS)
print("THGA POST:", resp.status_code)

# ── 전체 조회 ────────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/THGA", headers=HEADERS)
print("THGA GET:", resp.json())
```

---

## 10. /db/THNL – Dynamic Nodal Loads（動力節點載重）<a id="db-thnl"></a>

定義作用于時程載重狀況的動力節點載重。

> **注意**：`FUNC_NAME` 只能使用 Force 或 Moment 類型的時程函數。

### 10-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/THNL` | 全部查詢 |
| `GET` | `{base_url}/db/THNL/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/THNL` | 創建 |
| `PUT` | `{base_url}/db/THNL` | 全部修改 |
| `PUT` | `{base_url}/db/THNL/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/THNL` | 全部刪除 |
| `DELETE` | `{base_url}/db/THNL/{id}` | 刪除指定 ID |

### 10-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 動力節點載重列表 | `ITEMS` | Array[Object] | - | Required |
| (1) | 序號 | `ID` | Integer | 0 | Optional |
| (2) | 時程載重狀況名稱 | `THLCNAME` | String | - | Required |
| (3) | 時程函數名稱（僅可使用 Force/Moment 類型） | `FUNC_NAME` | String | - | Required |
| (4) | 方向 (`"X"` / `"Y"` / `"Z"`) | `DIR` | String | - | Required |
| (5) | 到達時間 | `ARRIVAL_TIME` | Number | - | Required |
| (6) | 比例係數 | `SCALE_FACTOR` | Number | - | Required |

### 10-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        {
          "ID": 1,
          "THLCNAME": "TH01_Linear_Modal",
          "FUNC_NAME": "SIN_1Hz",
          "DIR": "Y",
          "ARRIVAL_TIME": 0.0,
          "SCALE_FACTOR": 1.0
        },
        {
          "ID": 2,
          "THLCNAME": "TH01_Linear_Modal",
          "FUNC_NAME": "SIN_1Hz",
          "DIR": "Z",
          "ARRIVAL_TIME": 5.0,
          "SCALE_FACTOR": 0.5
        }
      ]
    }
  }
}
```

### 10-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 동적 절점 하중 생성 ──────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "ITEMS": [
                {
                    "ID": 1,
                    "THLCNAME": "TH01_Linear_Modal",
                    "FUNC_NAME": "SIN_1Hz",     # Force/Moment 타입 함수
                    "DIR": "Y",
                    "ARRIVAL_TIME": 0.0,
                    "SCALE_FACTOR": 1.0
                }
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/THNL", json=payload, headers=HEADERS)
print("THNL POST:", resp.status_code)

# ── 전체 조회 ────────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/THNL", headers=HEADERS)
print("THNL GET:", resp.json())
```

---

## 11. /db/THSL – Time Varying Static Loads（時變靜力載重）<a id="db-thsl"></a>

定義作用于時程載重狀況的時變靜力載重。

> **注意**：`THIS_FUNCNAME` 只能使用 Normal 類型的時程函數。

### 11-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/THSL` | 全部查詢 |
| `GET` | `{base_url}/db/THSL/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/THSL` | 創建 |
| `PUT` | `{base_url}/db/THSL` | 全部修改 |
| `PUT` | `{base_url}/db/THSL/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/THSL` | 全部刪除 |
| `DELETE` | `{base_url}/db/THSL/{id}` | 刪除指定 ID |

### 11-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 時程載重狀況名稱 | `THIS_LCNAME` | String | - | Required |
| 2 | 靜力載重狀況名稱 | `SLOAD` | String | - | Required |
| 3 | 時程函數名稱（僅可使用 Normal 類型） | `THIS_FUNCNAME` | String | - | Required |
| 4 | 到達時間 | `ATIME` | Number | 0 | Optional |
| 5 | 比例係數 | `SCALE` | Number | - | Required |

### 11-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "THIS_LCNAME": "TH01_Linear_Modal",
      "SLOAD": "SW",
      "THIS_FUNCNAME": "NormFunc_SW",
      "ATIME": 0.0,
      "SCALE": 1.0
    },
    "2": {
      "THIS_LCNAME": "TH01_Linear_Modal",
      "SLOAD": "Pretension",
      "THIS_FUNCNAME": "NormFunc_PT",
      "ATIME": 3.0,
      "SCALE": 1.0
    }
  }
}
```

### 11-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 시변 정적 하중 생성 ──────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "THIS_LCNAME": "TH01_Linear_Modal",
            "SLOAD": "SW",               # 정적 하중 케이스명
            "THIS_FUNCNAME": "NormFunc",  # Normal 타입 시간이력 함수
            "ATIME": 0.0,
            "SCALE": 1.0
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/THSL", json=payload, headers=HEADERS)
print("THSL POST:", resp.status_code)

# ── 특정 케이스 삭제 ─────────────────────────────────────────────────────────
resp = requests.delete(f"{BASE_URL}/db/THSL/1", headers=HEADERS)
print("THSL DELETE/1:", resp.status_code)
```

---

## 12. /db/THMS – Multiple Support Excitation（多點激勵）<a id="db-thms"></a>

定義多點激勵。

> **注意**：`FUNCX` / `FUNCY` / `FUNCZ` 只能使用 Normalized Acceleration 或 Acceleration 類型的時程函數。

### 12-1. HTTP 方法及 URL

| 方法 | URL | 說明 |
|--------|-----|------|
| `GET` | `{base_url}/db/THMS` | 全部查詢 |
| `GET` | `{base_url}/db/THMS/{id}` | 查詢指定 ID |
| `POST` | `{base_url}/db/THMS` | 創建 |
| `PUT` | `{base_url}/db/THMS` | 全部修改 |
| `PUT` | `{base_url}/db/THMS/{id}` | 修改指定 ID |
| `DELETE` | `{base_url}/db/THMS` | 全部刪除 |
| `DELETE` | `{base_url}/db/THMS/{id}` | 刪除指定 ID |

### 12-2. 參數

| No. | 說明 | Key | 值類型 | 預設值 | 必填 |
|-----|------|-----|------------|---------|----------|
| 1 | 多點激勵列表 | `ITEMS` | Array[Object] | - | Required |
| (1) | 序號 | `ID` | Integer | 0 | Optional |
| (2) | 時程載重狀況名稱 | `LCNAME` | String | - | Required |
| (3) | 水平地面加速度角度 | `ANGLE` | Number | 0 | Optional |
| (4) | X 方向函數名稱（僅限 NormAccel/Acceleration 類型） | `FUNCX` | String | - | Required |
| (5) | X 方向縮放係數 | `SCALEX` | Number | - | Required |
| (6) | X 方向到達時間 | `ATIMEX` | Number | 0 | Optional |
| (7) | Y 方向函數名稱 | `FUNCY` | String | - | Optional |
| (8) | Y 方向縮放係數 | `SCALEY` | Number | - | Optional |
| (9) | Y 方向到達時間 | `ATIMEY` | Number | 0 | Optional |
| (10) | Z 方向函數名稱 | `FUNCZ` | String | - | Optional |
| (11) | Z 方向縮放係數 | `SCALEZ` | Number | - | Optional |
| (12) | Z 方向到達時間 | `ATIMEZ` | Number | 0 | Optional |

### 12-3. Request Body 範例

```json
{
  "Assign": {
    "1": {
      "ITEMS": [
        {
          "ID": 1,
          "LCNAME": "TH01_Linear_Modal",
          "ANGLE": 0,
          "FUNCX": "ElCentro_EW",
          "SCALEX": 1.0,
          "ATIMEX": 0,
          "FUNCY": "ElCentro_NS",
          "SCALEY": 1.0,
          "ATIMEY": 0,
          "FUNCZ": "ElCentro_UD",
          "SCALEZ": 0.667,
          "ATIMEZ": 0
        }
      ]
    }
  }
}
```

### 12-4. Python 範例代碼

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── 다중 지점 가진 생성 ──────────────────────────────────────────────────────
payload = {
    "Assign": {
        "1": {
            "ITEMS": [
                {
                    "ID": 1,
                    "LCNAME": "TH01_Linear_Modal",
                    "ANGLE": 0.0,
                    "FUNCX": "ElCentro_EW",
                    "SCALEX": 1.0,
                    "ATIMEX": 0.0,
                    "FUNCY": "ElCentro_NS",
                    "SCALEY": 1.0,
                    "ATIMEY": 0.0,
                    "FUNCZ": "ElCentro_UD",
                    "SCALEZ": 0.667,
                    "ATIMEZ": 0.0
                }
            ]
        }
    }
}

resp = requests.post(f"{BASE_URL}/db/THMS", json=payload, headers=HEADERS)
print("THMS POST:", resp.status_code)

# ── 전체 조회 ────────────────────────────────────────────────────────────────
resp = requests.get(f"{BASE_URL}/db/THMS", headers=HEADERS)
print("THMS GET:", resp.json())
```

---

## End-to-End 工作流範例<a id="workflow-example"></a>

這是展示反應譜分析和時程分析典型設置順序的範例。

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_API_KEY"
}

# ── STEP 1: 응답 스펙트럼 함수 생성 (KDS 41-17-00:2019) ─────────────────────
spfc = {
    "Assign": {
        "1": {
            "NAME": "RS_KDS2019",
            "iTYPE": 1,
            "iMETHOD": 0,
            "SCALE": 1.0,
            "GRAV": 9.806,
            "DRATIO": 0.05,
            "STR": {"SPEC_CODE": "KDS(41-17-00:2019)"},
            "OPT": {"SC_": 2, "iSEISZONE": 0},
            "VAL": {
                "aSRA": [0.22, 0.154],
                "aSCP": [1.0, 1.5],
                "PERIOD": 4.0,
                "IE": 1.2,
                "R_": 5.0,
                "ZONEFACTOR": 0.22
            }
        }
    }
}
r = requests.post(f"{BASE_URL}/db/SPFC", json=spfc, headers=HEADERS)
print("STEP 1 - SPFC:", r.status_code)

# ── STEP 2: 응답 스펙트럼 하중 케이스 생성 ──────────────────────────────────
splc = {
    "Assign": {
        "1": {
            "NAME": "RS_EQ_XY",
            "DIR": "XY",
            "ANGLE": 0.0,
            "SCALE": 1.0,
            "PMFT": 1.0,
            "bDAMP": True,
            "INTERP": "LOG",
            "COMTYPE": "CQC",
            "bADDSIGN": True,
            "iSIGNTYPE": 0,
            "bMODE": True,
            "aFUNCNAME": ["RS_KDS2019"],
            "aUSEMODE": [
                {"bUSE": True, "MSFACTOR": 1},
                {"bUSE": True, "MSFACTOR": 1},
                {"bUSE": True, "MSFACTOR": 1}
            ],
            "bCDAMP": True,
            "iMDTYPE": 1,
            "DALL": 0.05
        }
    }
}
r = requests.post(f"{BASE_URL}/db/SPLC", json=splc, headers=HEADERS)
print("STEP 2 - SPLC:", r.status_code)

# ── STEP 3: 시간이력 함수 생성 (El Centro 지진파) ────────────────────────────
thfc = {
    "Assign": {
        "1": {
            "NAME": "ElCentro_EW",
            "FUNCTYPE": 1,
            "iTYPE": 1,
            "iMETHOD": 1,
            "MAXVALUE": 0.348,
            "GRAV": 9.806,
            "aFUNCDATA": [
                {"TIME": 0.02, "VALUE":  0.00517},
                {"TIME": 0.04, "VALUE":  0.00421},
                # ... 실제 데이터 추가 ...
            ]
        }
    }
}
r = requests.post(f"{BASE_URL}/db/THFC", json=thfc, headers=HEADERS)
print("STEP 3 - THFC:", r.status_code)

# ── STEP 4: 시간이력 전역 제어 설정 ─────────────────────────────────────────
thgc = {
    "Assign": {
        "1": {
            "GNT": 0,
            "ILT": 0,
            "aILL": [{"SLC": "DL", "SF": 1.0, "LCT": 1}],
            "IEPI": True,
            "NSTEP": 1,
            "bROT": False,
            "SNIO": 1,
            "bPCF": True,
            "MAXNS": 10,
            "MAXIT": 30,
            "bDN": True,
            "bFN": False,
            "bEN": False,
            "DN": 0.001,
            "FN": 0.001,
            "EN": 0.001,
            "bULSM": False,
            "ULSM": 5,
            "ENERGYRESULT": True,
            "SDVI": True,
            "SDVE": True,
            "SDST": True,
            "SDHY": True,
            "SDIS": True,
            "bMSSSTATUS": True
        }
    }
}
r = requests.post(f"{BASE_URL}/db/THGC", json=thgc, headers=HEADERS)
print("STEP 4 - THGC:", r.status_code)

# ── STEP 5: 시간이력 하중 케이스 생성 (Linear Modal Transient) ───────────────
this = {
    "Assign": {
        "1": {
            "COMMON": {
                "NAME": "TH_EQ_Linear",
                "iATYPE": 1,        # Linear
                "iAMETHOD": 1,      # Modal
                "iTHTYPE": 1,       # Transient
                "ENDTIME": 40.0,
                "INC": 0.01,
                "iOUT": 1,
                "INITMETHOD": "INIT",
                "INITLOAD": 0,
                "bDVA": False,
                "bKEEP": False,
                "iMDTYPE": 1        # Modal 감쇠
            },
            "DALL": 0.05
        }
    }
}
r = requests.post(f"{BASE_URL}/db/THIS", json=this, headers=HEADERS)
print("STEP 5 - THIS:", r.status_code)

# ── STEP 6: 지반 가속도 적용 ────────────────────────────────────────────────
thga = {
    "Assign": {
        "1": {
            "NAME": "TH_EQ_Linear",
            "ANGLE": 0.0,
            "FUNCX": "ElCentro_EW",
            "SCALEX": 1.0,
            "ATIMEX": 0.0,
            "FUNCY": "ElCentro_EW",
            "SCALEY": 0.85,
            "ATIMEY": 0.0,
            "FUNCZ": "ElCentro_EW",
            "SCALEZ": 0.667,
            "ATIMEZ": 0.0
        }
    }
}
r = requests.post(f"{BASE_URL}/db/THGA", json=thga, headers=HEADERS)
print("STEP 6 - THGA:", r.status_code)

print("\n=== 동적 하중 설정 완료 ===")
```

---

*下一部分：[109_DB_Construction_Stage.md](109_DB_Construction_Stage.md)*
