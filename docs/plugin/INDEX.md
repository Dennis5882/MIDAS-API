# MIDAS Plug-in Manual Index

> **출처:** [Plug-in Online Manual](https://support.midasuser.com/hc/en-us/articles/35639730101529-Plug-in-Online-Manual) ·
> Zendesk 섹션 [Plug-in](https://support.midasuser.com/hc/en-us/sections/35681419399961-Plug-in)
> (`section_id = 35681419399961`)
> **최초 생성:** 2026-08-04
> **대상 제품:** MIDAS Civil NX · MIDAS Gen NX

---

## 이 폴더는 무엇인가

`docs/manual/`이 MIDAS NX Open API의 **JSON 스키마 레퍼런스**(Zendesk "JSON Manual" 섹션,
`section_id = 30087500371097`)를 다루는 것과 별개로, 이 폴더는 **MIDAS Plug-in** — MIDAS API와
Python을 결합해 만든, GUI에 내장된 완성형 자동화 도구 — 를 다룬다.

Plug-in도 내부적으로 MIDAS API를 호출한다는 점에서 "API를 활용한 접근"이라는 큰 틀은 JSON
Manual과 같지만, 문서 성격은 다르다:

| | `docs/manual/` (JSON Manual) | `docs/plugin/` (이 폴더) |
| --- | --- | --- |
| 대상 독자 | REST API를 직접 호출하는 개발자 | GUI에서 완성된 도구를 쓰는 엔지니어(+직접 Plug-in을 만들려는 개발자) |
| 원문 성격 | 엔드포인트별 Key/Value 스키마 표 | 스크린샷 기반 GUI 사용법 워크스루 |
| 문서 단위 | 챕터(엔드포인트 그룹) | 개별 Plug-in 툴 1개 = 파일 1개 |
| Zendesk 섹션 | JSON Manual (874개 아티클, 2026-12-12 기준) | Plug-in (Introduction 4건 + Plug-in Item 85건) |

**따라서 `docs/manual`의 "TABLE_TYPE 표 → Response HEAD → Request/Response JSON → Python 예제"
관례를 그대로 적용하지 않는다.** 대신 [아래 템플릿](#toolsmd-개별-문서-템플릿)을 따른다.

---

## 진행 상태

이 INDEX.md는 카탈로그이자 작업 트래커다. "상태" 컬럼이 ⬜(미작성)인 항목은 아직 개별 문서가
없다 — 원문 링크만 확인된 상태다. 필요할 때(사용자 요청 시) 해당 원문을 다시 스크래핑해
`tools/*.md` 템플릿에 맞춰 채우고, 이 표의 상태를 ✅로 갱신한다. 규모가 크면 CLAUDE.md의
리서치/편집 분리 서브에이전트 패턴을 그대로 재사용한다. **(ko 전용)** 표시는 한국어
로케일에만 존재하고 `/en-us/` 경로로는 404가 나는 아티클이다 — 삭제된 것이 아니므로 정상
점검 대상이며, `common.py`의 `fetch_articles_by_ids()`가 로케일 접두사 없는 엔드포인트를
쓰기 때문에 그대로 추적된다. 현재 폐기된 항목은 없다.

- Guide: 4/4 작성 완료
- Plug-in Item: 85건 등재(작성 완료 63 + 미작성 22, **폐기됨 0**). 연혁: 원문 53건 중 "Image
  Capture Generator"는 "Easy Capture Generator"와 동일 URL의 별칭이라 1건으로 병합 +
  2026-08-06 신규 발견 4건 + 2026-08-15 신규 발견 2건 + 2026-08-24 신규 발견 5건 +
  2026-08-30 신규 발견 2건("Point to Patch Convertor"·"Model Report Builder") +
  2026-09-15 신규 발견 2건 + 2026-09-24 신규 발견 3건("Beam to Plate"·"Construction Stage
  Wizard"·"Construction Stage Reporter"). 2026-08-30에 폐기로 전환했던 2건("Floor Load Table
  Generator"·"Easy Result Table")은 **2026-09-24에 오판으로 확인돼 ko 전용으로 복원**했다
  (아래 정정 주석 참고). "Response Spectrum Generator"도 랜딩 페이지에 지역
  코드별 별칭("[Peru E.030:2026]", "[SNZ TS 1170.5:2025]")으로 두 번 더 나열되나 동일
  아티클이라 건수에 포함하지 않음 — 해당 코드들은
  [Response_Spectrum_Generator.md](tools/Response_Spectrum_Generator.md)의 "적용 기준"에
  이미 반영돼 있음) + 2026-10-11 신규 발견 1건("Stress Profile Generator") + 2026-11-16 신규 발견 2건("Ground Snow Load Map"·"Basic Wind Speed Map", 둘 다 ko 전용) + 2026-12-02 신규 발견 2건("Section Designer for MIDAS CIVIL NX", "Wind Exposure"(ko 전용)) + 2026-12-08 신규 발견 1건("Assign Floor Loads(v2)") + 2026-12-11 신규 발견 2건("Cracked Section Stiffness"(en-us 전용), "Flood Elevation Map"(ko 전용)) + 2026-12-17 신규 발견 7건(TH 4건(en-us 전용), [SPE] 3건(ko 전용))

---

## Guide — 개념·개발 가이드 (4건)

| No. | 이름 | 파일 | 상태 | 원문 링크 |
| --- | --- | --- | --- | --- |
| 1 | Introduction to MIDAS Plug-in | [guide/01_Introduction.md](guide/01_Introduction.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35693347852569-Introduction-to-MIDAS-Plug-in) |
| 2 | How to use MIDAS Plug-ins | [guide/02_How_to_Use.md](guide/02_How_to_Use.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35694950947353-How-to-use-MIDAS-Plug-ins) |
| 3 | Guiding for writing Python Code (Planning/Development Collaboration) | [guide/03_Python_Coding_Guide.md](guide/03_Python_Coding_Guide.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/ko/articles/44321576105497-Guiding-for-writing-Python-Code-Planning-Development-Collaboration) |
| 4 | A Guide to Creating Plug-in for Developers | [guide/04_Developer_Guide.md](guide/04_Developer_Guide.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/ko/articles/44321750649369-A-Guide-to-Creating-Plug-in-for-Developers) |

---

## Plug-in Item — 개별 툴 (85건)

원문 페이지는 하위 카테고리 없이 알파벳순 flat 목록이라, 이 표도 원문 순서를 그대로 따른다.
파일명은 번호를 매기지 않고 툴 이름을 슬러그화한 것 — 신규 Plug-in이 추가돼도 기존 파일 재번호가
필요 없다.

| No. | 이름 | 파일 | 상태 | 원문 링크 |
| --- | --- | --- | --- | --- |
| 1 | 6x6 General Spring for Pile Foundation (KR) | [tools/6x6_General_Spring_for_Pile_Foundation_KR.md](tools/6x6_General_Spring_for_Pile_Foundation_KR.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35651992652441-Pile-Spring) |
| 2 | Alignment Editor | [tools/Alignment_Editor.md](tools/Alignment_Editor.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/60307252076441-Alignment-Editor) |
| 3 | Alignment Local Axis for Element | [tools/Alignment_Local_Axis_for_Element.md](tools/Alignment_Local_Axis_for_Element.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35679369131289-Alignment-Local-Axis-for-Element) |
| 4 | Alignment Generator | [tools/Alignment_Generator.md](tools/Alignment_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/40709970824729-Alignment-Generator) |
| 5 | Artificial Earthquake Generator | [tools/Artificial_Earthquake_Generator.md](tools/Artificial_Earthquake_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35656036758937-Artificial-Earthquake-Generator) |
| 6 | Artificial Earthquake Correlation Checker | [tools/Artificial_Earthquake_Correlation_Checker.md](tools/Artificial_Earthquake_Correlation_Checker.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35650468767385-Artificial-Earthquake-Correlation-Checker) |
| 7 | [AS/NZS 1170.2:2021] Building Wind Loads Generator | [tools/AS_NZS_1170_22021_Building_Wind_Loads_Generator.md](tools/AS_NZS_1170_22021_Building_Wind_Loads_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/46935970426905--AS-1170-2-2021-Building-Wind-Loads-Generator) |
| 8 | [AS 1170.4:2024] Static Seismic Loads Generator | [tools/AS_1170_42024_Static_Seismic_Loads_Generator.md](tools/AS_1170_42024_Static_Seismic_Loads_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/46857988729753--AS-1170-4-2024-Static-Seismic-Loads-Generator) |
| 9 | Assign Floor Loads | [tools/Assign_Floor_Loads.md](tools/Assign_Floor_Loads.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/52564358801049-Assign-Floor-Loads) |
| 10 | Auto Saver | [tools/Auto_Saver.md](tools/Auto_Saver.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35661003551385-Auto-Saver) |
| 11 | Breakdown Load Combination | [tools/Breakdown_Load_Combination.md](tools/Breakdown_Load_Combination.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35845551989401-Breakdown-Load-Combination) |
| 12 | Concrete Material Set EN1992-1-1 | [tools/Concrete_Material_Set_EN1992_1_1.md](tools/Concrete_Material_Set_EN1992_1_1.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/45536334603161-Concrete-Material-Set-EN1992-1-1) |
| 13 | Concurrent Force Calculator | [tools/Concurrent_Force_Calculator.md](tools/Concurrent_Force_Calculator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/60341711486361-Concurrent-Force-Calculator) |
| 14 | Convert Load Combination into SDS Format | [tools/Convert_Load_Combination_into_SDS_Format.md](tools/Convert_Load_Combination_into_SDS_Format.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/45496104876313-Convert-Load-Combinations-into-SDS-Format) |
| 15 | Customized Load Combination | [tools/Customized_Load_Combination.md](tools/Customized_Load_Combination.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/41509743351193-Customized-Load-Combination) |
| 16 | CS Report Generator | [tools/CS_Report_Generator.md](tools/CS_Report_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/56841756166681-CS-Report-Generator) |
| 17 | Dynamic Analysis of Rail Bridge | [tools/Dynamic_Analysis_of_Rail_Bridge.md](tools/Dynamic_Analysis_of_Rail_Bridge.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/60340982021529-Dynamic-Analysis-of-Rail-Bridge) |
| 18 | Easy Capture Generator[^1] | [tools/Easy_Capture_Generator.md](tools/Easy_Capture_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35639906272025-Easy-Capture-Generator) |
| 19 | Easy Load Combinations | [tools/Easy_Load_Combinations.md](tools/Easy_Load_Combinations.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/45543036560921-Easy-Load-Combinations) |
| 20 | Element Information | [tools/Element_Information.md](tools/Element_Information.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35649982873625-Element-Information) |
| 21 | [Eurocode] Fatigue Analysis for Composite Girder Bridge | [tools/Eurocode_Fatigue_Analysis_for_Composite_Girder_Bridge.md](tools/Eurocode_Fatigue_Analysis_for_Composite_Girder_Bridge.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/49393118303897-Road-bridge-Concrete-Fatigue-for-Composite-Section) |
| 22 | Flared Pier | [tools/Flared_Pier.md](tools/Flared_Pier.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/45352026157593-Flared-Pier) |
| 23 | Floor Transition | [tools/Floor_Transition.md](tools/Floor_Transition.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35681919947673-Floor-Transition) |
| 24 | GEN NX to Staad Converter | [tools/GEN_NX_to_Staad_Converter.md](tools/GEN_NX_to_Staad_Converter.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/56728677543321-GEN-NX-to-Staad-Converter) |
| 25 | Group Pile | [tools/Group_Pile.md](tools/Group_Pile.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/45354275911321-Group-Pile) |
| 26 | Inertial Forces Controller | [tools/Inertial_Forces_Controller.md](tools/Inertial_Forces_Controller.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/40706127836953-Inertial-Forces-Controller) |
| 27 | Iterative Response Spectrum | [tools/Iterative_Response_Spectrum.md](tools/Iterative_Response_Spectrum.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/50959239482393-Iterative-Response-Spectrum) |
| 28 | Line to Plate Converter | [tools/Line_to_Plate_Converter.md](tools/Line_to_Plate_Converter.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/60469083421593-Line-To-Plate-Converter) |
| 29 | Load Effect for Load Combination | [tools/Load_Effect_for_Load_Combination.md](tools/Load_Effect_for_Load_Combination.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35649669387289-Load-Effect-for-Load-Combination) |
| 30 | Local Axis | [tools/Local_Axis.md](tools/Local_Axis.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/45537498601881-Local-Axis) |
| 31 | Mirror Tapered Section | [tools/Mirror_Tapered_Section.md](tools/Mirror_Tapered_Section.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35651585867801-Mirror-Tapered-Section) |
| 32 | [MS 1553:2002] Building Wind Loads Generator | [tools/MS_15532002_Building_Wind_Loads_Generator.md](tools/MS_15532002_Building_Wind_Loads_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/47130265330841--MS-1553-2002-Building-Wind-Loads-Generator) |
| 33 | Nastran Importer | [tools/Nastran_Importer.md](tools/Nastran_Importer.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/45548001795865-Nastran-Importer) |
| 34 | Node Controller | [tools/Node_Controller.md](tools/Node_Controller.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35654598923161-Node-Controller) |
| 35 | P-Y Curve Generator | [tools/P_Y_Curve_Generator.md](tools/P_Y_Curve_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/52596776672537-P-Y-Curve-Generator) |
| 36 | Rebar Auto Generator | [tools/Rebar_Auto_Generator.md](tools/Rebar_Auto_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/60470400396953-Rebar-Auto-Generator) |
| 37 | Rebar Spacing Converter | [tools/Rebar_Spacing_Converter.md](tools/Rebar_Spacing_Converter.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35649267067545-Rebar-Spacing-Converter) |
| 38 | Response Spectrum Generator | [tools/Response_Spectrum_Generator.md](tools/Response_Spectrum_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/45716286965273-Response-Spectrum-Generator) |
| 39 | Rigid Link Generator | [tools/Rigid_Link_Generator.md](tools/Rigid_Link_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35651417232025-Rigid-Link-Generator) |
| 40 | Seismic Hazard Map | [tools/Seismic_Hazard_Map.md](tools/Seismic_Hazard_Map.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35658068066841-Seismic-Hazard-Map) |
| 41 | Series Load | [tools/Series_Load.md](tools/Series_Load.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/45545604010521-Series-Load) |
| 42 | SPACE GASS Converter | [tools/SPACE_GASS_Converter.md](tools/SPACE_GASS_Converter.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35824220762521-SPACE-GASS-Converter) |
| 43 | Stiffness Auto Tuner | [tools/Stiffness_Auto_Tuner.md](tools/Stiffness_Auto_Tuner.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/58178248491161-Stiffness-Auto-Tuner) |
| 44 | Substructure Generator | [tools/Substructure_Generator.md](tools/Substructure_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/60317101122329-Substructure-Generator) |
| 45 | [TAIWAN2014] Building Wind Loads Generator | [tools/TAIWAN2014_Building_Wind_Loads_Generator.md](tools/TAIWAN2014_Building_Wind_Loads_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/52808991968665--TAIWAN2014-Building-Wind-Loads-Generator) |
| 46 | Temperature Gradient Stress Generator | [tools/Temperature_Gradient_Stress_Generator.md](tools/Temperature_Gradient_Stress_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/40708129121817-Temperature-Gradient-Stress-Generator) |
| 47 | Temperature Load Calculator for Bridges (HK) | [tools/Temperature_Load_Calculator_for_Bridges_HK.md](tools/Temperature_Load_Calculator_for_Bridges_HK.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/40663607747737-Temperature-Load-Calculator-for-bridges-HK) |
| 48 | Tendon Profile | [tools/Tendon_Profile.md](tools/Tendon_Profile.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/45306728128921-Tendon-Profile) |
| 49 | Traffic Lane Generator | [tools/Traffic_Lane_Generator.md](tools/Traffic_Lane_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/60315550956825-Traffic-Lane-Generator) |
| 50 | Thailand DPT Code Auto Searching | [tools/Thailand_DPT_Code_Auto_Searching.md](tools/Thailand_DPT_Code_Auto_Searching.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/52715682940313-Thailand-DPT-Code-Auto-Searching) |
| 51 | Tunnel Lining Generator | [tools/Tunnel_Lining_Generator.md](tools/Tunnel_Lining_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/35655721814937-Tunnel-Lining-Model) |
| 52 | Wind Load Calculator for Bridges (HK) | [tools/Wind_Load_Calculator_for_Bridges_HK.md](tools/Wind_Load_Calculator_for_Bridges_HK.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/en-us/articles/40645303004697-Wind-Load-Calculator-for-bridges-HK) |
| 53 | Floor Load Table Generator | [tools/Floor_Load_Table_Generator.md](tools/Floor_Load_Table_Generator.md) | ✅ 작성 완료 (ko 전용) | [원문](https://support.midasuser.com/hc/ko/articles/49475987573657-Floor-Load-Table-Generator) |
| 54 | Easy Result Table | [tools/Easy_Result_Table.md](tools/Easy_Result_Table.md) | ✅ 작성 완료 (ko 전용) | [원문](https://support.midasuser.com/hc/ko/articles/49504449511705-Easy-Result-Table) |
| 55 | Bulk Tabular Result Exporter | [tools/Bulk_Tabular_Result_Exporter.md](tools/Bulk_Tabular_Result_Exporter.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/ko/articles/60848073556633-Bulk-Tabular-Result-Exporter) |
| 56 | Skew Grillage Geometry Generator | [tools/Skew_Grillage_Geometry_Generator.md](tools/Skew_Grillage_Geometry_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/ko/articles/60848423734169-Skew-Grillage-Geometry-Generator) |
| 57 | CS454 Load Assessment Combinations | [tools/CS454_Load_Assessment_Combinations.md](tools/CS454_Load_Assessment_Combinations.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/ko/articles/60997850893209-CS454-Load-Assessment-Combinations) |
| 58 | CS454 Moving Load Generator | [tools/CS454_Moving_Load_Generator.md](tools/CS454_Moving_Load_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/ko/articles/60998764028185-CS454-Moving-Load-Generator) |
| 59 | CS454 Auto Lane Generator | [tools/CS454_Auto_Lane_Generator.md](tools/CS454_Auto_Lane_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/ko/articles/61259225090329-CS454-Auto-Lane-Generator) |
| 60 | Eurocode Auto Lane Generator | [tools/Eurocode_Auto_Lane_Generator.md](tools/Eurocode_Auto_Lane_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/ko/articles/61259174909849-Eurocode-Auto-Lane-Generator) |
| 61 | Eurocode Load Combinations Plugin | [tools/Eurocode_Load_Combinations_Plugin.md](tools/Eurocode_Load_Combinations_Plugin.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/ko/articles/61259382041369-Eurocode-Load-Combinations) |
| 62 | Eurocode Moving Load Case Generator | [tools/Eurocode_Moving_Load_Case_Generator.md](tools/Eurocode_Moving_Load_Case_Generator.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/ko/articles/61259043302041-Eurocode-Moving-Load-Case-Generator) |
| 63 | Load Combination Contribution Analyzer | [tools/Load_Combination_Contribution_Analyzer.md](tools/Load_Combination_Contribution_Analyzer.md) | ✅ 작성 완료 | [원문](https://support.midasuser.com/hc/ko/articles/61258768334233-Load-Combination-Contribution-Analyzer) |
| 64 | Point to Patch Convertor | — | ⬜ 미작성 | [원문](https://support.midasuser.com/hc/en-us/articles/61486703401753-Point-to-Patch-Convertor) |
| 65 | Model Report Builder | — | ⬜ 미작성 | [원문](https://support.midasuser.com/hc/en-us/articles/61655350763289-Model-Report-Builder) |
| 66 | RC Slab and Shell Assessment | — | ⬜ 미작성 | [원문](https://support.midasuser.com/hc/en-us/articles/61971621469849-RC-Slab-and-Shell-Assessment) |
| 67 | Concurrent Force Reporter | — | ⬜ 미작성 | [원문](https://support.midasuser.com/hc/en-us/articles/62123537156889-Concurrent-Force-Reporter) |
| 68 | Beam to Plate | — | ⬜ 미작성 | [원문](https://support.midasuser.com/hc/en-us/articles/62470497136665-Beam-to-Plate) |
| 69 | Construction Stage Wizard | — | ⬜ 미작성 | [원문](https://support.midasuser.com/hc/en-us/articles/62470891196825-Construction-stage-wizard) |
| 70 | Construction Stage Reporter | — | ⬜ 미작성 | [원문](https://support.midasuser.com/hc/en-us/articles/62471186426649-Construction-stage-reporter) |
| 71 | Stress Profile Generator | — | ⬜ 미작성 | [원문](https://support.midasuser.com/hc/en-us/articles/62950495480217-Stress-Profile-Generator) |
| 72 | Ground Snow Load Map | — | ⬜ 미작성 (ko 전용) | [원문](https://support.midasuser.com/hc/ko/articles/63531591309465-Ground-Snow-Load-Map) |
| 73 | Basic Wind Speed Map | — | ⬜ 미작성 (ko 전용) | [원문](https://support.midasuser.com/hc/ko/articles/63531619915801-Basic-Wind-Speed-Map) |
| 74 | Section Designer for MIDAS CIVIL NX | — | ⬜ 미작성 | [원문](https://support.midasuser.com/hc/en-us/articles/64859092578201-Section-Designer-for-MIDAS-CIVIL-NX) |
| 75 | Wind Exposure | — | ⬜ 미작성 (ko 전용) | [원문](https://support.midasuser.com/hc/ko/articles/64742694160153-Wind-Exposure) |
| 76 | Assign Floor Loads(v2) | — | ⬜ 미작성 | [원문](https://support.midasuser.com/hc/en-us/articles/64876026002329-Assign-Floor-Loads-v2) |
| 77 | Cracked Section Stiffness | — | ⬜ 미작성 (en-us 전용) | [원문](https://support.midasuser.com/hc/en-us/articles/65165646251417-Cracked-Section-Stiffness) |
| 78 | Flood Elevation Map | — | ⬜ 미작성 (ko 전용) | [원문](https://support.midasuser.com/hc/ko/articles/64946078328729-Flood-Elevation-Map) |
| 79 | Gen NX BOQ - By Section (TH) | — | ⬜ 미작성 (en-us 전용) | [원문](https://support.midasuser.com/hc/en-us/articles/65363969093017-Gen-NX-BOQ-By-Section-TH) |
| 80 | General Steel Design AISC 360-LRFD16 (TH) | — | ⬜ 미작성 (en-us 전용) | [원문](https://support.midasuser.com/hc/en-us/articles/65363875349785-General-Steel-Design-AISC-360-LRFD16-TH) |
| 81 | Plate Buckling Analysis (TH) | — | ⬜ 미작성 (en-us 전용) | [원문](https://support.midasuser.com/hc/en-us/articles/65362914258201-Plate-Buckling-Analysis-TH) |
| 82 | RC Slab Design (TH) | — | ⬜ 미작성 (en-us 전용) | [원문](https://support.midasuser.com/hc/en-us/articles/65363697833369-RC-Slab-Design-TH) |
| 83 | [SPE] Pushover Pattern | — | ⬜ 미작성 (ko 전용) | [원문](https://support.midasuser.com/hc/ko/articles/63531518979353--SPE-Pushover-Pattern) |
| 84 | [SPE] QuickReinforceWall | — | ⬜ 미작성 (ko 전용) | [원문](https://support.midasuser.com/hc/ko/articles/63531567651737--SPE-QuickReinforceWall) |
| 85 | [SPE] QuickReinforceBrace | — | ⬜ 미작성 (ko 전용) | [원문](https://support.midasuser.com/hc/ko/articles/63531575816345--SPE-QuickReinforceBrace) |

[^1]: 원문 페이지에는 "Image Capture Generator"라는 이름으로도 한 번 더 나열되어 있으나 같은
    URL(`35639906272025-Easy-Capture-Generator`)을 가리키는 동일 아티클이다.

> **2026-08-06 발견:** No. 53~56 4건은 랜딩 페이지(`Plug-in Online Manual`, id
> `35639730101529`)의 `updated_at`이 갱신되어 재확인한 결과 새로 발견된 아티클이다. 그중
> "Floor Load Table Generator"·"Easy Result Table"은 원문 생성일이 2025-08-04/05로 이전부터
> 존재했으나 랜딩 페이지에는 최근에야 링크된 것으로 보이고, "Bulk Tabular Result
> Exporter"·"Skew Grillage Geometry Generator"는 2026-08-06 당일 생성된 신규 아티클이다.
>
> **2026-08-15 발견:** No. 57~58 2건도 마찬가지로 랜딩 페이지 `updated_at` 갱신(2026-08-10)을
> 계기로 재확인해 발견했다. 두 아티클 모두 2026-08-10 당일 생성된 신규 아티클("C" 카테고리,
> "CS Report Generator" 다음 순서로 랜딩 페이지에 링크됨)이며, 영어 원문만 존재(한국어 번역
> 미제공)한다.
>
> **2026-08-24 발견:** No. 59~63 5건도 정기 점검 중 랜딩 페이지 `updated_at` 갱신
> (2026-08-10 → 2026-08-18)을 계기로 재확인해 발견했다. 5건 모두 2026-08-18 당일 생성된
> 신규 아티클이며("C" 카테고리에 CS454 Auto Lane Generator, "E" 카테고리에 Eurocode 3종,
> "L" 카테고리에 Load Combination Contribution Analyzer), `/ko/` 경로로만 링크돼 있으나
> 본문은 영어로만 작성돼 있다(한국어 번역 미제공). "Eurocode Load Combinations Plugin"
> 아티클은 다른 문서와 달리 GUI 사용법이 아닌 버전 릴리스 노트 형식으로 작성돼 있어, 해당
> 문서의 "사용 방법" 절은 비워 두었다.
>
> **2026-08-30 정기 점검(변경):** 랜딩 페이지 `updated_at` 갱신(2026-08-18 → 2026-08-28)을
> 계기로 재확인한 결과, 신규 아티클 2건("Point to Patch Convertor" 원문 생성 2026-08-24,
> "Model Report Builder" 원문 생성 2026-08-28, 둘 다 No. 64~65로 미작성 상태 추가)과 함께
> 기존 No. 53("Floor Load Table Generator")·54("Easy Result Table")가 랜딩 페이지 링크
> 목록에서 빠진 것을 발견했다. 두 아티클을 직접 조회한 결과 모두 404 — 공식 사이트에서
> 삭제된 것으로 확인, 상태를 ⚠️ 폐기됨으로 전환하고(문서 파일은 보존) `common.py`의
> `PLUGIN_ARTICLE_IDS`에서 두 id를 제거했다(더 이상 조회 불가능한 아티클을 매 점검마다
> 404로 재확인할 이유가 없음).
>
> **❌ 2026-09-24 정정 — 위 2026-08-30 폐기 판정은 틀렸다.** No.53("Floor Load Table
> Generator")·54("Easy Result Table")는 삭제된 적이 없고 **ko 전용 아티클로 계속 살아 있다**
> (ko 200 / en-us 404, 본문 `updated_at` 2026-07-27). 당시 `/en-us/` 경로로만 404를 확인하고
> 삭제로 단정한 것이 원인이다. 랜딩 페이지도 ko판에만 이 2건이 링크돼 있다(ko 74개 / en-us 72개).
> 상태를 ✅(ko 전용)로 되돌리고 `PLUGIN_ARTICLE_IDS`에 두 id를 복원했다.
>
> **교훈: 플러그인 아티클의 생사 판정은 로케일 접두사가 없는 `articles/{id}.json`으로 할 것.**
> `common.py`의 `fetch_articles_by_ids()`가 이미 로케일 무관 엔드포인트를 쓰는 이유가 바로
> 이것인데, 폐기 판정만 손으로 `/en-us/`를 찍어보고 내렸다. 랜딩 페이지 재스크래핑도 ko·en-us
> 양쪽을 합집합으로 봐야 한다.
>
> **2026-09-24 정기 점검(변경):** 랜딩 페이지 `updated_at` 갱신(2026-09-11 → 2026-09-21)을
> 계기로 재확인해 신규 3건을 발견했다 — No.68 "Beam to Plate", No.69 "Construction Stage
> Wizard", No.70 "Construction Stage Reporter". 세 아티클 모두 2026-09-21 당일 생성됐고
> ko·en-us 양쪽에 존재하며 본문 길이가 동일하다. 위 폐기 오판 정정과 합쳐
> `PLUGIN_ARTICLE_IDS`는 70개 → 75개가 됐다.
>
> **2026-10-11 정기 점검(변경):** 랜딩 페이지 `updated_at` 갱신(2026-09-29 → 2026-10-07)을
> 계기로 재확인해 신규 1건을 발견했다 — No.71 "Stress Profile Generator"(원문 생성
> 2026-10-06, ko·en-us 양쪽 존재, 본문 길이 동일). `PLUGIN_ARTICLE_IDS`는 75개 → 76개가 됐다.
>
> **2026-11-16 정기 점검(변경):** 랜딩 페이지가 ko·ja에서만 갱신(`updated_at` 2026-10-30 → 2026-11-16,
> en-us 랜딩은 2026-10-07 그대로)된 것을 계기로 ko 랜딩 링크 목록을 재스크래핑해 신규 2건을 발견했다 —
> No.72 "Ground Snow Load Map", No.73 "Basic Wind Speed Map". 두 아티클 모두 2026-10-23 생성됐고
> **ko 번역본만 존재**(en-us 번역 없음, 본문 `updated_at` 2026-11-16)하며 `/ko/` 경로로만 접근된다.
> No.53·54와 같은 ko 전용 아티클이므로 `common.py`의 `fetch_articles_by_ids()`(로케일 무관
> 엔드포인트)로 추적한다. `PLUGIN_ARTICLE_IDS`는 76개 → 78개가 됐다.
>
> **2026-12-08 정기 점검(변경):** 랜딩 페이지 `updated_at` 갱신(2026-12-01 → 2026-12-07)을 계기로
> 링크 목록을 재스크래핑해 신규 1건을 발견했다 — No.76 "Assign Floor Loads(v2)"(id
> `64876026002329`, 2026-11-30 생성, 랜딩에는 "Assign Floor Loads(v2.0.0)"로 표기). 기존 No.9
> "Assign Floor Loads"는 랜딩에서 "(v1.0.0)"으로 표기되며 별개 아티클로 유지된다.
> `PLUGIN_ARTICLE_IDS`는 80개 → 81개가 됐다.
>
> **2026-12-11 정기 점검(변경):** 랜딩 페이지 `updated_at` 갱신(2026-12-07 → 2026-12-08)을 계기로
> en-us·ko 랜딩 링크를 각각 재스크래핑해 신규 2건을 발견했다 — No.77 "Cracked Section
> Stiffness"(id `65165646251417`, 2026-12-08 생성, **en-us 번역만 존재**, ko 404)와 No.78
> "Flood Elevation Map"(id `64946078328729`, 2026-12-02 생성, **ko 번역만 존재**, en-us 404).
> 지금까지 ko 전용만 있었는데 en-us 전용이 처음 나와, `fetch_articles_by_ids()`의 로케일 무관
> 엔드포인트가 en-us 전용 글에서 404를 내므로 en-us·ko 순 대체 조회를 추가했다.
> `PLUGIN_ARTICLE_IDS`는 81개 → 83개가 됐다. No.76 "Assign Floor Loads(v2)"는 2026-12-09 본문이
> 갱신됐으나 미작성 항목이라 반영할 문서가 없다.
>
> **2026-12-17 정기 점검(변경):** 랜딩 페이지 `updated_at` 갱신(2026-12-08 → 2026-12-16, en-us·ko)을
> 계기로 두 로케일 링크를 각각 재스크래핑해 신규 7건을 발견했다. en-us 랜딩에 No.79~82 TH 4건
> ("Gen NX BOQ - By Section (TH)", "General Steel Design AISC 360-LRFD16 (TH)", "Plate Buckling
> Analysis (TH)", "RC Slab Design (TH)", 모두 2026-12-14 생성, **en-us 번역만 존재**)이 추가됐고,
> ko 랜딩에 No.83~85 [SPE] 3건("[SPE] Pushover Pattern", "[SPE] QuickReinforceWall",
> "[SPE] QuickReinforceBrace", 2026-10-23 생성·2026-12-16 갱신, **ko 번역만 존재**)이 추가됐다.
> `PLUGIN_ARTICLE_IDS`는 83개 → 90개가 됐다.

---

## `tools/*.md` 개별 문서 템플릿

`docs/manual`의 Key/Value 스펙 표 관례 대신, 각 Plug-in 문서는 다음 순서를 따른다:

1. **개요** — 이 Plug-in이 무엇을 하는지 (Intro)
2. **지원 버전** — 원문의 "Developed with" (예: `MIDAS CIVIL NX 2026 (v1.1)`)
3. **주요 기능** — 원문에 Benefits 섹션이 있으면 정리
4. **사용 방법** — UI 옵션/필드별 설명. 표 형식 권장: `| 필드 | 설명 | 옵션·기본값 |`
5. **참고/제약사항** — 원문의 Note, 제약 조건
6. **관련 JSON API 엔드포인트** *(선택)* — 이 Plug-in이 내부적으로 호출하는 것으로 확인되는
   `docs/manual/*` 엔드포인트가 있으면 상호 링크. 확인 안 되면 추측해서 넣지 않는다.
7. **원문 링크**

## 자동 동기화

`docs/manual`과 마찬가지로 `scripts/manual_sync/`가 이 섹션(`plugin`)의 변경도 함께 감지한다.
자세한 내용은 [scripts/manual_sync/README.md](../../scripts/manual_sync/README.md) 참고.
