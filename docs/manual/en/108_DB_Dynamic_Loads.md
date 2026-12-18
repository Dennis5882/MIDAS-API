# 108. DB – Dynamic Loads

> **Unofficial reference translation** of [108_DB_Dynamic_Loads.md](../108_DB_Dynamic_Loads.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

Database APIs for dynamic loads.  
Covers Response Spectrum functions and load cases, and Time History global control, functions and load cases.

> **Base URL**
> - MIDAS CIVIL NX : `https://moa-engineers.midasit.com:443/civil`
> - MIDAS GEN NX   : `https://moa-engineers.midasit.com:443/gen`
>
> **Authentication** : include `MAPI-Key: <your-api-key>` in every request header

---

## Contents<a id="contents"></a>

| # | Endpoint | Description |
|---|----------|------|
| 1 | [/db/SPFC](#db-spfc) | Response spectrum functions |
| 2 | [/db/SPLC](#db-splc) | Response spectrum load cases |
| 3 | [/db/THGC](#db-thgc) | Time history global control |
| 4 | [/db/THGC-M1](#db-thgc-m1) | Time history global control (Hyper-S) |
| 5 | [/db/THOO-M1](#db-thoo-m1) | Time history output options (Hyper-S) |
| 6 | [/db/THIS](#db-this) | Time history load cases |
| 7 | [/db/THIS-M1](#db-this-m1) | Time history load cases (Hyper-S) |
| 8 | [/db/THFC](#db-thfc) | Time history functions |
| 9 | [/db/THGA](#db-thga) | Ground acceleration |
| 10 | [/db/THNL](#db-thnl) | Dynamic nodal loads |
| 11 | [/db/THSL](#db-thsl) | Time varying static loads |
| 12 | [/db/THMS](#db-thms) | Multiple support excitation |

---

## 1. /db/SPFC – Response Spectrum Functions<a id="db-spfc"></a>

Defines response spectrum functions.  
The `STR.SPEC_CODE` value supports a range of design codes, including User defined, Korean codes, US codes, Eurocode, China, India and Taiwan.

### 1-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/SPFC` | Get all response spectrum functions |
| `GET` | `{base_url}/db/SPFC/{id}` | Get the response spectrum function with a specific ID |
| `POST` | `{base_url}/db/SPFC` | Create a response spectrum function |
| `PUT` | `{base_url}/db/SPFC` | Modify all response spectrum functions |
| `PUT` | `{base_url}/db/SPFC/{id}` | Modify the response spectrum function with a specific ID |
| `DELETE` | `{base_url}/db/SPFC` | Delete all response spectrum functions |
| `DELETE` | `{base_url}/db/SPFC/{id}` | Delete the response spectrum function with a specific ID |

### 1-2. Common parameters (all code types)

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | RS function name | `NAME` | String | - | Required |
| 2 | Spectrum data type (1=normalized acceleration, 2=acceleration, 3=velocity, 4=displacement) | `iTYPE` | Integer | - | Required |
| 3 | Scale method (0=Scale Factor, 1=Max Value) | `iMETHOD` | Integer | 0 | Optional |
| 4 | Scale value | `SCALE` | Number | - | Required |
| 5 | Gravitational acceleration (normalized acceleration type only) | `GRAV` | Number | - | Required |
| 6 | Damping ratio | `DRATIO` | Number | 0.05 | Optional |
| 7 | Description | `DESC` | String | Blank | Optional |

---

#### 1-2-A. User Type

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 8 | Function data array | `aFUNC` | Array[Object] | - | Required |
| (1) | Period (sec) | `PERIOD` | Number | - | Required |
| (2) | Value (depends on data type) | `VALUE` | Number | - | Required |

**Request Body example (User Type)**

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

Selects a Korean design code with the `SPEC_CODE` value of the `STR` object.

| SPEC_CODE value | Description |
|---|---|
| `"KDS(41-17-00:2019)"` | KDS 41 17 00 : 2019 Seismic Design Standard |
| `"KDS(17-10-00:2018)"` | KDS 17 10 00 : 2018 Seismic Design Standard for Highway Bridges |
| `"KS_BRG"` | Korean bridge code |
| `"KBC2016"` | KBC 2016 |
| `"KBC2009"` | KBC 2009 |
| `"KBC2005"` | KBC 2005 |
| `"KS2000"` | KS 2000 |

**KDS(41-17-00:2019) additional parameters**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 8 | Code data (STR object) | `STR` | Object | - | Required |
| (1) | Design spectrum code | `SPEC_CODE` | `"KDS(41-17-00:2019)"` | - | Required |
| 9 | Option data (OPT object) | `OPT` | Object | - | Optional |
| (1) | Site class (0=S1, 1=S2, 2=S3, 3=S4, 4=S5, 5=S6) | `SC_` | Integer | 0 | Optional |
| (2) | Seismic zone (0=Zone 1, 1=Zone 2) | `iSEISZONE` | Integer | 0 | Optional |
| 10 | Coefficient data (VAL object) | `VAL` | Object | - | Required |
| (1) | Spectral response acceleration [Sds, Sd1] | `aSRA` | Array[Number, 2] | - | Required |
| (2) | Site coefficients [Fa, Fv] | `aSCP` | Array[Number, 2] | - | Required |
| (3) | Maximum period | `PERIOD` | Number | - | Required |
| (4) | Importance factor (Ie) | `IE` | Number | - | Required |
| (5) | Response modification factor (R) | `R_` | Number | - | Required |
| (6) | EPA (zone factor) | `ZONEFACTOR` | Number | - | Required |
| 11 | Calculation option | `CALC_OPT` | Boolean | false | Create Only |

**KDS(17-10-00:2018) additional parameters**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| (1) | Site class (0=S1 – 5=S6) | `SC_` | Integer | 0 | Optional |
| (2) | Seismic zone (0=Zone 1, 1=Zone 2) | `iSEISZONE` | Integer | 0 | Optional |
| VAL.(1) | Site coefficients [Fa, Fv] | `aSCP` | Array[Number, 2] | - | Required |
| VAL.(2) | Maximum period | `PERIOD` | Number | - | Required |
| VAL.(3) | Seismic risk factor (I) | `IE` | Number | - | Required |

**KS_BRG (Korean bridge) additional parameters**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| VAL.(1) | Seismic zone factor (Ar): Area I=0.11, Area II=0.07 | `EPA` | Number | - | Required |
| VAL.(2) | Maximum period | `PERIOD` | Number | - | Required |
| VAL.(3) | Site profile type (S1=1.0, S2=1.2, S3=1.5, S4=2.0) | `SPTYPE` | Number | - | Required |
| VAL.(4) | Importance factor (I) | `IE` | Number | - | Required |
| VAL.(5) | Response modification factor (R) | `R_` | Number | - | Required |

**Request Body example (KDS 41-17-00:2019)**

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

| SPEC_CODE value | Description |
|---|---|
| `"AASHTO-LRFD12"` | AASHTO LRFD 2012 |
| `"IBC2012"` | IBC 2012 |
| `"IBC2009"` | IBC 2009 |
| `"IBC2000"` | IBC 2000 |
| `"UBC97"` | UBC 1997 |
| `"UBC88"` | UBC 1988 |

**Request Body example (IBC 2012)**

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

| SPEC_CODE value | Description |
|---|---|
| `"EURO2004"` | Eurocode 8 (2004) |
| `"EURO1996"` | Eurocode 8 (1996) |
| `"EURO1996_ELA"` | Eurocode 8 (1996) Elastic |

**EURO2004 main additional parameters**

| Description | Key | Remarks |
|------|-----|------|
| Spectrum type (1=Elastic, 2=Design) | `SPECTYPE` | OPT object |
| Ground type (0=A, 1=B, 2=C, 3=D, 4=E) | `GROUTYPE` | OPT object |
| National annex code | `NATIONALANNEX` | OPT object |

**Request Body example (EURO2004)**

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

> ⚠️ Checked 2026-08-25: The previous document did not document the China/Japan/Taiwan/India/Other Countries Types at all (the same kind of omission as MVHL). Based on the source [Response Spectrum Functions - China](https://support.midasuser.com/hc/en-us/articles/39473334759065), only GB50011-2010, the latest and most representative of the 9 codes, is documented with all fields, and the other 8 are summarized in a SPEC_CODE mapping table (SECT/TDMT principle).

| SPEC_CODE value | Description |
| --- | --- |
| `"CH2010"` | China (GB50011-2010) — representative example below |
| `"GB50111_2006"` | China (GB50111-2006) |
| `"CH2001"` | China (GB50011-2001) |
| `"CHSH2003"` | China Shanghai (DGJ08-9-2003) |
| `"CH_BRG89"` | China (JTJ004-89) |
| `"JTG/T 2231-01-2020"` | China (JTG/T 2231-01-2020) |
| `"JTG/T B02-01-2008"` | China (JTG/T B02-01-2008) |
| `"CH_GBJ111_87"` | China (GBJ11-87) |
| `"CJJ 166-2011"` | China (CJJ 166-2011) |

**GB50011-2010 additional parameters**

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 8-(2) | Design seismic intensity (Seismic Fortification Intensity) | `SFI`(STR) | String | `"0.05g"` | Optional |
| 8-(3) | Site category (I0/I1/II/III/IV) | `SC_`(STR) | String | `"I0"` | Optional |
| 8-(4) | Earthquake influence (Frequent/Middle/Scarce) | `EQ_`(STR) | String | – | Required |
| 9-(1) | Source type (0/1/2) | `NSC`(OPT) | Integer | 0 | Optional |
| 9-(2) | Nominal lateral force (0=shear force difference, 1=inertial force) | `nLForce`(OPT) | Integer | 0 | Optional |
| 10-(1) | Design characteristic period [Tg, Tg1, Tg2] (GB50011-2010 uses only Tg) | `aTG`(VAL) | Array[Number,3] | – | Required |
| 10-(2) | Damping ratio | `DP`(VAL) | Number | – | Required |
| 10-(3) | Maximum seismic influence coefficient | `MaxEQ`(VAL) | Number | – | Required |
| 10-(4) | Maximum period | `PERIOD`(VAL) | Number | – | Required |

**Request Body example (GB50011-2010)**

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

| SPEC_CODE value | Description |
| --- | --- |
| `"JPN2000"` | Japan (Arch. 2000) |
| `"JP_BRG2017"` | Japan (Bridge 2017, MIDAS CIVIL NX JP version only) |
| `"JP_BRG2012"` | Japan (Bridge 2012, MIDAS CIVIL NX JP version only) |
| `"JP_BRG2002"` | Japan (Bridge 2002) |

**JPN2000(Arch.2000) additional parameters**

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 9-(1) | Seismic zone factor (Z) 0=1.0/1=0.9/2=0.8/3=0.7 | `iSEISZONEFACTOR`(OPT) | Integer | 0 | Optional |
| 9-(2) | Ground type (I/II/III) | `SOILCLASS`(OPT) | Integer | 0 | Optional |
| 10-(1) | Maximum period | `PERIOD`(VAL) | Number | – | Required |
| 10-(2) | Base shear coefficient (Co) | `CO`(VAL) | Number | – | Required |

**Common additional parameters for Bridge2017/2012/2002** (only SPEC_CODE differs)

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 9-(1) | Ground type (I/II/III) | `SOILCLASS`(OPT) | Integer | 0 | Optional |
| 9-(2) | Seismic zone (Bridge2017/2012: A1/A2/B1/B2/C, Bridge2002: A/B/C) | `iSEISZONE`(OPT) | Integer | 0 | Optional |
| 9-(3) | Seismic input method (Level1/Level2 Type I/Level2 Type II) | `iEQMETHOD`(OPT) | Integer | 0 | Optional |
| 10-(1) | Maximum period | `PERIOD`(VAL) | Number | – | Required |
| 10-(2) | Modification factor (Cz) — ⚠️ MIDAS calculates a different value automatically, so the input value is ignored | `CZ`(VAL) | Number | – | Required |

**Request Body example (JPN2000)**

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

> ⚠️ The source [Response Spectrum Functions - Taiwan](https://support.midasuser.com/hc/en-us/articles/39473471043737) is a large article covering 7 codes, so only the latest, Taiwan (2022), is documented with all fields.

| SPEC_CODE value | Description |
| --- | --- |
| `"TAIWAN(2022)"` | Taiwan 2022 — representative example below |
| `"TAIWAN06"` | Taiwan 2006 |
| `"TAIWAN99H"` | Taiwan 1999 Horizontal |
| `"TAIWAN99V"` | Taiwan 1999 Vertical |
| `"TAIWAN(2011)"` | Taiwan Bridge 98 |
| `"TAIWAN89H_BRG"` | Taiwan Bridge 89 Horizontal |
| `"TAIWAN89V_BRG"` | Taiwan Bridge 89 Vertical |

**Taiwan(2022) additional parameters**

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 9-(1) | Site type (Type1/2/3/User Input) | `SOILCLASS`(OPT) | Integer | 0 | Optional |
| 9-(2) | Seismic zone (General/Near Fault/Taipei Basin) | `iSEISZONE`(OPT) | Integer | 0 | Optional |
| 9-(3) | Spectrum direction (0=horizontal/1=vertical) | `iSPECTYPE`(OPT) | Integer | 0 | Optional |
| 9-(4) | Spectrum purpose (0=Design/1=Small-Medium/2=Maximum) | `iSPECUSE`(OPT) | Integer | 0 | Optional |
| 9-(5) | Sub-zone (Taipei Basin I–IV/User Input, when the zone is Taipei Basin) | `iSUBZONE`(OPT) | Integer | 0 | Optional |
| 10-(1) | Horizontal spectral acceleration [Sds,Sd1,Sms,Sm1] (General/Near Fault zone) | `aSRA`(VAL) | Array[Number,4] | – | Required |
| 10-(2) | Taipei Basin spectral acceleration [Sds_t,Sd1_t,Sms_t,Sm1_t] (Taipei Basin zone) | `aSRA_T`(VAL) | Array[Number,4] | – | Required |
| 10-(3) | Near-fault effect [Nda,Ndv,Nma,Nmv] (Near Fault zone) | `aNSF`(VAL) | Array[Number,4] | – | Required |
| 10-(4) | Site coefficients [Fda,Fdv,Fma,Fmv] (General/Near Fault zone) | `aSMF`(VAL) | Array[Number,4] | – | Required |
| 10-(5) | Damping ratio (%) | `DP`(VAL) | Number | – | Required |
| 10-(6) | Maximum period | `PERIOD`(VAL) | Number | – | Required |
| 10-(7) | Importance factor (I) | `IF`(VAL) | Number | – | Required |
| 10-(8) | Seismic amplification factor (ay) | `SMFACTOR`(VAL) | Number | – | Required |
| 10-(9) | Response modification factor (R) | `RMFACTOR`(VAL) | Number | – | Required |
| 10-(10) | Fundamental period (T1) | `FUNDAMENTAL_PERIOD`(VAL) | Number | – | Required |

**Request Body example (Taiwan 2022, Near Fault Zone)**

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

| SPEC_CODE value | Description |
| --- | --- |
| `"IS1893(2016)"` | India (IS1893:2016) |
| `"IS2002"` | India (IS1893:2002) |
| `"IRC:SP:114-2018"` | India (IRC:SP:114-2018) |

**Common additional parameters (common to the 3 codes)**

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 9-(1) | Soil type (I=Rock/Hard, II=Medium, III=Soft) | `SOILCLASS`(OPT) | Integer | 0 | Optional |
| 9-(2) | Seismic zone (II 0.10/III 0.16/IV 0.24/V 0.36; IRC:SP:114-2018 also supports User Defined=4) | `iSEISZONE`(OPT) | Integer | 0 | Optional |
| 10-(1) | Damping ratio (%) | `DP`(VAL) | Number | – | Required |
| 10-(2) | Maximum period | `PERIOD`(VAL) | Number | – | Required |
| 10-(3) | Importance factor (I) | `IE`(VAL) | Number | – | Required |
| 10-(4) | Response reduction factor (R) | `R_`(VAL) | Number | – | Required |
| 10-(5) | Damping multiplying factor (fixed at 1) | `DPFAC`(VAL) | Integer | – | Required |
| 10-(6) | User-defined seismic zone value (IRC:SP:114-2018, only when `iSEISZONE`=4) | `USERDEFSEISZONE`(VAL) | Number | – | Required |

**Request Body example (IS1893:2016)**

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

> ⚠️ The source [Response Spectrum Functions - Other Countries](https://support.midasuser.com/hc/en-us/articles/39508838720153) is a large article covering 8 country codes, so only Canada (NBC95), which has the simplest fields, is fully documented and the rest keep only the SPEC_CODE mapping.

| SPEC_CODE value | Description |
| --- | --- |
| `"NBC95"` | Canada (NBC 1995) — representative example below |
| `"NTC2018"` | Italy (NTC 2018) |
| `"DPWH-LRFD BSDS(2013)"` | Philippines (DPWH-LRFD BSDS 2013) |
| `"AS 5100.2(2017)"` | Australia (AS 5100.2:2017) |
| `"NSR-10"` | Colombia (NSR-10) |
| `"P100-1(2013)"` | Romania (P100-1:2013) |
| `"SP 268.1325800.2016"` | Russia (SP 268.1325800.2016) |
| `"DPT.1301/1302-61:2018"` | Thailand (DPT.1301/1302-61:2018) |

**Canada NBC95 additional parameters**

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| 9-(1) | Acceleration zone (Za, 0–6) | `ZA`(OPT) | Integer | 0 | Optional |
| 9-(2) | Velocity zone (Zv, 0–6) | `ZV`(OPT) | Integer | 0 | Optional |
| 10-(1) | Maximum period | `PERIOD`(VAL) | Number | – | Required |
| 10-(2) | Zonal velocity ratio (v) | `V`(VAL) | Number | – | Required |

**Request Body example (Canada NBC95)**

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

### 1-3. Python example code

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
**Additional fields from the OM source — Response Spectrum Functions - User Type ([35963686253593](https://support.midasuser.com/hc/en-us/articles/35963686253593))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys found only in the Schema/request examples (may include typos in the source): `AG`, `AGR`, `ALPHA`, `BT`, `BYCODE`, `CDISTANCE`, `DEPTH`, `DIV`, `DP2`, `ETA1`, `ETA2`, `FO`, `GAMMA`, `IMPORTANT_BRIDGE`, `I_`, `K1`, `K2`, `K3`, `K4`, `KD`, `KH`, `KP`, `KPSI`, `KR`, `KW`, `LARGEBRIDEGE`, `METHOD`, `MU`, `PARATYPE`, `PGA`, `PHI`, `Q`, `Q0`, `REGION`, `RESIONTYPE`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `RMF`, `SCCOPT`, `SI`, `SMAX`, `SOILFACTOR`, `SOIL_CATEGORY`, `ST`, `TB`, `TC`, `TCSTAR`, `TD`, `TL`, `TS`, `XI`, `ZM`, `aEP`, `aIF`, `aMSRACC`, `aSC`, `bE2_005`, `bRELIEVE`, `bVACC`, `iGROUTYPE`, `iSEISSOURCETYPE`, `iSPTYPE`, `iVACC`

<!-- /om-fields -->

<!-- om-fields:39235144118297 -->
**Additional fields from the OM source — Response Spectrum Functions - Korea ([39235144118297](https://support.midasuser.com/hc/en-us/articles/39235144118297))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (7) | [KBC(2016)] Depth to MR | `"DEPTH"` | Number | - | **Required** |
| (4) | [KBC(2005)] Relieve Design Spectrum Acceleration | `"bRELIEVE"` | Boolean | false | Optional |

Keys found only in the Schema/request examples (may include typos in the source): `AG`, `AGR`, `ALPHA`, `BT`, `BYCODE`, `CDISTANCE`, `DIV`, `DP2`, `ETA1`, `ETA2`, `FO`, `GAMMA`, `IMPORTANT_BRIDGE`, `I_`, `K1`, `K2`, `K3`, `K4`, `KD`, `KH`, `KP`, `KPSI`, `KR`, `KW`, `LARGEBRIDEGE`, `METHOD`, `MU`, `PARATYPE`, `PGA`, `PHI`, `Q`, `Q0`, `REGION`, `RESIONTYPE`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `SCCOPT`, `SI`, `SMAX`, `SOILFACTOR`, `SOIL_CATEGORY`, `ST`, `TB`, `TC`, `TCSTAR`, `TD`, `TL`, `TS`, `XI`, `ZM`, `aEP`, `aIF`, `aMSRACC`, `aSC`, `bE2_005`, `bVACC`, `iGROUTYPE`, `iSEISSOURCETYPE`, `iSPTYPE`, `iVACC`

<!-- /om-fields -->

<!-- om-fields:39235469691033 -->
**Additional fields from the OM source — Response Spectrum Functions - US ([39235469691033](https://support.midasuser.com/hc/en-us/articles/39235469691033))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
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

Keys found only in the Schema/request examples (may include typos in the source): `AG`, `AGR`, `ALPHA`, `BT`, `BYCODE`, `DEPTH`, `DIV`, `DP2`, `ETA1`, `ETA2`, `FO`, `GAMMA`, `IMPORTANT_BRIDGE`, `I_`, `K1`, `K2`, `K3`, `K4`, `KD`, `KH`, `KP`, `KPSI`, `KR`, `KW`, `LARGEBRIDEGE`, `METHOD`, `MU`, `PARATYPE`, `PHI`, `Q`, `Q0`, `REGION`, `RESIONTYPE`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `SI`, `SMAX`, `SOILFACTOR`, `SOIL_CATEGORY`, `ST`, `TB`, `TC`, `TCSTAR`, `TD`, `TS`, `XI`, `ZM`, `aEP`, `aIF`, `bE2_005`, `bRELIEVE`, `bVACC`, `iGROUTYPE`, `iVACC`

<!-- /om-fields -->

<!-- om-fields:39235490544281 -->
**Additional fields from the OM source — Response Spectrum Functions - Eurocode ([39235490544281](https://support.midasuser.com/hc/en-us/articles/39235490544281))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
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

Keys found only in the Schema/request examples (may include typos in the source): `BT`, `BYCODE`, `CDISTANCE`, `DEPTH`, `DIV`, `DP2`, `ETA1`, `ETA2`, `FO`, `GAMMA`, `IMPORTANT_BRIDGE`, `K1`, `K2`, `K3`, `K4`, `KH`, `KP`, `KPSI`, `LARGEBRIDEGE`, `METHOD`, `MU`, `PGA`, `PHI`, `REGION`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `SCCOPT`, `SI`, `SMAX`, `SOIL_CATEGORY`, `ST`, `TCSTAR`, `TL`, `TS`, `TYPE2`, `ZM`, `aEP`, `aIF`, `aMSRACC`, `aSC`, `bE2_005`, `bRELIEVE`, `bVACC`, `iGROUTYPE`, `iSEISSOURCETYPE`, `iSPTYPE`, `iVACC`

<!-- /om-fields -->

<!-- om-fields:39473334759065 -->
**Additional fields from the OM source — Response Spectrum Functions - China ([39473334759065](https://support.midasuser.com/hc/en-us/articles/39473334759065))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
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

Keys found only in the Schema/request examples (may include typos in the source): `AG`, `AGR`, `ALPHA`, `BYCODE`, `CDISTANCE`, `DEPTH`, `FO`, `I_`, `K1`, `K2`, `K3`, `K4`, `KD`, `KP`, `KPSI`, `KR`, `KW`, `METHOD`, `MU`, `PARATYPE`, `PGA`, `PHI`, `Q`, `Q0`, `REGION`, `RESIONTYPE`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `SCCOPT`, `SOILFACTOR`, `SOIL_CATEGORY`, `TB`, `TC`, `TCSTAR`, `TD`, `TL`, `TS`, `XI`, `aEP`, `aMSRACC`, `aSC`, `bRELIEVE`, `iGROUTYPE`, `iSEISSOURCETYPE`, `iSPTYPE`

<!-- /om-fields -->

<!-- om-fields:39473375938969 -->
**Additional fields from the OM source — Response Spectrum Functions - Japan ([39473375938969](https://support.midasuser.com/hc/en-us/articles/39473375938969))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys found only in the Schema/request examples (may include typos in the source): `AG`, `AGR`, `ALPHA`, `BT`, `BYCODE`, `CDISTANCE`, `DEPTH`, `DIV`, `DP2`, `ETA1`, `ETA2`, `FO`, `GAMMA`, `IMPORTANT_BRIDGE`, `I_`, `K1`, `K2`, `K3`, `K4`, `KD`, `KH`, `KP`, `KPSI`, `KR`, `KW`, `LARGEBRIDEGE`, `METHOD`, `MU`, `PARATYPE`, `PGA`, `PHI`, `Q`, `Q0`, `REGION`, `RESIONTYPE`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `SCCOPT`, `SI`, `SMAX`, `SOILFACTOR`, `SOIL_CATEGORY`, `ST`, `TB`, `TC`, `TCSTAR`, `TD`, `TL`, `TS`, `XI`, `ZM`, `aEP`, `aIF`, `aMSRACC`, `aSC`, `bE2_005`, `bRELIEVE`, `bVACC`, `iGROUTYPE`, `iSEISSOURCETYPE`, `iSPTYPE`, `iVACC`

<!-- /om-fields -->

<!-- om-fields:39473471043737 -->
**Additional fields from the OM source — Response Spectrum Functions - Taiwan ([39473471043737](https://support.midasuser.com/hc/en-us/articles/39473471043737))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| (5) | [Taiwan(1999) Horizontal] Seismic Magnify Factor(ay) ¹⁾ · Preset Value: 1.2, 1.5 | `"ALPHA"` | Number | - | **Required** |
| (5) | [TaiwanBrg(89) Horizontal] Seismic Magnify Factor(ay) ¹⁾ · Preset Value: 1.65, 1.70, 1.90 | `"ALPHA"` | Number | - | **Required** |

Keys found only in the Schema/request examples (may include typos in the source): `AG`, `AGR`, `BT`, `BYCODE`, `CDISTANCE`, `DEPTH`, `DIV`, `DP2`, `ETA1`, `ETA2`, `FO`, `GAMMA`, `IMPORTANT_BRIDGE`, `I_`, `K1`, `K2`, `K3`, `K4`, `KD`, `KH`, `KP`, `KPSI`, `KR`, `KW`, `LARGEBRIDEGE`, `METHOD`, `MU`, `PARATYPE`, `PGA`, `PHI`, `Q`, `Q0`, `REGION`, `RESIONTYPE`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `SCCOPT`, `SI`, `SMAX`, `SOILFACTOR`, `SOIL_CATEGORY`, `ST`, `TB`, `TC`, `TCSTAR`, `TD`, `TL`, `TS`, `XI`, `ZM`, `aEP`, `aIF`, `aMSRACC`, `aSC`, `bE2_005`, `bRELIEVE`, `bVACC`, `iGROUTYPE`, `iSEISSOURCETYPE`, `iSPTYPE`, `iVACC`

<!-- /om-fields -->

<!-- om-fields:39508760179097 -->
**Additional fields from the OM source — Response Spectrum Functions - India ([39508760179097](https://support.midasuser.com/hc/en-us/articles/39508760179097))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys found only in the Schema/request examples (may include typos in the source): `AG`, `AGR`, `ALPHA`, `BT`, `BYCODE`, `CDISTANCE`, `DEPTH`, `DIV`, `DP2`, `ETA1`, `ETA2`, `FO`, `GAMMA`, `IMPORTANT_BRIDGE`, `I_`, `K1`, `K2`, `K3`, `K4`, `KD`, `KH`, `KP`, `KPSI`, `KR`, `KW`, `LARGEBRIDEGE`, `METHOD`, `MU`, `PARATYPE`, `PGA`, `PHI`, `Q`, `Q0`, `REGION`, `RESIONTYPE`, `RESION_SEISMICITY`, `RISK_CATEGORY`, `SCCOPT`, `SI`, `SMAX`, `SOILFACTOR`, `SOIL_CATEGORY`, `ST`, `TB`, `TC`, `TCSTAR`, `TD`, `TL`, `TS`, `XI`, `ZM`, `aEP`, `aIF`, `aMSRACC`, `aSC`, `bE2_005`, `bRELIEVE`, `bVACC`, `iGROUTYPE`, `iSEISSOURCETYPE`, `iSPTYPE`, `iVACC`

<!-- /om-fields -->

<!-- om-fields:39508838720153 -->
**Additional fields from the OM source — Response Spectrum Functions - Other Countries ([39508838720153](https://support.midasuser.com/hc/en-us/articles/39508838720153))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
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

Keys found only in the Schema/request examples (may include typos in the source): `ALPHA`, `BT`, `CDISTANCE`, `DEPTH`, `DIV`, `DP2`, `ETA1`, `ETA2`, `GAMMA`, `IMPORTANT_BRIDGE`, `KD`, `KH`, `KR`, `KW`, `LARGEBRIDEGE`, `Q0`, `RESIONTYPE`, `SCCOPT`, `SI`, `SMAX`, `SOILFACTOR`, `ST`, `TL`, `TS`, `ZM`, `aIF`, `aSC`, `bE2_005`, `bRELIEVE`, `bVACC`, `iSEISSOURCETYPE`, `iSPTYPE`, `iVACC`

<!-- /om-fields -->


---

## 2. /db/SPLC – Response Spectrum Load Cases<a id="db-splc"></a>

Defines response spectrum load cases.

### 2-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/SPLC` | Get all |
| `GET` | `{base_url}/db/SPLC/{id}` | Get by ID |
| `POST` | `{base_url}/db/SPLC` | Create |
| `PUT` | `{base_url}/db/SPLC` | Modify all |
| `PUT` | `{base_url}/db/SPLC/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/SPLC` | Delete all |
| `DELETE` | `{base_url}/db/SPLC/{id}` | Delete by ID |

### 2-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Load case name | `NAME` | String | - | Required |
| 2 | Description | `DESC` | String | Blank | Optional |
| 3 | Direction (`"XY"` or `"Z"`) | `DIR` | String | `"XY"` | Optional |
| 4 | Excitation angle | `ANGLE` | Number | 0 | Optional |
| 5 | Scale factor | `SCALE` | Number | - | Required |
| 6 | Period modification factor | `PMFT` | Number | - | Required |
| 7 | List of spectrum function names | `aFUNCNAME` | Array[String] | - | Required |
| 8 | Spectrum data interpolation method (`"LINEAR"` / `"LOG"`) | `INTERP` | String | `"LINEAR"` | Optional |
| 9 | Modal combination method (`"SRSS"` / `"CQC"` / `"ABS"` / `"Linear"`) | `COMTYPE` | String | `"CQC"` | Optional |
| 10 | Add signs to results | `bADDSIGN` | Boolean | false | Optional |
| 11 | Sign method (0=along the major mode direction, 1=along the absolute maximum direction) | `iSIGNTYPE` | Integer | 1 | Optional |
| 12 | Select mode shapes | `bMODE` | Boolean | - | Optional |
| 13 | List of modes used | `aUSEMODE` | Array[Object] | - | Optional |
| (1) | Whether the mode is used | `bUSE` | Boolean | - | Optional |
| (2) | Mode shape factor | `MSFACTOR` | Number | - | Optional |
| 14 | Apply damping method | `bDAMP` | Boolean | false | Optional |
| 15 | Correct damping ratio | `bCDAMP` | Boolean | false | Optional |
| 16 | Damping method (1=Modal, 2=Mass&Stiff, 3=StrainEnergy) | `iMDTYPE` | Integer | - | Required (when bDAMP=true) |

**Modal damping additional parameters**

| Description | Key | Value Type |
|------|-----|------------|
| Damping ratio for all modes | `DALL` | Number |
| List of damping ratios by mode | `aDAMPING` | Array[Object] |
| - Mode number | `iMODE` | Integer |
| - Damping ratio | `DAMPING` | Number |

**Mass & Stiffness Proportional damping additional parameters**

| Description | Key | Value Type | Remarks |
|------|-----|------------|------|
| Damping type (1=direct specification, 2=calculated from modal damping) | `iCOEF` | Integer | Required |
| Mass proportional | `bMASSP` | Boolean | - |
| Stiffness proportional | `bSTIFFP` | Boolean | - |
| Mass proportional coefficient (iCOEF=1) | `MASSC` | Number | - |
| Stiffness proportional coefficient (iCOEF=1) | `STIFFC` | Number | - |
| Calculation method (1=frequency, 2=period) | `iCALC` | Integer | When iCOEF=2 |
| Mode 1 frequency/period | `FP1` | Number | When iCOEF=2 |
| Mode 2 frequency/period | `FP2` | Number | When iCOEF=2 |
| Mode 1 damping ratio | `DR1` | Number | When iCOEF=2 |
| Mode 2 damping ratio | `DR2` | Number | When iCOEF=2 |

**Accidental Eccentricity parameters** *(GEN NX only)*

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 24 | Apply accidental eccentricity | `bACCECC` | Boolean | false | Optional |
| 25 | Eccentricity data (true=automatic, false=user defined) | `bACCECC_AUTO` | Boolean | - | Required |
| 26 | Eccentricity ratio | `ACCECC_PERCENT` | Number | - | Required |
| 27 | Consider eccentricity below GL | `bACCECC_CONSIDER_GL` | Boolean | - | Required |
| 28 | Minimum accidental torsional moment limit | `bACCECC_MINIMUM_TORSION` | Boolean | - | Required |
| 29 | Eccentricity list | `aACCECC_ECCEN_LIST` | Array[Object] | - | Required |
| (1) | Story name | `STORY` | String | - | Required |
| (2) | Position in the Cross direction | `CROSS` | Number | - | Required |
| (3) | Position in the Along direction | `ALONG` | Number | - | Required |

> ✅ **Resolution confirmed 2026-09-06:** Previously (2026-08-25) the source Specifications table misspelled `ACCECC_PERTCENT` (typo) and duplicated Key No. 28 as `bACCECC_CONSIDER_GL`, the same as No. 27; since these fields have no example, they were corrected based on the JSON Schema. With the 2026-09-01 source update, **both have been corrected** (rechecked: `ACCECC_PERCENT` 2 times, `PERTCENT` 0 times, `bACCECC_MINIMUM_TORSION` 2 times). The table above was correct from the start, so no change (source [Response Spectrum Load Cases](https://support.midasuser.com/hc/en-us/articles/35963719599641)).
>
> ✅ **Official update confirmed 2026-09-28:** The eccentricity list Key in the source Specifications table was corrected from `"Along"` to `"ALONG"`, so the table and the schema now match. The table above remains valid.

**Non-dissipative element design parameters** *(GEN NX only)*

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 30 | Non-dissipative element design | `bNDP` | Boolean | false | Optional |
| (1) | Non-dissipative factor | `NDP` | Number | - | Required |

### 2-3. Request Body examples

**Basic (no damping)**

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

**With Modal damping**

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

**Mass & Stiffness Proportional damping (direct specification)**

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

**Mass & Stiffness Proportional damping (calculated from modal damping)**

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

### 2-4. Python example code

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
**Additional fields from the OM source — Response Spectrum Load Cases ([35963719599641](https://support.midasuser.com/hc/en-us/articles/35963719599641))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys found only in the Schema/request examples (may include typos in the source): `bAUTO`, `iAUTOTYPE`

<!-- /om-fields -->


---

## 3. /db/THGC – Time History Global Control<a id="db-thgc"></a>

Defines global control parameters for time history analysis.

> **CIVIL NX only** (not available in GEN NX)

### 3-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/THGC` | Get global control |
| `POST` | `{base_url}/db/THGC` | Create global control |
| `PUT` | `{base_url}/db/THGC` | Modify global control |
| `DELETE` | `{base_url}/db/THGC` | Delete global control |

### 3-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Geometric nonlinearity type (0=None, 1=Large Disp, 2=P-Delta) | `GNT` | Integer | - | Required |
| 2 | Initial load type (0=nonlinear static analysis, 1=import static/construction stage results) | `ILT` | Integer | 0 | Required |
| 3 | Initial load list | `aILL` | Array[Object] | Empty | Optional |
| (1) | Static Load Case Name WHEN Construction stage load case (LCT: 18) · "Dead Load" · "Summation" · "Tendon Primary" · "Tendon Secondary" · "Erection Load" + number (e.g., "Erection Load 1") | `SLC` | String | - | Required |
| (2) | Scale factor | `SF` | Real | - | Required |
| (3) | Load case type (1=Static, 18=Construction) | `LCT` | Integer | - | Required |
| 4 | Option for elements ignored in the NL initial load | `IEPI` | Boolean | true | Optional |
| 5 | Number of increment steps | `NSTEP` | Integer | 1 | Optional |
| 6 | Result output method (false=final step only, true=step increments) | `bROT` | Boolean | false | Optional |
| 7 | Output step increment | `SNIO` | Integer | 1 | Optional |
| 8 | Allow convergence failure | `bPCF` | Boolean | true | Required |
| 9 | Maximum number of substeps | `MAXNS` | Integer | 10 | Required |
| 10 | Maximum number of iterations | `MAXIT` | Integer | 10 | Required |
| 11 | Use displacement norm | `bDN` | Boolean | true | Optional |
| 12 | Use force norm | `bFN` | Boolean | false | Optional |
| 13 | Use energy norm | `bEN` | Boolean | false | Optional |
| 14 | Displacement norm value | `DN` | Real | 0.001 | Optional |
| 15 | Force norm value | `FN` | Real | 0 | Optional |
| 16 | Energy norm value | `EN` | Real | 0 | Optional |
| 17 | Use line search method | `bULSM` | Boolean | false | Optional |
| 18 | Line search start iteration | `ULSM` | Integer | 5 | Optional |
| 19 | Output time history energy results | `ENERGYRESULT` | Boolean | true | Optional |
| 20 | Viscous damper / oil damper results | `SDVI` | Boolean | true | Optional |
| 21 | Viscoelastic damper results | `SDVE` | Boolean | true | Optional |
| 22 | Steel damper results | `SDST` | Boolean | true | Optional |
| 23 | Hysteretic isolator results | `SDHY` | Boolean | true | Optional |
| 24 | Isolator results | `SDIS` | Boolean | true | Optional |
| 25 | Model yield status | `bMSSSTATUS` | Boolean | true | Optional |

### 3-3. Request Body example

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

### 3-4. Python example code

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

## 4. /db/THGC-M1 – Time History Global Control (Hyper-S)<a id="db-thgc-m1"></a>

Defines Hyper-S nonlinear time history global control.

> **CIVIL NX only** (not available in GEN NX)

### 4-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/THGC-M1` | Get |
| `PUT` | `{base_url}/db/THGC-M1` | Modify |
| `DELETE` | `{base_url}/db/THGC-M1` | Delete |

### 4-2. Parameters

**Main parameters**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Geometric nonlinearity type (0=None, 1=Large Disp, 2=P-Delta) | `GEO_NONL_TYPE` | Integer(enum) | - | Required |
| 2 | Initial load type (0=nonlinear static analysis, 0=import static/construction stage results) | `INIT_LOAD_TYPE` | Integer(enum) | - | Required |
| 3 | Initial load list | `INIT_LOAD_LIST` | Array[Object] | - | Optional |
| (1) | Static Load Case Name WHEN Construction stage load case (LC_TYPE: "CS") · "Dead Load" · "Summation" · "Tendon Primary" · "Tendon Secondary" · "Erection Load" + number (e.g., "Erection Load 1") | `LC_NAME` | String | - | Required |
| (2) | Scale factor | `SF` | Number | - | Required |
| (3) | Load Case Type · Static Load Case: "ST" · Construction Stage Load Case: "CS" | `LC_TYPE` | String | - | Required |
| 4 | Increment steps of the initial load case | `INCREMENT_STEP` | Object | - | Optional |
| 5 | Iteration parameters | `ITER_PARAM` | Object | - | Required |
| 6 | Ignore elements in the NL analysis initial load | `IGNORE_ELEM` | Boolean | false | Optional |
| 7 | Applied displacement basis (0=undeformed, 1=deformed) | `SEQ_LOAD_TYPE` | Integer(enum) | 1 | Optional |
| 8 | Inelastic hinge data option | `HINGE_OPT` | Object | - | Optional |

**INCREMENT_STEP sub-parameters**

| Description | Key | Value Type | Default | Required |
|------|-----|------------|---------|----------|
| Number of increment steps | `NSTEP` | Integer | 1 | Optional |
| Result output type (0=final step only, 1=step increments) | `OUT_TYPE` | Integer(enum) | 0 | Optional |
| Step increment (when OUT_TYPE=1) | `STEP_INC` | Integer | 1 | Required |

**ITER_PARAM sub-parameters**

| Description | Key | Value Type | Default | Required |
|------|-----|------------|---------|----------|
| Allow convergence failure | `PERMIT_FAIL` | Boolean | true | Optional |
| Maximum number of iterations | `MAX_ITER` | Integer | - | Required |
| Convergence criteria (NORM_CTRL) | `NORM_CTRL` | Object | - | Optional |
| - Displacement norm | `DISP` → `{OPT_USE, VALUE}` | Object | - | Optional |
| - Force norm | `FORCE` → `{OPT_USE, VALUE}` | Object | - | Optional |
| - Energy norm | `ENERGY` → `{OPT_USE, VALUE}` | Object | - | Optional |
| Stiffness update scheme (0=Custom, 1=FullNR, 2=InitStiff) | `STIFF_UPD_SCHEME` | Integer(enum) | 1 | Optional |
| Number of iterations before stiffness update (when STIFF_UPD_SCHEME=0) | `ITER_BEF_UPDATE` | Integer | 5 | Required |
| Maximum bisection level | `MAX_BISECT_LEVEL` | Integer | 5 | Optional |
| Smart bisection | `SMART_BISECT` | Boolean | false | Optional |
| Divergence threshold | `DIVERGENCE_THRESHOLD` | Number | 3 | Optional |
| Line search option (LINE_SEARCH) | `LINE_SEARCH` | Object | - | Optional |
| - Use line search | `OPT_USE` | Boolean | true | Required |
| - Line search option (0=automatic, 1=user defined) | `LINE_SEARCH_OPT` | Integer(enum) | 0 | Required |
| - Line search start iteration number | `START_ITER_NO` | Integer | 3 | Required |
| - Maximum line search iterations | `MAX_LINE_SEARCH_ITER` | Integer | 4 | Required |
| - Line search tolerance | `LINE_SEARCH_TOL` | Number | 0.5 | Required |

**HINGE_OPT sub-parameters**

| Description | Key | Value Type | Default | Required |
|------|-----|------------|---------|----------|
| Point Spring Support (0=apply nonlinear properties, 1=treat as linear) | `PSPRING_SUP` | Integer(enum) | 0 | Optional |
| Elastic Link (0=apply nonlinear properties, 1=treat as linear) | `EL` | Integer(enum) | 1 | Optional |

> ⚠️ Checked 2026-08-25: The previous document described `PSPRING_SUP` only as "P-spring support handling" and `EL` only as "element data", missing their actual meaning (both are 0/1 enums — whether nonlinear properties are applied) and defaults. Corrected based on the source [Time History Global Control (THGC-M1)](https://support.midasuser.com/hc/en-us/articles/56510942223513).
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `DISP` default (document `-`, official table `[object Object]`) — the default column of the official table displays an object value as `[object Object]`.
> - `FORCE` default (document `-`, official table `[object Object]`) — the default column of the official table displays an object value as `[object Object]`.
> - `ENERGY` default (document `-`, official table `[object Object]`) — the default column of the official table displays an object value as `[object Object]`.

### 4-3. Request Body example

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

### 4-4. Python example code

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

## 5. /db/THOO-M1 – Time History Output Option (Hyper-S)<a id="db-thoo-m1"></a>

Defines Hyper-S nonlinear time history output options.

> **CIVIL NX only** (not available in GEN NX)

### 5-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/THOO-M1` | Get |
| `PUT` | `{base_url}/db/THOO-M1` | Modify |
| `DELETE` | `{base_url}/db/THOO-M1` | Delete |

### 5-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Nonlinear analysis result output options | `OUT_OPT` | Object | - | Required |
| (1) | Inelastic hinge output option per step (0=all elements, 1=selected elements, 2=no output) | `HINGE_OUT` | Integer(enum) | - | Required |
| (2) | Use common setting (true=FIBER_OUT same as HINGE_OUT) | `COMMON_OPT` | Boolean | - | Required |
| (3) | Fiber section output option per step (0=all elements, 1=selected elements, 2=no output) | `FIBER_OUT` | Integer(enum) | - | Required (when COMMON_OPT=false) |
| 2 | Time history result options | `RESULT_SELECTION` | Object | - | Required |
| (1) | Output energy results | `ENERGY_RESULT` | Boolean | true | Optional |
| (2) | Viscous damper / oil damper results | `SDVI` | Boolean | true | Optional |
| (3) | Viscoelastic damper results | `SDVE` | Boolean | true | Optional |
| (4) | Steel damper results | `SDST` | Boolean | true | Optional |
| (5) | Hysteretic isolator results | `SDHY` | Boolean | true | Optional |
| (6) | Isolator results | `SDIS` | Boolean | true | Optional |

### 5-3. Request Body example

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

### 5-4. Python example code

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

## 6. /db/THIS – Time History Load Cases<a id="db-this"></a>

Defines time history load cases.  
Different additional parameters are required depending on the combination of `COMMON.iATYPE` (Linear/Nonlinear) × `COMMON.iAMETHOD` (Modal/Direct/Static).

### 6-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/THIS` | Get all |
| `GET` | `{base_url}/db/THIS/{id}` | Get by ID |
| `POST` | `{base_url}/db/THIS` | Create |
| `PUT` | `{base_url}/db/THIS` | Modify all |
| `PUT` | `{base_url}/db/THIS/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/THIS` | Delete all |
| `DELETE` | `{base_url}/db/THIS/{id}` | Delete by ID |

### 6-2. COMMON parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Common settings object | `COMMON` | Object | - | Required |
| (1) | Load case name | `NAME` | String | - | Required |
| (2) | Description | `DESC` | String | Blank | Optional |
| (3) | Analysis type (1=Linear, 2=Nonlinear) | `iATYPE` | Integer | - | Required |
| (4) | Analysis method (1=Modal, 2=Direct Integration, 3=Static) | `iAMETHOD` | Integer | - | Required |
| (5) | Time history type (1=Transient, 2=Periodic) | `iTHTYPE` | Integer | - | Required |

### 6-3. Linear + Modal (Transient / Periodic)

COMMON additional parameters:

| Description | Key | Value Type | Required |
|------|-----|------------|----------|
| End time | `ENDTIME` | Number | Required |
| Time increment | `INC` | Number | Required |
| Output step increment | `iOUT` | Integer | Required |
| Load application method (`"ORDER"`) | `INITMETHOD` | String | Required |
| Damping method (1=Modal, 2=M&S, 3=StrainEnergy) | `iMDTYPE` | Integer | Required |

**Sequential load parameters when the ORDER method is used**

| Description | Key | Value Type | Required |
|------|-----|------------|----------|
| Use subsequent load option | `bSUBSEQ` | Boolean | Optional |
| Subsequent load type (0=load case, 1=initial element force) | `SUBSEQ` | Integer | Optional |
| Load case type (`"ST"` / `"CS"` / `"TH"`) | `LCTYPE` | String | Optional |
| Load Case Name WHEN Construction stage load case (LCTYPE: "CS") · "Dead Load" · "Summation" · "Tendon Primary" · "Tendon Secondary" · "Erection Load" + number (e.g., "Erection Load 1") | `CASE` | String | Optional |

**Parameters when the INIT method is used**

| Description | Key | Value Type | Required |
|------|-----|------------|----------|
| Use initial load (0=used, 1=not used) | `INITLOAD` | Integer | Optional |
| Accumulate D/V/A results | `bDVA` | Boolean | Optional |
| Keep final step load | `bKEEP` | Boolean | Optional |

### 6-4. Linear + Direct Integration (Transient)

COMMON additional parameters: `ENDTIME`, `INC`, `iOUT`, `INITMETHOD`, `iMDTYPE`

Additional parameters:

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 2 | Newmark method type (1=Constant Accel, 2=Linear Accel, 3=User Input) | `iNMM` | Integer | - | Required |
| 3 | Gamma value (for User Input) | `GAMMA` | Number | 0.5 | Optional |
| 4 | Beta value (for User Input) | `BETA` | Number | 0.25 | Optional |

### 6-5. Nonlinear + Modal (Transient)

COMMON additional parameters: `ENDTIME`, `INC`, `iOUT`, `INITMETHOD`, `iMDTYPE`

Additional parameters: common fields of [6-8. Iteration control parameters](#iteration-control) below +

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 2 | Minimum step size | `MINSSS` | Number | - | Required |

### 6-6. Nonlinear + Direct Integration (Transient)

COMMON additional parameters: `ENDTIME`, `INC`, `iOUT`, `iGEOM`, `INITMETHOD`, `iMDTYPE`(1=Modal, 2=Mass & Stiffness Proportional, 3=Strain Energy Proportional, **4=Element Mass & Stiffness Proportional** — ⚠️ the 4th value was missing from the previous document)

Additional parameters:

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 2 | Newmark method type (1=Constant Accel, 2=Linear Accel, 3=User Input) | `iNMM` | Integer | - | Required |
| 3 | Gamma value | `GAMMA` | Number | 0.5 | Optional |
| 4 | Beta value | `BETA` | Number | 0.25 | Optional |
| 5 | Perform iteration | `bITER` | Boolean | true | Optional |
| 6 | Update damping matrix (Modal, Strain Energy: not used / M&S, Element M&S: used) | `DMUPDATE` | Boolean | false | Optional |

Additional parameters (common fields of [6-8. Iteration control parameters](#iteration-control) below +):

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| A | Allow convergence failure | `bCONV` | Boolean | true | Optional |
| B | Minimum step size | `MINSSS` | Number | - | Required |
| C | Use energy norm | `bEN` | Boolean | false | Optional |
| D | Energy norm value (when bEN=true) | `EN` | Number | 0.001 | Optional |

### 6-7. Nonlinear + Static

COMMON additional parameters: `ENDTIME`, `iISTEP` (increment steps), `iOUT`, `iGEOM`, `INITMETHOD`

Additional parameters:

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 2 | Output cumulative load increment history | `bCUMULATE` | Boolean | false | Optional |
| 3 | Perform iteration | `bITER` | Boolean | true | Optional |
| 4 | Increment method (0=load control, 1=displacement control) | `iINCCTRL` | Integer | 0 | Optional |

**Increment method (iINCCTRL) detailed parameters**

> ⚠️ Checked 2026-08-25: The previous document introduced only the `iINCCTRL` option and did not document the actual sub-fields of each method (load control/displacement control) at all.

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| Load Control (iINCCTRL=0) | | | | | |
| (1) | Scale Factor | `SCALE` | Number | 1 | Required |
| Displacement Control (iINCCTRL=1) | | | | | |
| (1) | Displacement Control Option (0=Global Control, 1=Master Node Control) | `iCTRL` | Integer | - | Required |
| (2) | Displacement (Global: maximum translational displacement / Master Node: maximum displacement) | `TINC` | Number | - | Required |
| (3) | Master Node No. (when iCTRL=1) | `MNODE` | Integer | - | Required |
| (4) | Master Direction (1=DX, 2=DY, 3=DZ, when iCTRL=1) | `MDIR` | Integer | - | Required |

Additional parameters (common fields of [6-8. Iteration control parameters](#iteration-control) below +):

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| A | Allow convergence failure | `bCONV` | Boolean | true | Optional |
| B | Maximum number of substeps | `iMSTEP` | Integer | - | Required |
| C | Use energy norm | `bEN` | Boolean | false | Optional |
| D | Energy norm value (when bEN=true) | `EN` | Number | 0.001 | Optional |

### 6-8. Iteration control parameters (common to Nonlinear)<a id="iteration-control"></a>

> ⚠️ Checked 2026-08-25: The common iteration control fields (`iMAXITER`–`dTOL`) applying to all 3 modes, Nonlinear + Modal/Direct Integration/Static, were completely absent from the previous document. Supplemented based on the "Iteration Control for Nonlinear Type" footnote in the source [Time History Load Cases](https://support.midasuser.com/hc/en-us/articles/35963903917593).

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Maximum number of iterations | `iMAXITER` | Integer | - | Required |
| 2 | Use displacement norm | `bDN` | Boolean | true | Optional |
| 3 | Displacement norm value (when bDN=true) | `DN` | Number | 0.001 | Optional |
| 4 | Use force norm | `bFN` | Boolean | false | Optional |
| 5 | Force norm value (when bFN=true) | `FN` | Number | 0.001 | Optional |
| 6 | Use line search method | `bULSM` | Boolean | false | Optional |
| 7 | Line search start iteration (when bULSM=true) | `ULSM` | Integer | 5 | Optional |
| 8 | Runge-Kutta method (0=Fehlberg, 1=Cash-Karp) | `iRKM` | Integer | 0 | Optional |
| 9 | Tolerance | `dTOL` | Number | 1e-08 | Optional |

In addition to this table, mode-specific fields are added: `MINSSS` for Modal (6-5), `bCONV`/`MINSSS`/`bEN`/`EN` for Direct Integration (6-6), and `bCONV`/`iMSTEP`/`bEN`/`EN` for Static (6-7).

### 6-9. Damping parameters

**Modal damping (iMDTYPE=1)**

| Description | Key | Value Type |
|------|-----|------------|
| Damping ratio for all modes | `DALL` | Number |
| List of damping ratio overrides by mode | `aDAMP` | Array[Object] |
| - Mode number | `iMODE` | Integer |
| - Damping ratio | `DAMPING` | Number |

> ⚠️ Checked 2026-08-25: The previous document wrongly gave the Key as `aMDAMPING` (the source schema and all Request examples use `aDAMP`).

**Mass & Stiffness Proportional damping (iMDTYPE=2)**

> ⚠️ Checked 2026-08-25: The sub-fields of this damping method were not documented at all in the previous document (§6 THIS) (only the same item in §2 SPLC was documented).

| No. | Description | Key | Value Type | Required |
|-----|------|-----|------------|----------|
| 1 | Coefficient calculation method (1=direct specification, 2=calculated from modal damping) | `iCOEF` | Integer | Required |
| iCOEF=1 (direct specification) | | | | |
| 2 | Use mass proportional | `bMASSP` | Boolean | Required |
| 3 | Mass proportional coefficient (when bMASSP=true) | `MASSC` | Number | Required |
| 4 | Use stiffness proportional | `bSTIFFP` | Boolean | Required |
| 5 | Stiffness proportional coefficient (when bSTIFFP=true) | `STIFFC` | Number | Required |
| iCOEF=2 (calculated from modal damping) | | | | |
| 2 | Calculation method (1=frequency, 2=period) | `iCALC` | Integer | Required |
| 3 | Mode 1 frequency/period | `FP1` | Number | Required |
| 4 | Mode 1 damping ratio | `DR1` | Number | Required |
| 5 | Mode 2 frequency/period | `FP2` | Number | Required |
| 6 | Mode 2 damping ratio | `DR2` | Number | Required |

### 6-10. Request Body examples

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

### 6-11. Python example code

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

## 7. /db/THIS-M1 – Time History Load Cases (Hyper-S)<a id="db-this-m1"></a>

Defines Hyper-S nonlinear time history load cases.  
Unlike the existing THIS, it uses a nested object structure (ANAL_CASE, DAMPING, NONL_CTRL_PARAM).

> **CIVIL NX only** (not available in GEN NX)

### 7-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/THIS-M1` | Get all |
| `GET` | `{base_url}/db/THIS-M1/{id}` | Get by ID |
| `POST` | `{base_url}/db/THIS-M1` | Create |
| `PUT` | `{base_url}/db/THIS-M1` | Modify all |
| `PUT` | `{base_url}/db/THIS-M1/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/THIS-M1` | Delete all |
| `DELETE` | `{base_url}/db/THIS-M1/{id}` | Delete by ID |

### 7-2. Parameters

**Common parameters**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Load case name | `NAME` | String | - | Required |
| 2 | Description | `DESC` | String | - | Optional |
| 3 | Analysis case options | `ANAL_CASE` | Object | - | Required |
| (1) | Analysis type (0=Linear, 1=Nonlinear) | `ANAL_TYPE` | Integer(enum) | - | Required |
| (2) | Analysis method (0=Modal, 1=Direct Integration, **2=Static**) | `ANAL_METHOD` | Integer(enum) | - | Required |
| (3) | Time history type (0=Transient, 1=Periodic) — Nonlinear+Direct Integration/Static rejects Periodic | `TH_TYPE` | Integer(enum) | - | Optional |
| 3-a | Geometric nonlinearity type (0=None, 1=P-Delta, 2=Large Displacements, when ANAL_TYPE=Nonlinear) | `GEOM_NL_TYPE` | Integer(enum) | 0 | Optional |
| 4 | End time | `ENDTIME` | Number | - | Required |
| 5 | Time increment | `TIME_INC` | Number | - | Required |
| 6 | Output step increment | `OUTPUT_STEP` | Integer | 1 | Required |
| 6-a | Number of increment steps (effectively required for Nonlinear+Static) | `INC_STEP` | Integer | 1 | **Required** |
| 7 | Initial load method (`"INIT"` / `"ORDER"`) | `INIT_METHOD` | String(enum) | - | Required |
| 8 | Use initial load (when INIT_METHOD=INIT) | `USE_INIT_LOAD` | Boolean | - | Required |
| 9 | Accumulate D/V/A results (when USE_INIT_LOAD=true) | `CUM_DVA` | Boolean | false | Required |
| 10 | Keep final step load | `KEEP_LOAD` | Boolean | false | Required |
| 11 | Subsequent load option (when INIT_METHOD=ORDER) | `SUBSEQ` | Object | - | Required |
| (1) | Use subsequent load | `OPT_USE` | Boolean | false | Optional |
| (2) | Subsequent load type (0=load case, 1=initial element force, 2=initial force for geometric stiffness) | `SUBSEQ_LOAD` | Integer(enum) | - | Required |
| (3) | Load case type (`"ST"` / `"CS"` / `"TH"`) | `LCTYPE` | String(enum) | - | Required |
| (4) | Load Case Name WHEN Construction stage load case (LCTYPE: "CS") · "Dead Load" · "Summation" · "Tendon Primary" · "Tendon Secondary" · "Erection Load" + number (e.g., "Erection Load 1") | `CASE` | String | - | Required |
| 12 | Keep final step acceleration | `KEEP_ACC` | Boolean | false | Optional |
| 13 | Damping settings | `DAMPING` | Object | - | Required |
| (1) | Damping method (0=Direct Modal, 1=M&S Proportional, 2=Strain Energy, 3=Element M&S — the Modal+Element(3) combination is rejected) | `DAMPING_METHOD` | Integer(enum) | - | Required |
| (2) | Damping ratio for all modes (when DAMPING_METHOD=0) | `ALL_DAMPING_RATIO` | Number | - | Required |
| (3) | List of damping ratio overrides by mode | `MODAL_DAMPING_RATIO` | Array[Object] | - | **Required** |
| - Mode number | `MODE_NO` | Integer | - | Required |
| - Damping ratio | `DAMPING` | Number | - | Required |
| 14 | Nonlinear control parameters (when ANAL_TYPE=1) | `NONL_CTRL_PARAM` | Object | - | **Required** |
| (1) | Perform iteration | `PERFORM_ITER` | Boolean | true | Optional |
| (2) | Iteration control parameters | `ITER_CTRL` | Object | - | Required |
| - Allow convergence failure | `PERMIT_FAIL` | Boolean | - | - |
| - Maximum number of iterations | `MAX_ITER` | Integer | - | - |
| - Convergence criteria (NORM_CTRL) | `NORM_CTRL` | Object | - | - |
| - Stiffness update scheme | `STIFF_UPD_SCHEME` | Integer | - | - |
| - Number of iterations before stiffness update (can be specified only when STIFF_UPD_SCHEME=0) | `ITER_BEF_UPDATE` | Integer | - | - |
| - Maximum bisection level | `MAX_BISECT_LEVEL` | Integer | - | - |
| - Smart bisection | `SMART_BISECT` | Boolean | - | - |
| - Divergence threshold | `DIVERGENCE_THRESHOLD` | Number | - | - |
| - Line search option (LINE_SEARCH) | `LINE_SEARCH` | Object | - | - |
| (3) | Update damping matrix (0/1/2, only when DAMPING_METHOD is M&S(1)/Element M&S(3)) | `DAMP_UPDATE` | Integer(enum) | 0 | Optional |

> ⚠️ Checked 2026-08-25: The previous document entirely omitted the following 3 items (based on the source [Time History Load Cases (THIS-M1)](https://support.midasuser.com/hc/en-us/articles/56538335819673)). The third ANAL_METHOD value (Static=2, although the server rejects the Linear+Static combination) was missing from the spec altogether; for `GEOM_NL_TYPE`, the schema description itself states that values are swapped on save ("Schema value 1↔DB value 2, Schema value 2↔DB value 1"), which is transcribed as in the source — recheck before actual integration. The detailed coefficient input structure for `DAMPING_METHOD=1` (M&S Proportional) was also completely absent.

**M&S Proportional damping detailed fields (DAMPING_METHOD=1)**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Coefficient calculation method (0=Direct Specification, 1=Calculate from Modal Damping) | `COEF_INPUT` | Integer(enum) | - | Required |
| COEF_INPUT=0 | | | | | |
| 2 | Use mass proportional (at least 1 of USE_MASS/USE_STIFF must be true) | `USE_MASS` | Boolean | - | Optional |
| 3 | Mass coefficient (Rm) | `MASS_VALUE` | Number | - | **Required** |
| 4 | Use stiffness proportional | `USE_STIFF` | Boolean | - | Optional |
| 5 | Stiffness coefficient (Rk) | `STIFF_VALUE` | Number | - | **Required** |
| COEF_INPUT=1 | | | | | |
| 2 | Calculation basis (0=Frequency, 1=Period) | `COEF_CALC` | Integer(enum) | - | Required |
| 3 | Mode 1 frequency (COEF_CALC=0) / period (COEF_CALC=1) | `FREQ1`/`PERIOD1` | Number | - | Required |
| 4 | Mode 1 damping ratio | `DR1` | Number | - | Required |
| 5 | Mode 2 frequency (FREQ1≠FREQ2)/period (PERIOD1≠PERIOD2) | `FREQ2`/`PERIOD2` | Number | - | Required |
| 6 | Mode 2 damping ratio | `DR2` | Number | - | Required |

**Increment control (ANAL_METHOD=2 Static only, `INC_CTRL`)**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Increment method (0=Load Control, 1=Displacement Control) | `INC_METHOD` | Integer(enum) | - | Required |
| INC_METHOD=0 | | | | | |
| 2 | Scale Factor | `SF` | Number | 1 | **Required** |
| INC_METHOD=1 (`DISP_CTRL` object) | | | | | |
| 2 | Control option (0=Global, 1=Master Node Control) | `CTRL_OPT` | Integer(enum) | - | Required |
| 3 | Maximum translational displacement (Global only) | `MAX_TRANS_DISP` | Number | - | **Required** |
| 4 | Master Node No. (Master Node Control only) | `MASTER_NODE` | Integer | - | **Required** |
| 5 | Master Direction (0/1/2, Master Node Control only) | `MASTER_DIR` | Integer(enum) | - | **Required** |
| 6 | Maximum displacement (Master Node Control only) | `MAX_DISP` | Number | - | **Required** |

**Time integration method (ANAL_METHOD=1 Direct Integration only, `TIME_PARAM`)**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Integration method (0=Newmark, 1=HHT) | `METHOD` | Integer(enum) | - | Required |
| 2 | Newmark method type (METHOD=0) 0=Constant/1=Linear Accel./2=User Input | `NEWMARK_METHOD` | Integer(enum) | - | **Required** |
| 3 | Gamma (when NEWMARK_METHOD=2) | `GAMMA` | Number | 0.5 | **Required** |
| 4 | Beta (when NEWMARK_METHOD=2) | `BETA` | Number | 0.25 | **Required** |

**Nonlinear boundary element analysis (`BOUNDARY_NL_ANAL`)**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Integration scheme (0=Fehlberg, 1=Cash-Karp, 2=Dormand-Prince) | `METHOD` | Integer(enum) | 0 | Optional |
| 2 | Tolerance | `TOL` | Number | 1e-08 | Optional |

### 7-3. Request Body examples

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

### 7-4. Python example code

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
**Additional fields from the OM source — Time History Load Cases ([56538335819673](https://support.midasuser.com/hc/en-us/articles/56538335819673))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

| No. | Description | Key | Value Type | Default | Required |
| --- | --- | --- | --- | --- | --- |
| b | [When DISP.OPT_USE = true] Force Norm | `"FORCE"` | object | - | Optional |
| c | [When FORCE.OPT_USE = true] Energy Norm | `"ENERGY"` | object | - | Optional |

<!-- /om-fields -->


---

## 8. /db/THFC – Time History Functions<a id="db-thfc"></a>

> ⚠️ Checked against the official table and the English and Korean source; the following notation is kept.
> - `aFUNCDATA` type (document `Array[Object]`, official table `Object`) — `type: array` is stated for `THFC.aFUNCDATA` in the JSON Schema of official article 35964507702937.

Defines time history functions (time-value pairs or sinusoidal functions).

### 8-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/THFC` | Get all |
| `GET` | `{base_url}/db/THFC/{id}` | Get by ID |
| `POST` | `{base_url}/db/THFC` | Create |
| `PUT` | `{base_url}/db/THFC` | Modify all |
| `PUT` | `{base_url}/db/THFC/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/THFC` | Delete all |
| `DELETE` | `{base_url}/db/THFC/{id}` | Delete by ID |

### 8-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Function name | `NAME` | String | - | Required |
| 2 | Description | `DESC` | String | Blank | Optional |
| 3 | Data type (1=normalized acceleration, 2=acceleration, 3=force, 4=moment, 5=Normal) | `iTYPE` | Integer | - | Required |
| 4 | Gravitational acceleration | `GRAV` | Number | - | Required |
| 5 | Function type (1=Time Function, 2=Sinusoidal) | `FUNCTYPE` | Integer | - | Required |

**Time Function (FUNCTYPE=1) additional parameters**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 6 | Scale method (0=Scale Factor, 1=Max Value) | `iMETHOD` | Integer | - | Required |
| 7a | Scale factor (when iMETHOD=0) | `SCALE` | Number | - | Required |
| 7b | Maximum value (when iMETHOD=1) | `MAXVALUE` | Number | 0 | Optional |
| 8 | Time-value data list | `aFUNCDATA` | Array[Object] | - | Required |
| (1) | Time | `TIME` | Number | - | Required |
| (2) | Value | `VALUE` | Number | - | Required |

**Sinusoidal (FUNCTYPE=2) additional parameters**

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 6 | Constant A | `CONS_A` | Number | - | Required |
| 7 | Constant C | `CONS_C` | Number | - | Required |
| 8 | Frequency | `FREQUENCY` | Number | - | Required |
| 9 | Damping coefficient | `DAMP_FACTOR` | Number | - | Required |
| 10 | Phase angle | `PHASE_ANGLE` | Number | - | Required |

### 8-3. Request Body examples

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

### 8-4. Python example code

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

## 9. /db/THGA – Ground Acceleration<a id="db-thga"></a>

Defines ground accelerations applied to time history load cases.

### 9-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/THGA` | Get all |
| `GET` | `{base_url}/db/THGA/{id}` | Get by ID |
| `POST` | `{base_url}/db/THGA` | Create |
| `PUT` | `{base_url}/db/THGA` | Modify all |
| `PUT` | `{base_url}/db/THGA/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/THGA` | Delete all |
| `DELETE` | `{base_url}/db/THGA/{id}` | Delete by ID |

### 9-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Time history load case name | `NAME` | String | - | Required |
| 2 | Horizontal ground acceleration angle | `ANGLE` | Number | 0 | Optional |
| 3 | X-direction function name | `FUNCX` | String | - | Required |
| 4 | X-direction scale factor | `SCALEX` | Number | - | Required |
| 5 | X-direction arrival time | `ATIMEX` | Number | 0 | Optional |
| 6 | Y-direction function name | `FUNCY` | String | - | Required |
| 7 | Y-direction scale factor | `SCALEY` | Number | - | Required |
| 8 | Y-direction arrival time | `ATIMEY` | Number | 0 | Optional |
| 9 | Z-direction function name | `FUNCZ` | String | - | Required |
| 10 | Z-direction scale factor | `SCALEZ` | Number | - | Required |
| 11 | Z-direction arrival time | `ATIMEZ` | Number | 0 | Optional |

### 9-3. Request Body example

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

### 9-4. Python example code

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

## 10. /db/THNL – Dynamic Nodal Loads<a id="db-thnl"></a>

Defines dynamic nodal loads applied to time history load cases.

> **Caution**: Only Force or Moment type time history functions can be used for `FUNC_NAME`.

### 10-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/THNL` | Get all |
| `GET` | `{base_url}/db/THNL/{id}` | Get by ID |
| `POST` | `{base_url}/db/THNL` | Create |
| `PUT` | `{base_url}/db/THNL` | Modify all |
| `PUT` | `{base_url}/db/THNL/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/THNL` | Delete all |
| `DELETE` | `{base_url}/db/THNL/{id}` | Delete by ID |

### 10-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Dynamic nodal load list | `ITEMS` | Array[Object] | - | Required |
| (1) | Sequence number | `ID` | Integer | 0 | Optional |
| (2) | Time history load case name | `THLCNAME` | String | - | Required |
| (3) | Time history function name (Force/Moment type only) | `FUNC_NAME` | String | - | Required |
| (4) | Direction (`"X"` / `"Y"` / `"Z"`) | `DIR` | String | - | Required |
| (5) | Arrival time | `ARRIVAL_TIME` | Number | - | Required |
| (6) | Scale factor | `SCALE_FACTOR` | Number | - | Required |

### 10-3. Request Body example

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

### 10-4. Python example code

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

## 11. /db/THSL – Time Varying Static Loads<a id="db-thsl"></a>

Defines time varying static loads applied to time history load cases.

> **Caution**: Only Normal type time history functions can be used for `THIS_FUNCNAME`.

### 11-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/THSL` | Get all |
| `GET` | `{base_url}/db/THSL/{id}` | Get by ID |
| `POST` | `{base_url}/db/THSL` | Create |
| `PUT` | `{base_url}/db/THSL` | Modify all |
| `PUT` | `{base_url}/db/THSL/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/THSL` | Delete all |
| `DELETE` | `{base_url}/db/THSL/{id}` | Delete by ID |

### 11-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Time history load case name | `THIS_LCNAME` | String | - | Required |
| 2 | Static load case name | `SLOAD` | String | - | Required |
| 3 | Time history function name (Normal type only) | `THIS_FUNCNAME` | String | - | Required |
| 4 | Arrival time | `ATIME` | Number | 0 | Optional |
| 5 | Scale factor | `SCALE` | Number | - | Required |

### 11-3. Request Body example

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

### 11-4. Python example code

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

## 12. /db/THMS – Multiple Support Excitation<a id="db-thms"></a>

Defines multiple support excitation.

> **Caution**: Only Normalized Acceleration or Acceleration type time history functions can be used for `FUNCX` / `FUNCY` / `FUNCZ`.

### 12-1. HTTP methods and URL

| Method | URL | Description |
|--------|-----|------|
| `GET` | `{base_url}/db/THMS` | Get all |
| `GET` | `{base_url}/db/THMS/{id}` | Get by ID |
| `POST` | `{base_url}/db/THMS` | Create |
| `PUT` | `{base_url}/db/THMS` | Modify all |
| `PUT` | `{base_url}/db/THMS/{id}` | Modify by ID |
| `DELETE` | `{base_url}/db/THMS` | Delete all |
| `DELETE` | `{base_url}/db/THMS/{id}` | Delete by ID |

### 12-2. Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|------------|---------|----------|
| 1 | Multiple support excitation list | `ITEMS` | Array[Object] | - | Required |
| (1) | Sequence number | `ID` | Integer | 0 | Optional |
| (2) | Time history load case name | `LCNAME` | String | - | Required |
| (3) | Horizontal ground acceleration angle | `ANGLE` | Number | 0 | Optional |
| (4) | X-direction function name (NormAccel/Acceleration type only) | `FUNCX` | String | - | Required |
| (5) | X-direction scale factor | `SCALEX` | Number | - | Required |
| (6) | X-direction arrival time | `ATIMEX` | Number | 0 | Optional |
| (7) | Y-direction function name | `FUNCY` | String | - | Optional |
| (8) | Y-direction scale factor | `SCALEY` | Number | - | Optional |
| (9) | Y-direction arrival time | `ATIMEY` | Number | 0 | Optional |
| (10) | Z-direction function name | `FUNCZ` | String | - | Optional |
| (11) | Z-direction scale factor | `SCALEZ` | Number | - | Optional |
| (12) | Z-direction arrival time | `ATIMEZ` | Number | 0 | Optional |

### 12-3. Request Body example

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

### 12-4. Python example code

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

## End-to-End workflow example<a id="workflow-example"></a>

An example showing the typical setup sequence for response spectrum analysis and time history analysis.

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

*Next part: [109_DB_Construction_Stage.md](109_DB_Construction_Stage.md)*
