# 용어집 — Glossary (ko · en · zh-CN · zh-TW)

v0.2 · 2026-12-18 · 번역본(`docs/manual/<lang>/`)에 쓰는 용어 기준. 계획: [../MULTILINGUAL_PLAN.md](../MULTILINGUAL_PLAN.md)

## 기준

- **zh-CN:** MIDAS Gen NX 간체 중국어 UI에서 실제로 쓰는 용어. 직역보다 제품 용어를 우선한다.
- **zh-TW:** MIDAS Gen NX 번체(대만) UI 표준 용어. 대만 실무 용어를 쓰고 대륙식 용어를 쓰지 않는다.
- **간체와 번체는 핵심 용어가 서로 다르다.**
  - 예: Load 荷载 / 載重, Section 截面 / 斷面, Check 验算 / 檢核.
  - 한쪽 용어를 다른 쪽으로 옮겨 쓰지 않는다.
  - `translate_manual.py check`가 [i18n_terms.json](../../scripts/manual_sync/i18n_terms.json)의 대조표로 검사한다.
- **zh-TW 번역 방법:** zh-CN 결과를 OpenCC `s2tw`로 글자만 바꾼 뒤, 아래 표의 대만 용어로 어휘를 맞춘다.
  OpenCC가 바꾸면 안 되는 글자(群 台 梁 周 峰 合 床 别 面 杆 冬 充 于 里 采 折 岩 准 厘 游)는 그대로 둔다.

## 번역하지 않는 것

다음은 모든 언어에서 원문 그대로 둔다.

- JSON Key, URI, `TABLE_TYPE` 등 enum 값, 따옴표 안의 값, 코드
- 제품·규격 이름: MIDAS Gen NX, MIDAS Civil NX, KDS 41-12:2022, DPT.1311-50:2007 등
- 문서 고정어: `Key`, `JSON`, `Schema`, `Specifications`, `Input URI`, `Active Methods`, `Base URL`,
  `MAPI-Key`, `Response HEAD`, `ADDITIONAL`, HTTP 메서드(`GET`, `POST`, `PUT`, `DELETE`)
- 엔드포인트 제목의 영어 부분. 공식 글 제목과 대조하기 위해서다. 번역은 괄호로 덧붙인다.
  예: `/db/STLD — Static Load Cases（静力荷载工况）`

## 표 머리글

| 한국어 | English | 简体中文 | 繁體中文（臺灣） |
| --- | --- | --- | --- |
| 설명 | Description | 说明 | 說明 |
| Key | Key | Key | Key |
| Value 타입 | Value Type | 值类型 | 值類型 |
| 기본값 | Default | 默认值 | 預設值 |
| 필수 | Required | 必填 | 必填 |
| 값 | Value | 值 | 值 |
| 기능 | Function | 功能 | 功能 |

## 일반 용어

| 한국어 | English | 简体中文 | 繁體中文（臺灣） |
| --- | --- | --- | --- |
| 요청 / 응답 | request / response | 请求 / 响应 | 請求 / 回應 |
| 요청 바디 | request body | 请求体 | 請求本文 |
| 엔드포인트 | endpoint | 端点 | 端點 |
| 파라미터 | parameter | 参数 | 參數 |
| 필수 / 선택 | required / optional | 必填 / 可选 | 必填 / 選填 |
| 예제 | example | 示例 | 範例 |
| 공통 | common | 通用 | 通用 |
| 목차 | contents | 目录 | 目錄 |
| 원문 | source text | 原文 | 原文 |
| 공식 글 | official article | 官方文章 | 官方文章 |
| 오기·오타 | typo | 笔误 | 筆誤 |
| 객체 / 배열 | object / array | 对象 / 数组 | 物件 / 陣列 |
| 데이터 | data | 数据 | 資料 |
| 파일 | file | 文件 | 檔案 |
| 기본값 | default | 默认值 | 預設值 |
| 사용자 정의 | user defined | 用户定义 | 使用者自訂 |
| 좌표 | coordinate | 坐标 | 座標 |
| 현재 | current | 当前 | 目前 |

## 구조 해석 용어

| 한국어 | English | 简体中文 | 繁體中文（臺灣） | 비고 |
| --- | --- | --- | --- | --- |
| 하중 | load | 荷载 | 載重 | |
| 하중 케이스 | load case | 荷载工况 | 載重狀況 | |
| 하중 조합 | load combination | 荷载组合 | 載重組合 | |
| 하중 그룹 | load group | 荷载组 | 載重群組 | |
| 정적 | static | 静力 | 靜力 | |
| 고정하중 | dead load | 恒荷载 | 靜載重 | |
| 활하중 | live load | 活荷载 | 活載重 | |
| 자중 | self weight | 自重 | 自重 | |
| 절점 | node | 节点 | 節點 | |
| 요소 | element | 单元 | 單元 | 元素 아님 |
| 부재 | member | 构件 | 構件 | |
| 보 / 기둥 / 벽 | beam / column / wall | 梁 / 柱 / 墙 | 梁 / 柱 / 牆 | |
| 판 / 솔리드 / 트러스 | plate / solid / truss | 板 / 实体 / 桁架 | 板 / 實體 / 桁架 | |
| 단면 | section | 截面 | 斷面 | |
| 재료 | material | 材料 | 材料 | |
| 그룹 | group | 组 | 群組 | |
| 지점 | support | 支座 | 支承 | |
| 강제 변위 | specified displacement | 强制位移 | 強制位移 | |
| 질량 | mass | 质量 | 質量 | |
| 집중 하중 | concentrated load | 集中荷载 | 集中載重 | |
| 균일 분포하중 | uniform load | 均布荷载 | 均布載重 | |
| 압력 하중 | pressure load | 压力荷载 | 壓力載重 | |
| 평면 하중 | plane load | 平面荷载 | 平面載重 | |
| 바닥 하중 | floor load | 楼面荷载 | 樓板載重 | zh-TW 검토 필요 |
| 마감재 하중 | finishing material load | 装饰材料荷载 | 裝修材料載重 | zh-TW 검토 필요 |
| 토압 | earth pressure | 土压力 | 土壓力 | |
| 풍하중 | wind load | 风荷载 | 風力載重 | |
| 지진 하중 | seismic load | 地震荷载 | 地震載重 | |
| 내진 | seismic | 抗震 | 耐震 | |
| 편심 | eccentricity | 偏心 | 偏心 | |
| 층 | story | 楼层 | 樓層 | |
| 강성 | stiffness | 刚度 | 勁度 | |
| 좌굴 | buckling | 屈曲 | 挫屈 | |
| 항복 | yield | 屈服 | 降伏 | |
| 크리프 | creep | 徐变 | 潛變 | |
| 건조수축 | shrinkage | 收缩 | 乾縮 | |
| 침하 | settlement | 沉降 | 沉陷 | |
| 프리스트레스 | prestress | 预应力 | 預力 | |
| 시공 단계 | construction stage | 施工阶段 | 施工階段 | |
| 검토 | check | 验算 | 檢核 | |
| 설계 기준 | design code | 设计规范 | 設計規範 | |
| 지반 분류 | site class | 场地类别 | 場址類別 | |
| 지진 구역 | seismic zone | 地震分区 | 地震區 | |
| 감쇠비 | damping ratio | 阻尼比 | 阻尼比 | |
| 주기 | period | 周期 | 週期 | |
| 축척 계수 | scale factor | 比例系数 | 比例係數 | |
| 응답 수정 계수 | response modification factor | 地震反应修正系数 | 反應修正係數 | zh-TW 검토 필요 |
| 중요도 계수 | importance factor | 重要性系数 | 用途係數 | zh-TW 검토 필요 |
| 내진 등급 | seismic use group | 抗震设防分类 | 耐震分類 | zh-TW 검토 필요 |

`zh-TW 검토 필요`는 MIDAS Gen NX 번체 UI 표준 용어에 없어 초안으로 둔 항목이다.

## 변경 이력

- v0.1 (2026-12-18): 105장 zh-CN 시범 번역용 초안.
- v0.2 (2026-12-18): zh-CN은 MIDAS Gen NX 간체 UI 용어, zh-TW는 MIDAS Gen NX 번체(대만) UI 표준 용어로 맞춤.
  대만 용어 정정: 요소 元素→單元, 하중 케이스 載重工況→載重狀況, 풍하중 風力→風力載重, 지진 하중 地震力→地震載重,
  지반 분류 地盤分類→場址類別. zh-CN 정정: 装修材料荷载→装饰材料荷载, 抗震设防类别→抗震设防分类,
  反应修正系数→地震反应修正系数. 간체·번체 용어 혼입 검사 추가.
