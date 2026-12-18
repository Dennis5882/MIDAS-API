# 301. VIEW

> **Unofficial reference translation** of [301_VIEW.md](../301_VIEW.md). Keys, URIs, values and code are unchanged; the source chapter and the official MIDAS article are authoritative.

> **Target products:** MIDAS Civil NX · MIDAS Gen NX  
> **Base URL:**
> ```
> https://moa-engineers.midasit.com:443/civil   # Civil NX
> https://moa-engineers.midasit.com:443/gen     # Gen NX
> ```
> **Authentication header:** `MAPI-Key: <발급된 키>`  
> **Source:** [MIDAS API Online Manual](https://support.midasuser.com/hc/en-us/articles/33016922742937)

The `VIEW` part consists of functions that control the model view, covering selection state queries, screen capture, viewpoint adjustment, Active control, Display options, and Result Graphic display. `CAPTURE` can combine the `ANGLE`, `ACTIVE`, `DISPLAY` and `RESULTGRAPHIC` options in a single request.

---

## Endpoint List<a id="endpoints"></a>

| No. | Endpoint | Function | Active Methods |
|-----|----------|------|----------------|
| 1 | [`/view/SELECT`](#view-select) | Query selected node/element IDs | GET |
| 2 | [`/view/CAPTURE`](#view-capture) | Capture model screen (save image) | POST |
| 3 | [`/view/PRECAPTURE`](#view-precapture) | Capture dialog (pre-processing) | POST |
| 4 | [`/view/ANGLE`](#view-angle) | Set viewpoint angle | POST |
| 5 | [`/view/ACTIVE`](#view-active) | Control Active targets | POST |
| 6 | [`/view/DISPLAY`](#view-display) | Set Display options | POST |
| 7 | [`/view/RESULTGRAPHIC`](#view-resultgraphic) | Set Result Graphic display | POST |

---

## 1. `/view/SELECT` — Select<a id="view-select"></a>

> **Function:** Queries the ID lists of the nodes and elements selected by the user in the current model view. Response-only (GET) endpoint.

### Input URI

```
{base url}/view/SELECT
```

### Active Methods

`GET`

### Response JSON

```json
{
  "SELECT": {
    "NODE_LIST": [67, 130, 171, 172, 173, 178, 179],
    "ELEM_LIST": [92, 93, 99, 106, 235, 308, 313, 314, 315, 316, 317, 323, 324, 325, 335, 336, 337, 338, 339, 340]
  }
}
```

### Parameters

Response-only (GET) endpoint with no request body.

| No. | Description | Key | Value Type |
|-----|------|-----|-----------|
| 1 | List of selected node IDs | `"NODE_LIST"` | Array [Integer] |
| 2 | List of selected element IDs | `"ELEM_LIST"` | Array [Integer] |

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── GET: 현재 선택된 노드/요소 조회 ────────────────────────────────
resp = requests.get(f"{BASE_URL}/view/SELECT", headers=HEADERS)
sel = resp.json().get("SELECT", {})
print(f"선택된 노드 {len(sel.get('NODE_LIST', []))}개: {sel.get('NODE_LIST')}")
print(f"선택된 요소 {len(sel.get('ELEM_LIST', []))}개: {sel.get('ELEM_LIST')}")
```

---

## 2. `/view/CAPTURE` — Capture<a id="view-capture"></a>

> **Function:** Captures the current model view and saves it as an image file. The viewpoint (`ANGLE`), Active (`ACTIVE`), Display (`DISPLAY`) and Result Graphic (`RESULT_GRAPHIC`) options can be combined in a single request. Supports the Smart (Dynamic) Report mode and the User Setting mode.

### Input URI

```
{base url}/view/CAPTURE
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "CAPTURE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "FIGURE_NAME": { "type": "string" },
          "EXPORT_PATH": { "type": "string" },
          "WIDTH": { "type": "integer" },
          "HEIGHT": { "type": "integer" },
          "STAGE_NAME": { "type": "string" },
          "SET_MODE": { "type": "string" },
          "SET_HIDDEN": { "type": "boolean" },
          "ACTIVE": { "type": "object", "description": "View/Active" },
          "ANGLE": { "type": "object", "description": "View/Angle" },
          "DISPLAY": { "type": "object", "description": "View/Display" },
          "RESULT_GRAPHIC": { "type": "object", "description": "View/Result Graphic" }
        }
      }
    }
  }
}
```

### Parameters

| No. | Group | Description | Key | Value Type | Default | Required |
|-----|------|------|-----|-----------|--------|------|
| 1 | Smart Report | Image file save path and file name | `"EXPORT_PATH"` | String | — | **Required** |
| 2 | Smart Report | Smart Report image name | `"FIGURE_NAME"` | String | — | **Required** |
| 1 | User Setting | Image file save path and file name | `"EXPORT_PATH"` | String | — | **Required** |
| 2 | User Setting | Construction stage name | `"STAGE_NAME"` | String | — | Optional |
| 3 | User Setting | Analysis mode · Pre-Mode: `"pre"` / Post-Mode: `"post"` | `"SET_MODE"` | String | — | Optional |
| 4 | User Setting | Hidden option · Hidden: `true` / Not Hidden: `false` | `"SET_HIDDEN"` | Boolean | `false` | Optional |
| 5 | User Setting | Image height in pixels | `"HEIGHT"` | Integer | — | Optional |
| 6 | User Setting | Image width in pixels | `"WIDTH"` | Integer | — | Optional |
| 7 | User Setting | Viewpoint (see the `view/ANGLE` manual) | `"ANGLE"` | Object | — | Optional |
| 8 | User Setting | Active (see the `view/ACTIVE` manual) | `"ACTIVE"` | Object | — | Optional |
| 9 | User Setting | Display (see the `view/DISPLAY` manual) | `"DISPLAY"` | Object | — | Optional |
| 10 | User Setting | Perspective | `"PERSPECTIVE"` | Boolean | `false` | Optional |
| 11 | User Setting | Zoom level · Zoom Out: `25 ≤ value < 100` / Zoom Fit: `100` / Zoom In: `100 < value < 200` | `"ZOOM_LEVEL"` | Number | `100` | Optional |
| 12 | User Setting | Top background color | `"BGCOLOR_TOP"` | Object | — | Optional |
| 12-1 | | └ Red | `BGCOLOR_TOP.R` | Integer | — | Optional |
| 12-2 | | └ Green | `BGCOLOR_TOP.G` | Integer | — | Optional |
| 12-3 | | └ Blue | `BGCOLOR_TOP.B` | Integer | — | Optional |
| 13 | User Setting | Bottom background color | `"BGCOLOR_BOTTOM"` | Object | — | Optional |
| 13-1 | | └ Red | `BGCOLOR_BOTTOM.R` | Integer | — | Optional |
| 13-2 | | └ Green | `BGCOLOR_BOTTOM.G` | Integer | — | Optional |
| 13-3 | | └ Blue | `BGCOLOR_BOTTOM.B` | Integer | — | Optional |
| 14 | User Setting | Result display (see the `view/RESULTGRAPHIC` manual) | `"RESULT_GRAPHIC"` | Object | — | Optional |

> **Note:** In the example JSON, `PERSPECTIVE`, `ZOOM_LEVEL`, `BGCOLOR_TOP` and `BGCOLOR_BOTTOM` are passed inside the `DISPLAY` object (see the Request example below).

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "SET_MODE": "post",
    "SET_HIDDEN": false,
    "EXPORT_PATH": "C:\\MIDAS\\CaptureTest\\image.jpg",
    "HEIGHT": 1000,
    "WIDTH": 1000,
    "ACTIVE": {
      "ACTIVE_MODE": "Active",
      "N_LIST": [104, 125, 151, 153],
      "E_LIST": [196, 228, 229, 231, 232, 269, 270, 279, 280, 291, 292, 349, 350]
    },
    "ANGLE": {
      "HORIZONTAL": 45,
      "VERTICAL": 60
    },
    "DISPLAY": {
      "NODE": { "NODE": true, "NODE_NUMBER": true },
      "PERSPECTIVE": true,
      "ZOOM_LEVEL": 150,
      "BGCOLOR_TOP": { "R": 255, "G": 125, "B": 125 }
    },
    "RESULT_GRAPHIC": {
      "CURRENT_MODE": "beam diagrams",
      "LOAD_CASE_COMB": { "TYPE": "ST", "NAME": "DL" },
      "COMPONENTS": { "PART": "total", "COMP": "Fx" },
      "DISPLAY_OPTIONS": { "FIDELITY": "Exact", "FILL": "line fill", "SCALE": 1.0 },
      "TYPE_OF_DISPLAY": {
        "CONTOUR": { "OPT_CHECK": true },
        "DEFORM": { "OPT_CHECK": true },
        "LEGEND": { "OPT_CHECK": true },
        "VALUES": { "OPT_CHECK": true }
      },
      "OUTPUT_SECT_LOCATION": { "OPT_I": true, "OPT_CENTER_MID": true, "OPT_J": true }
    }
  }
}
```

**POST Response Body**

```json
{
  "CAPTURE": {
    "message": "Success"
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 보 부재력 다이어그램(Fx)을 이미지로 캡처 ─────────────────
payload = {
    "Argument": {
        "SET_MODE": "post",
        "SET_HIDDEN": False,
        "EXPORT_PATH": "C:\\MIDAS\\CaptureTest\\beam_Fx.jpg",
        "HEIGHT": 1000,
        "WIDTH": 1000,
        "ACTIVE": {"ACTIVE_MODE": "All"},
        "ANGLE": {"HORIZONTAL": 45, "VERTICAL": 60},
        "DISPLAY": {
            "PERSPECTIVE": True,
            "ZOOM_LEVEL": 100,
            "BGCOLOR_TOP": {"R": 255, "G": 255, "B": 255}
        },
        "RESULT_GRAPHIC": {
            "CURRENT_MODE": "beam diagrams",
            "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DL"},
            "COMPONENTS": {"PART": "total", "COMP": "Fx"},
            "DISPLAY_OPTIONS": {"FIDELITY": "Exact", "FILL": "line fill", "SCALE": 1.0},
            "TYPE_OF_DISPLAY": {
                "CONTOUR": {"OPT_CHECK": True},
                "LEGEND": {"OPT_CHECK": True},
                "VALUES": {"OPT_CHECK": True}
            }
        }
    }
}
resp = requests.post(f"{BASE_URL}/view/CAPTURE", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())
```

---

## 3. `/view/PRECAPTURE` — Dialog Capture<a id="view-precapture"></a>

> **Function:** Captures a specific dialog (pre-processing preview) screen as an image file. Currently supports the Fiber Division of Section preview.

### Input URI

```
{base url}/view/PRECAPTURE
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "CAPTURE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "EXPORT_PATH": { "description": "Save Path", "type": "string" },
          "VIEW_TYPE": { "description": "Preview Picture Type", "type": "string", "enum": ["FIBR"] },
          "OPTION": {
            "description": "Option for Capture",
            "type": "object",
            "properties": {
              "ID": { "description": "Picture Type ID Number", "type": "integer" }
            }
          }
        }
      }
    }
  }
}
```

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Image File Save Path & File Name | `"EXPORT_PATH"` | String | — | **Required** |
| 2 | Preview Picture Type · Fiber Division of Section: "FIBR" | `"VIEW_TYPE"` | String | — | **Required** |
| 3 | Image File Save Path & File Name | `"OPTION"` | Object | — | **Required** |
| 3-1 | └ Figure type ID number | `OPTION.ID` | Integer | — | **Required** |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "EXPORT_PATH": "C:\\MIDAS\\CaptureTest\\Test.jpg",
    "VIEW_TYPE": "FIBR",
    "OPTION": { "ID": 1 }
  }
}
```

**POST Response Body**

```json
{
  "CAPTURE": {
    "message": "Success"
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 섬유 단면(Fiber) 미리보기 다이얼로그 캡처 ────────────────
payload = {
    "Argument": {
        "EXPORT_PATH": "C:\\MIDAS\\CaptureTest\\fiber_sect_1.jpg",
        "VIEW_TYPE": "FIBR",      # Fiber Division of Section
        "OPTION": {"ID": 1}       # 단면 ID 1번
    }
}
resp = requests.post(f"{BASE_URL}/view/PRECAPTURE", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())
```

<!-- om-fields:39236964850329 -->
**Additional fields from the OM source — Dialog Capture ([39236964850329](https://support.midasuser.com/hc/en-us/articles/39236964850329))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys present only in the Schema/request example (may include typos from the source): `Properties`

<!-- /om-fields -->


---

## 4. `/view/ANGLE` — Viewpoint<a id="view-angle"></a>

> **Function:** Sets the viewpoint of the model view by horizontal/vertical angles.

### Input URI

```
{base url}/view/ANGLE
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "ANGLE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "HORIZONTAL": { "type": "number" },
          "VERTICAL": { "type": "number" }
        }
      }
    }
  }
}
```

### Parameters

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Angle of Horizontal View | `"HORIZONTAL"` | Number | `0` | Optional |
| 2 | Angle of Vertical View | `"VERTICAL"` | Number | `0` | Optional |

### Request / Response JSON

**POST Request Body**

```json
{
  "Argument": {
    "HORIZONTAL": 30,
    "VERTICAL": 15
  }
}
```

**POST Response Body**

```json
{
  "ANGLE": {
    "message": "Success"
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 시점을 수평 30°, 수직 15°로 설정 ─────────────────────────
payload = {"Argument": {"HORIZONTAL": 30, "VERTICAL": 15}}
resp = requests.post(f"{BASE_URL}/view/ANGLE", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())
```

---

## 5. `/view/ACTIVE` — Active<a id="view-active"></a>

> **Function:** Specifies the targets to activate in the model view. Supports 3 modes: All, Active by node/element, and Identity (by identity group).

### Input URI

```
{base url}/view/ACTIVE
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "ACTIVE": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "ACTIVE_MODE": {
            "type": "string",
            "description": "ActiveModeType",
            "enum": ["All", "Active", "Identity"]
          },
          "N_LIST": {
            "type": "array",
            "items": { "type": "integer" },
            "description": "NodeNumberList"
          },
          "E_LIST": {
            "type": "array",
            "items": { "type": "integer" },
            "description": "ElementNumberList"
          },
          "IDENTITY_TYPE": {
            "type": "string",
            "description": "IdentityType",
            "enum": ["Group", "NamedPlane", "LoadGroup", "BoundaryGroup", "STORY"]
          },
          "IDENTITY_LIST": {
            "type": "array",
            "items": { "type": "string" }
          },
          "STORY_ACTIVE": {
            "type": "string",
            "description": "StoryActiveType (IDENTITY_TYPE=\"STORY\"일 때 사용)",
            "enum": ["FLOOR", "ABOVE", "BELOW", "BOTH"]
          }
        }
      }
    }
  }
}
```

> ⚠️ Checked 2026-08-26 (article id `35523395368985`): The `IDENTITY_TYPE="STORY"` (activate by story) mode was newly added to the official source, but the source JSON Schema itself was not updated and is missing `STORY`/`STORY_ACTIVE` (they exist in the Specifications table and Request Example) — supplemented in the schema based on the example and table. The `IDENTITY_TYPE` value is written as `"Story"` in the table, but the actual Request Example uses `"STORY"` (all caps), so the example was adopted.
>
> Checked against the official table and the English and Korean source; the following notation is kept.
> - `N_LIST` type (document `Array [Integer]`, official table `Integer`) — `Argument.N_LIST` in the request example "Active Mode 2 - Active by Node/Element" of official article 35523395368985 uses `[469,770,772,773]` (array).
> - `E_LIST` type (document `Array [Integer]`, official table `Integer`) — `Argument.E_LIST` in the request example "Active Mode 2 - Active by Node/Element" of official article 35523395368985 uses `[1631,1646,1654]` (array).
> - `IDENTITY_LIST` type (document `Array [String]`, official table `String`) — `Argument.IDENTITY_LIST` in the request example "Active Mode 3 - Active by Identity" of official article 35523395368985 uses `["Support","Support2","Support3"]` (array).

### Parameters

| No. | Mode | Description | Key | Value Type | Required |
|-----|------|------|-----|-----------|------|
| 1 | All | Active mode · Activate all: `"All"` | `"ACTIVE_MODE"` | String | **Required** |
| 1 | Active | Active mode · By node/element: `"Active"` | `"ACTIVE_MODE"` | String | **Required** |
| 2 | Active | Node number list | `"N_LIST"` | Array [Integer] | **Required** |
| 3 | Active | Element number list | `"E_LIST"` | Array [Integer] | **Required** |
| 1 | Identity | Active mode · By identity: `"Identity"` | `"ACTIVE_MODE"` | String | **Required** |
| 2 | Identity | Identity type · Structure group: `"Group"` / Named plane: `"NamedPlane"` / Load group: `"LoadGroup"` / Boundary group: `"BoundaryGroup"` / Story: `"STORY"` | `"IDENTITY_TYPE"` | String | **Required** |
| 3 | Identity | Identity name list (story name list when `IDENTITY_TYPE="STORY"`) | `"IDENTITY_LIST"` | Array [String] | **Required** |
| 4 | Identity | Story activation method (only when `IDENTITY_TYPE="STORY"`) · This story only: `"FLOOR"` / Include above: `"ABOVE"` / Include below: `"BELOW"` / Include both: `"BOTH"` | `"STORY_ACTIVE"` | String | Conditionally **Required** |

### Request / Response JSON

**POST Request Body — Mode 1: All**

```json
{
  "Argument": {
    "ACTIVE_MODE": "All"
  }
}
```

**POST Request Body — Mode 2: Active by Node/Element**

```json
{
  "Argument": {
    "ACTIVE_MODE": "Active",
    "N_LIST": [469, 770, 772, 773],
    "E_LIST": [1631, 1646, 1654]
  }
}
```

**POST Request Body — Mode 3: Active by Identity**

```json
{
  "Argument": {
    "ACTIVE_MODE": "Identity",
    "IDENTITY_TYPE": "BoundaryGroup",
    "IDENTITY_LIST": ["Support", "Support2", "Support3"]
  }
}
```

**POST Request Body — Mode 3: Active by Identity (Story)**

```json
{
  "Argument": {
    "ACTIVE_MODE": "Identity",
    "IDENTITY_TYPE": "STORY",
    "IDENTITY_LIST": ["ROOF", "3F", "1F"],
    "STORY_ACTIVE": "BELOW"
  }
}
```

**POST Response Body**

```json
{
  "ACTIVE": {
    "message": "Success"
  }
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: Mode 2 - 특정 노드/요소만 활성화 ────────────────────────
payload_active = {
    "Argument": {
        "ACTIVE_MODE": "Active",
        "N_LIST": [469, 770, 772, 773],
        "E_LIST": [1631, 1646, 1654]
    }
}
resp = requests.post(f"{BASE_URL}/view/ACTIVE", json=payload_active, headers=HEADERS)
print("POST (Active):", resp.status_code, resp.json())

# ── POST: Mode 3 - 경계그룹으로 활성화 ─────────────────────────────
payload_identity = {
    "Argument": {
        "ACTIVE_MODE": "Identity",
        "IDENTITY_TYPE": "BoundaryGroup",
        "IDENTITY_LIST": ["Support", "Support2", "Support3"]
    }
}
resp = requests.post(f"{BASE_URL}/view/ACTIVE", json=payload_identity, headers=HEADERS)
print("POST (Identity):", resp.status_code, resp.json())

# ── POST: Mode 1 - 전체 활성화(초기화) ─────────────────────────────
resp = requests.post(f"{BASE_URL}/view/ACTIVE", json={"Argument": {"ACTIVE_MODE": "All"}}, headers=HEADERS)
print("POST (All):", resp.status_code, resp.json())
```

---

## 6. `/view/DISPLAY` — Display<a id="view-display"></a>

> **Function:** Controls in bulk whether Node, Element, Property, Boundary, Load, Misc and View items are shown in the model window, along with their display options (numbers, names, local axes, load value format, etc.). This endpoint is `POST`-only; pass only the group objects you want to control under `"Argument"`.

### Input URI

```
{base url}/view/DISPLAY
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "DISPLAY": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "NODE": {
            "type": "object",
            "properties": {
              "NODE": { "type": "boolean" },
              "NODE_NUMBER": { "type": "boolean" },
              "STORY_NAME": { "type": "boolean" },
              "NODE_LOCAL_AXIS": { "type": "boolean" }
            }
          },
          "ELEMENT": {
            "type": "object",
            "properties": {
              "ELEM_NUMBER": { "type": "boolean" },
              "ELEM_NUMBER_WITH_BORDER": { "type": "boolean" },
              "ELEM_TYPE_NUMBER": { "type": "boolean" },
              "ELEM_TYPE_NAME": { "type": "boolean" },
              "WALL_ID": { "type": "boolean" },
              "GAP": { "type": "boolean" },
              "HOOK": { "type": "boolean" },
              "CABLE": { "type": "boolean" },
              "LOCAL_AXIS": { "type": "boolean" },
              "LOCAL_AXIS_LABEL": { "type": "boolean" },
              "LOCAL_DIRECTION": { "type": "boolean" },
              "SUB_DOMAIN_REBAR_DIRECTION": { "type": "boolean" }
            }
          },
          "PROPERTY": {
            "type": "object",
            "properties": {
              "MATERIAL_NUMBER": { "type": "boolean" },
              "MATERIAL_NAME": { "type": "boolean" },
              "PROPERTY_NUMBER": { "type": "boolean" },
              "PROPERTY_NAME": { "type": "boolean" },
              "SECTION_SHAPE": { "type": "boolean" },
              "TAPERED_SECTION_GROUP": { "type": "boolean" },
              "TIME_DEPENDENT_MATERIAL_LINK": { "type": "boolean" },
              "INELASTIC_HINGE_NAME": { "type": "boolean" },
              "INELASTIC_HINGE_SYMBOL": { "type": "boolean" },
              "REINFORCEMENT_OF_SECTIONS": { "type": "boolean" },
              "VIRTUAL_SECTION_LOCAL_AXIS": { "type": "boolean" }
            }
          },
          "GROUP_SELECTION": {
            "type": "array",
            "items": { "type": "string" }
          },
          "BOUNDARY": {
            "type": "object",
            "properties": {
              "SUPPORT": { "type": "boolean" },
              "SUPPORT_BY_DIRECTION": { "type": "boolean" },
              "POINT_SPRING_SUPPORT": { "type": "boolean" },
              "POINT_SPRING_SUPPORT_COMP_TENS": { "type": "boolean" },
              "POINT_SPRING_SUPPORT_MULTI_LINEAR": { "type": "boolean" },
              "POINT_SPRING_SUPPORT_BY_DIRECTION": { "type": "boolean" },
              "POINT_SPRING_SUPPORT_BY_DIRECTION_COMP_TENS": { "type": "boolean" },
              "POINT_SPRING_SUPPORT_BY_DIRECTION_MULTI_LINEAR": { "type": "boolean" },
              "SURFACE_SPRING_SUPPORT_TYPE": { "type": "boolean" },
              "SURFACE_SPRING_SUPPORT_LINEAR": { "type": "boolean" },
              "SURFACE_SPRING_SUPPORT_COMP_TENS": { "type": "boolean" },
              "GENERAL_SPRING_SUPPORT": { "type": "boolean" },
              "ELASTIC_LINK": { "type": "boolean" },
              "ELASTIC_LINK_LOCAL_AXIS": { "type": "boolean" },
              "ELASTIC_LINK_TYPE": { "type": "boolean" },
              "ELASTIC_LINK_NUMBER": { "type": "boolean" },
              "GENERAL_LINK": { "type": "boolean" },
              "GENERAL_LINK_NUMBER": { "type": "boolean" },
              "GENERAL_LINK_LOCAL_AXIS": { "type": "boolean" },
              "GENERAL_LINK_TYPE": { "type": "boolean" },
              "CHANGE_GENERAL_LINK_PROPERTIES": { "type": "boolean" },
              "BEAM_END_RELEASE_SYMBOL": { "type": "boolean" },
              "BEAM_END_RELEASE_DIGIT": { "type": "boolean" },
              "BEAM_END_OFFSET_SYMBOL": { "type": "boolean" },
              "BEAM_END_OFFSET_DIGIT": { "type": "boolean" },
              "PLATE_END_RELEASE_SYMBOL": { "type": "boolean" },
              "PLATE_END_RELEASE_DIGIT": { "type": "boolean" },
              "RIGID_LINK": { "type": "boolean" },
              "LINEAR_CONSTRAINTS": { "type": "boolean" },
              "REACTION_POSITION": { "type": "boolean" },
              "STORY_DIAPHRAGM": { "type": "boolean" },
              "DIAPHRAGM_DISCONNECT": { "type": "boolean" }
            }
          },
          "LOAD": {
            "type": "object",
            "properties": {
              "CASE_SELECTION": {
                "type": "object",
                "properties": {
                  "TYPE": { "type": "string" },
                  "NAME": { "type": "string" }
                }
              },
              "GROUP_SELECTION": {
                "type": "array",
                "items": { "type": "string" }
              },
              "LOAD_VALUE": {
                "type": "object",
                "properties": {
                  "FORMAT": { "type": "string" },
                  "PLACE": { "type": "integer" }
                }
              },
              "NODAL_BODY_FORCE": { "type": "boolean" },
              "NODAL_LOAD": { "type": "boolean" },
              "SPECIFIED_DISPLACEMENT": { "type": "boolean" },
              "BEAM_LOAD": { "type": "boolean" },
              "PRESTRESS_LOAD": { "type": "boolean" },
              "PRETENSION_LOAD": { "type": "boolean" },
              "FLOOR_LOAD": { "type": "boolean" },
              "FLOOR_LOAD_NAME": { "type": "boolean" },
              "FLOOR_LOAD_AREA": { "type": "boolean" },
              "LOADING_AREA_PLANE": { "type": "boolean" },
              "FINISHING_MATERIAL_LOAD": { "type": "boolean" },
              "PRESSURE_LOAD": { "type": "boolean" },
              "AREA_PRESSURE_LOADS": { "type": "boolean" },
              "PLANE_LOAD": { "type": "boolean" },
              "PLANE_LOAD_NAME": { "type": "boolean" },
              "NODAL_TEMPERATURE": { "type": "boolean" },
              "ELEMENT_TEMPERATURE": { "type": "boolean" },
              "TEMPERATURE_GRADIENT": { "type": "boolean" },
              "BEAM_SECTION_TEMPERATURE": { "type": "boolean" },
              "TENDON_PRESTRESS": { "type": "boolean" },
              "WIND_LOAD": { "type": "boolean" },
              "AREA_WIND_PRESSURE": { "type": "boolean" },
              "AREA_WIND_PRESSURE_NAME": { "type": "boolean" },
              "BEAM_WIND_PRESSURE": { "type": "boolean" },
              "NODAL_WIND_PRESSURE": { "type": "boolean" },
              "FUNCTION_WIND_PRESSURE": { "type": "boolean" },
              "FUNCTION_WIND_PRESSURE_NAME": { "type": "boolean" },
              "SEISMIC_EARTH_PRESSURE": { "type": "boolean" },
              "STATIC_EARTH_PRESSURE": { "type": "boolean" },
              "SEISMIC_LOAD": { "type": "boolean" },
              "DYNAMIC_NODAL_LOAD": { "type": "boolean" },
              "MULTIPLE_SUPPORT_EXCITATION": { "type": "boolean" },
              "MULTIPLE_SUPPORT_EXCITATION_FUNCTION_NAME": { "type": "boolean" },
              "DIR_X": { "type": "boolean" },
              "DIR_Y": { "type": "boolean" },
              "DIR_Z": { "type": "boolean" }
            }
          },
          "MISC": {
            "type": "object",
            "properties": {
              "NODAL_MASS": { "type": "boolean" },
              "LOAD_TO_MASS": { "type": "boolean" },
              "TENDON_PROFILE_NAMES": { "type": "boolean" },
              "TENDON_PROFILE_POINT": { "type": "boolean" },
              "INITIAL_FORCES_FOR_GEOMETRIC_STIFFNESS": { "type": "boolean" },
              "SETTLEMENT_GROUP": { "type": "boolean" },
              "SETTLEMENT_GROUP_VALUE": { "type": "boolean" },
              "HEAT_OF_HYDRATION_VALUE": { "type": "boolean" },
              "HEAT_OF_HYDRATION_FUNC_NAME": { "type": "boolean" },
              "HEAT_OF_HYDRATION_ELEMENT_CONVECTION_BOUNDARY": { "type": "boolean" },
              "HEAT_OF_HYDRATION_PRESCRIBED_TEMPERATURE": { "type": "boolean" },
              "HEAT_OF_HYDRATION_HEAT_SOURCE": { "type": "boolean" },
              "HEAT_OF_HYDRATION_PIPE_COOLING_ELEMENT": { "type": "boolean" },
              "GRID_MODEL_LOAD_LINE": { "type": "boolean" }
            }
          },
          "VIEW": {
            "type": "object",
            "properties": {
              "UCS_AXIS": { "type": "boolean" },
              "VIEWPORT_GIZMO": { "type": "boolean" },
              "VIEW_POINT": { "type": "boolean" },
              "DESCRIPTION": { "type": "string" },
              "LABEL_ORIENTATION": { "type": "integer" }
            }
          }
        }
      }
    }
  }
}
```

> **Note:** `MISC.GRID_MODEL_LOAD_LINE` is missing from the original schema but is included because it exists in the examples and Specifications (`GRID_MODEL_LOAD_LINE` is exclusive to the MIDAS CIVIL NX JP version). Also, `VIEWPPORT_GIZMO` in the original schema/example is a typo; the correct Key is `VIEWPORT_GIZMO`.
>
> ⚠️ Checked 2026-08-26 (article id `35996157533977`): The source Examples contain 7 examples — Node/Element/**Property**/ Boundary/Load/**MISC**/View — but the earlier version of this document was missing 2 of them, Property and MISC, so they were added. For the Boundary/Load examples the source lists all fields as `true` (judged to be a problem of the source example itself, as it contradicts the mutually exclusive (ˢ#⁾) footnotes of the table), while the local document follows the existing convention of excerpting only some representative fields (all values are accurate).

### Parameters

#### 1) Node Display — `Argument.NODE` (Object, Optional)

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Node display option group | `NODE` | Object | - | Optional |
| (1) | Node display | `NODE.NODE` | Boolean | false | Optional |
| (2) | Node Number | `NODE.NODE_NUMBER` | Boolean | false | Optional |
| (3) | Node Local Axis | `NODE.NODE_LOCAL_AXIS` | Boolean | false | Optional |
| (4) | Story Name ᴳ⁾ | `NODE.STORY_NAME` | Boolean | false | Optional |

#### 2) Element Display — `Argument.ELEMENT` (Object, Optional)

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 2 | Element display option group | `ELEMENT` | Object | - | Optional |
| (1) | Element Number | `ELEMENT.ELEM_NUMBER` | Boolean | false | Optional |
| (2) | Element number with border | `ELEMENT.ELEM_NUMBER_WITH_BORDER` | Boolean | false | Optional |
| (3) | Element type number | `ELEMENT.ELEM_TYPE_NUMBER` | Boolean | false | Optional |
| (4) | Element type name | `ELEMENT.ELEM_TYPE_NAME` | Boolean | false | Optional |
| (5) | Wall ID ᴳ⁾ | `ELEMENT.WALL_ID` | Boolean | false | Optional |
| (6) | Gap element | `ELEMENT.GAP` | Boolean | false | Optional |
| (7) | Hook element | `ELEMENT.HOOK` | Boolean | false | Optional |
| (8) | Cable | `ELEMENT.CABLE` | Boolean | false | Optional |
| (9) | Local Axis | `ELEMENT.LOCAL_AXIS` | Boolean | false | Optional |
| (10) | Local axis label (when Local Axis is True) | `ELEMENT.LOCAL_AXIS_LABEL` | Boolean | false | Optional |
| (11) | Local Direction | `ELEMENT.LOCAL_DIRECTION` | Boolean | false | Optional |
| (12) | Sub-domain rebar direction | `ELEMENT.SUB_DOMAIN_REBAR_DIRECTION` | Boolean | false | Optional |

#### 3) Property Display — `Argument.PROPERTY` (Object, Optional)

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 3 | Property display option group | `PROPERTY` | Object | - | Optional |
| (1) | Material Number ˢ¹⁾ | `PROPERTY.MATERIAL_NUMBER` | Boolean | false | Optional |
| (2) | Material Name ˢ¹⁾ | `PROPERTY.MATERIAL_NAME` | Boolean | false | Optional |
| (3) | Property Number ˢ¹⁾ | `PROPERTY.PROPERTY_NUMBER` | Boolean | false | Optional |
| (4) | Property Name ˢ¹⁾ | `PROPERTY.PROPERTY_NAME` | Boolean | false | Optional |
| (5) | Section Shape | `PROPERTY.SECTION_SHAPE` | Boolean | false | Optional |
| (6) | Tapered Section Group ˢ¹⁾ | `PROPERTY.TAPERED_SECTION_GROUP` | Boolean | false | Optional |
| (7) | Time-dependent material link ˢ¹⁾ | `PROPERTY.TIME_DEPENDENT_MATERIAL_LINK` | Boolean | false | Optional |
| (8) | Inelastic hinge name ˢ²⁾ | `PROPERTY.INELASTIC_HINGE_NAME` | Boolean | false | Optional |
| (9) | Inelastic hinge symbol ˢ²⁾ | `PROPERTY.INELASTIC_HINGE_SYMBOL` | Boolean | false | Optional |
| (10) | Reinforcement of Sections | `PROPERTY.REINFORCEMENT_OF_SECTIONS` | Boolean | false | Optional |
| (11) | Virtual section local axis | `PROPERTY.VIRTUAL_SECTION_LOCAL_AXIS` | Boolean | false | Optional |

#### 4) Boundary Display — `Argument.GROUP_SELECTION` / `Argument.BOUNDARY`

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 4 | Boundary group selection | `GROUP_SELECTION` | Array[String] | All | Optional |
| 5 | Boundary display option group | `BOUNDARY` | Object | - | Optional |
| (1) | Support ˢ³⁾ | `BOUNDARY.SUPPORT` | Boolean | false | Optional |
| (2) | Support by direction ˢ³⁾ | `BOUNDARY.SUPPORT_BY_DIRECTION` | Boolean | false | Optional |
| (3) | Point spring support ˢ⁴⁾ | `BOUNDARY.POINT_SPRING_SUPPORT` | Boolean | false | Optional |
| (4) | Point spring support (compression/tension) ˢ⁴⁾ | `BOUNDARY.POINT_SPRING_SUPPORT_COMP_TENS` | Boolean | false | Optional |
| (5) | Point spring support (multi-linear) ˢ⁴⁾ | `BOUNDARY.POINT_SPRING_SUPPORT_MULTI_LINEAR` | Boolean | false | Optional |
| (6) | Point spring support by direction ˢ⁴⁾ | `BOUNDARY.POINT_SPRING_SUPPORT_BY_DIRECTION` | Boolean | false | Optional |
| (7) | Point spring support by direction (compression/tension) ˢ⁴⁾ | `BOUNDARY.POINT_SPRING_SUPPORT_BY_DIRECTION_COMP_TENS` | Boolean | false | Optional |
| (8) | Point spring support by direction (multi-linear) ˢ⁴⁾ | `BOUNDARY.POINT_SPRING_SUPPORT_BY_DIRECTION_MULTI_LINEAR` | Boolean | false | Optional |
| (9) | Surface spring support type | `BOUNDARY.SURFACE_SPRING_SUPPORT_TYPE` | Boolean | false | Optional |
| (10) | Surface spring support (linear) | `BOUNDARY.SURFACE_SPRING_SUPPORT_LINEAR` | Boolean | false | Optional |
| (11) | Surface spring support (compression/tension) | `BOUNDARY.SURFACE_SPRING_SUPPORT_COMP_TENS` | Boolean | false | Optional |
| (12) | General spring support | `BOUNDARY.GENERAL_SPRING_SUPPORT` | Boolean | false | Optional |
| (13) | Elastic Link | `BOUNDARY.ELASTIC_LINK` | Boolean | false | Optional |
| (14) | Elastic link local axis (when Elastic Link is True) | `BOUNDARY.ELASTIC_LINK_LOCAL_AXIS` | Boolean | false | Optional |
| (15) | Elastic link type (when Elastic Link is True) | `BOUNDARY.ELASTIC_LINK_TYPE` | Boolean | false | Optional |
| (16) | Elastic link number (when Elastic Link is True) | `BOUNDARY.ELASTIC_LINK_NUMBER` | Boolean | false | Optional |
| (17) | General Link ˢ⁵⁾, ˢ⁶⁾ | `BOUNDARY.GENERAL_LINK` | Boolean | false | Optional |
| (18) | General link number ˢ⁷⁾, ˢ⁸⁾ | `BOUNDARY.GENERAL_LINK_NUMBER` | Boolean | false | Optional |
| (19) | General link local axis ˢ⁵⁾, ˢ⁸⁾ | `BOUNDARY.GENERAL_LINK_LOCAL_AXIS` | Boolean | false | Optional |
| (20) | General link type ˢ⁶⁾, ˢ⁷⁾ | `BOUNDARY.GENERAL_LINK_TYPE` | Boolean | false | Optional |
| (21) | Change general link property | `BOUNDARY.CHANGE_GENERAL_LINK_PROPERTIES` | Boolean | false | Optional |
| (22) | Beam end release symbol ˢ⁹⁾ | `BOUNDARY.BEAM_END_RELEASE_SYMBOL` | Boolean | false | Optional |
| (23) | Beam end release value ˢ⁹⁾ | `BOUNDARY.BEAM_END_RELEASE_DIGIT` | Boolean | false | Optional |
| (24) | Beam end offset symbol | `BOUNDARY.BEAM_END_OFFSET_SYMBOL` | Boolean | false | Optional |
| (25) | Beam end offset value | `BOUNDARY.BEAM_END_OFFSET_DIGIT` | Boolean | false | Optional |
| (26) | Plate end release symbol ˢ¹⁰⁾ | `BOUNDARY.PLATE_END_RELEASE_SYMBOL` | Boolean | false | Optional |
| (27) | Plate end release value ˢ¹⁰⁾ | `BOUNDARY.PLATE_END_RELEASE_DIGIT` | Boolean | false | Optional |
| (28) | Rigid Link | `BOUNDARY.RIGID_LINK` | Boolean | false | Optional |
| (29) | Linear Constraints | `BOUNDARY.LINEAR_CONSTRAINTS` | Boolean | false | Optional |
| (30) | Reaction Position | `BOUNDARY.REACTION_POSITION` | Boolean | false | Optional |
| (31) | Story Diaphragm ᴳ⁾ | `BOUNDARY.STORY_DIAPHRAGM` | Boolean | false | Optional |
| (32) | Diaphragm Disconnect ᴳ⁾ | `BOUNDARY.DIAPHRAGM_DISCONNECT` | Boolean | false | Optional |

#### 5) Load Display — `Argument.LOAD` (Object, Optional)

| No. | Description | Key | Value Type | Default/enum | Required |
|-----|------|-----|-----------|-------------|------|
| 6 | Load display option group | `LOAD` | Object | - | Optional |
| (1) | Select loads by load case | `LOAD.CASE_SELECTION` | Object | All | Optional |
| i. | Load case type (static load: `"ST"`) | `LOAD.CASE_SELECTION.TYPE` | String | - | Required |
| ii. | Load case name | `LOAD.CASE_SELECTION.NAME` | String | - | Required |
| (2) | Load group selection | `LOAD.GROUP_SELECTION` | Array[String] | All | Optional |
| (3) | Load Value | `LOAD.LOAD_VALUE` | Object | - | Optional |
| i. | Display format (`"Default"` / `"Fixed"` / `"Scientific"`) | `LOAD.LOAD_VALUE.FORMAT` | String | - | Required |
| ii. | Decimal places | `LOAD.LOAD_VALUE.PLACE` | Integer | - | Required |
| (4) | Nodal Body Force | `LOAD.NODAL_BODY_FORCE` | Boolean | false | Optional |
| (5) | Nodal Load | `LOAD.NODAL_LOAD` | Boolean | false | Optional |
| (6) | Specified Displacement | `LOAD.SPECIFIED_DISPLACEMENT` | Boolean | false | Optional |
| (7) | Beam Load | `LOAD.BEAM_LOAD` | Boolean | false | Optional |
| (8) | Prestress load | `LOAD.PRESTRESS_LOAD` | Boolean | false | Optional |
| (9) | Pretension load | `LOAD.PRETENSION_LOAD` | Boolean | false | Optional |
| (10) | Floor Load | `LOAD.FLOOR_LOAD` | Boolean | false | Optional |
| (11) | Floor load name | `LOAD.FLOOR_LOAD_NAME` | Boolean | false | Optional |
| (12) | Floor load area | `LOAD.FLOOR_LOAD_AREA` | Boolean | false | Optional |
| (13) | Loading Area Plane ᴳ⁾ | `LOAD.LOADING_AREA_PLANE` | Boolean | false | Optional |
| (14) | Finishing Material Load ᴳ⁾ | `LOAD.FINISHING_MATERIAL_LOAD` | Boolean | false | Optional |
| (15) | Pressure Load | `LOAD.PRESSURE_LOAD` | Boolean | false | Optional |
| (16) | Area Pressure Loads | `LOAD.AREA_PRESSURE_LOADS` | Boolean | false | Optional |
| (17) | Plane Load | `LOAD.PLANE_LOAD` | Boolean | false | Optional |
| (18) | Plane load name | `LOAD.PLANE_LOAD_NAME` | Boolean | false | Optional |
| (19) | Nodal Temperature | `LOAD.NODAL_TEMPERATURE` | Boolean | false | Optional |
| (20) | Element Temperature | `LOAD.ELEMENT_TEMPERATURE` | Boolean | false | Optional |
| (21) | Temperature Gradient | `LOAD.TEMPERATURE_GRADIENT` | Boolean | false | Optional |
| (22) | Beam section temperature | `LOAD.BEAM_SECTION_TEMPERATURE` | Boolean | false | Optional |
| (23) | Tendon prestress | `LOAD.TENDON_PRESTRESS` | Boolean | false | Optional |
| (24) | Wind Load ᴳ⁾ | `LOAD.WIND_LOAD` | Boolean | false | Optional |
| (25) | Area Wind Pressure ᴳ⁾ | `LOAD.AREA_WIND_PRESSURE` | Boolean | false | Optional |
| (26) | Area wind pressure name ᴳ⁾ | `LOAD.AREA_WIND_PRESSURE_NAME` | Boolean | false | Optional |
| (27) | Beam Wind Pressure ᴳ⁾ | `LOAD.BEAM_WIND_PRESSURE` | Boolean | false | Optional |
| (28) | Nodal Wind Pressure ᴳ⁾ | `LOAD.NODAL_WIND_PRESSURE` | Boolean | false | Optional |
| (29) | Function Wind Pressure ᴳ⁾ | `LOAD.FUNCTION_WIND_PRESSURE` | Boolean | false | Optional |
| (30) | Function wind pressure name ᴳ⁾ | `LOAD.FUNCTION_WIND_PRESSURE_NAME` | Boolean | false | Optional |
| (31) | Seismic Earth Pressure ᴳ⁾ | `LOAD.SEISMIC_EARTH_PRESSURE` | Boolean | false | Optional |
| (32) | Static Earth Pressure ᴳ⁾ | `LOAD.STATIC_EARTH_PRESSURE` | Boolean | false | Optional |
| (33) | Seismic Load ᴳ⁾ | `LOAD.SEISMIC_LOAD` | Boolean | false | Optional |
| (34) | Dynamic nodal loads | `LOAD.DYNAMIC_NODAL_LOAD` | Boolean | false | Optional |
| (35) | Multiple Support Excitation | `LOAD.MULTIPLE_SUPPORT_EXCITATION` | Boolean | false | Optional |
| (36) | Multiple support excitation function name | `LOAD.MULTIPLE_SUPPORT_EXCITATION_FUNCTION_NAME` | Boolean | false | Optional |
| (37) | X direction (when the excitation function name is True) | `LOAD.DIR_X` | Boolean | false | Optional |
| (38) | Y direction (when the excitation function name is True) | `LOAD.DIR_Y` | Boolean | false | Optional |
| (39) | Z direction (when the excitation function name is True) | `LOAD.DIR_Z` | Boolean | false | Optional |

#### 6) Miscellaneous Display — `Argument.MISC` (Object, Optional)

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 7 | Misc display option group | `MISC` | Object | - | Optional |
| (1) | Nodal Mass | `MISC.NODAL_MASS` | Boolean | false | Optional |
| (2) | Load to Mass | `MISC.LOAD_TO_MASS` | Boolean | false | Optional |
| (3) | Tendon profile name | `MISC.TENDON_PROFILE_NAMES` | Boolean | false | Optional |
| (4) | Tendon profile points | `MISC.TENDON_PROFILE_POINT` | Boolean | false | Optional |
| (5) | Initial force for geometric stiffness | `MISC.INITIAL_FORCES_FOR_GEOMETRIC_STIFFNESS` | Boolean | false | Optional |
| (6) | Settlement Group | `MISC.SETTLEMENT_GROUP` | Boolean | false | Optional |
| (7) | Settlement group value (when Settlement Group is True) | `MISC.SETTLEMENT_GROUP_VALUE` | Boolean | false | Optional |
| (8) | Heat of hydration values | `MISC.HEAT_OF_HYDRATION_VALUE` | Boolean | false | Optional |
| (9) | Heat of hydration function name | `MISC.HEAT_OF_HYDRATION_FUNC_NAME` | Boolean | false | Optional |
| (10) | Heat of hydration element convection boundary | `MISC.HEAT_OF_HYDRATION_ELEMENT_CONVECTION_BOUNDARY` | Boolean | false | Optional |
| (11) | Heat of hydration prescribed temperature | `MISC.HEAT_OF_HYDRATION_PRESCRIBED_TEMPERATURE` | Boolean | false | Optional |
| (12) | Heat of hydration Heat Source | `MISC.HEAT_OF_HYDRATION_HEAT_SOURCE` | Boolean | false | Optional |
| (13) | Heat of hydration pipe cooling element | `MISC.HEAT_OF_HYDRATION_PIPE_COOLING_ELEMENT` | Boolean | false | Optional |
| (14) | Grid Model Load Line ᴶ⁾ | `MISC.GRID_MODEL_LOAD_LINE` | Boolean | false | Optional |

#### 7) View Display — `Argument.VIEW` (Object, Optional)

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 8 | View display option group | `VIEW` | Object | - | Optional |
| (1) | UCS Axis | `VIEW.UCS_AXIS` | Boolean | false | Optional |
| (2) | Dynamic view control (Viewport Gizmo) | `VIEW.VIEWPORT_GIZMO` | Boolean | false | Optional |
| (3) | View Point | `VIEW.VIEW_POINT` | Boolean | false | Optional |
| (4) | Description | `VIEW.DESCRIPTION` | String | Blank | Optional |
| (5) | Label Orientation | `VIEW.LABEL_ORIENTATION` | Integer | 0 | Optional |

> **Footnotes**
> - ˢ#⁾ : Mutually exclusive options. Only one can be selected within the same `#` group.
> - ᴳ⁾ : MIDAS GEN NX only
> - ᴶ⁾ : MIDAS CIVIL NX JP version only

### Request / Response JSON

**POST Request Body — Node Display**

```json
{
  "Argument": {
    "NODE": {
      "NODE": false,
      "NODE_NUMBER": false,
      "STORY_NAME": false,
      "NODE_LOCAL_AXIS": false
    }
  }
}
```

**POST Request Body — Element Display**

```json
{
  "Argument": {
    "ELEMENT": {
      "ELEM_NUMBER": true,
      "ELEM_NUMBER_WITH_BORDER": true,
      "ELEM_TYPE_NUMBER": true,
      "ELEM_TYPE_NAME": true,
      "WALL_ID": true,
      "GAP": true,
      "HOOK": true,
      "CABLE": true,
      "LOCAL_AXIS": true,
      "LOCAL_AXIS_LABEL": true,
      "LOCAL_DIRECTION": true,
      "SUB_DOMAIN_REBAR_DIRECTION": true
    }
  }
}
```

**POST Request Body — Property Display**

```json
{
  "Argument": {
    "PROPERTY": {
      "MATERIAL_NUMBER": true,
      "MATERIAL_NAME": true,
      "PROPERTY_NUMBER": true,
      "PROPERTY_NAME": true,
      "SECTION_SHAPE": true,
      "TAPERED_SECTION_GROUP": true,
      "TIME_DEPENDENT_MATERIAL_LINK": true,
      "INELASTIC_HINGE_NAME": true,
      "INELASTIC_HINGE_SYMBOL": true,
      "REINFORCEMENT_OF_SECTIONS": true,
      "VIRTUAL_SECTION_LOCAL_AXIS": true
    }
  }
}
```

**POST Request Body — Boundary Display**

```json
{
  "Argument": {
    "GROUP_SELECTION": ["Bndr Group 1"],
    "BOUNDARY": {
      "SUPPORT": true,
      "SUPPORT_BY_DIRECTION": true,
      "POINT_SPRING_SUPPORT": true,
      "ELASTIC_LINK": true,
      "ELASTIC_LINK_LOCAL_AXIS": true,
      "GENERAL_LINK": true,
      "RIGID_LINK": true,
      "REACTION_POSITION": true,
      "STORY_DIAPHRAGM": true,
      "DIAPHRAGM_DISCONNECT": true
    }
  }
}
```

**POST Request Body — Load Display**

```json
{
  "Argument": {
    "LOAD": {
      "CASE_SELECTION": {
        "TYPE": "st",
        "NAME": "DL"
      },
      "GROUP_SELECTION": ["Load Group 1", "Load Group 2", "Load Group 3"],
      "LOAD_VALUE": {
        "FORMAT": "Fixed",
        "PLACE": 1
      },
      "NODAL_LOAD": true,
      "BEAM_LOAD": true,
      "PRESSURE_LOAD": true,
      "WIND_LOAD": true,
      "SEISMIC_LOAD": true
    }
  }
}
```

**POST Request Body — MISC Display**

```json
{
  "Argument": {
    "MISC": {
      "NODAL_MASS": true,
      "LOAD_TO_MASS": true,
      "TENDON_PROFILE_NAMES": true,
      "TENDON_PROFILE_POINT": true,
      "INITIAL_FORCES_FOR_GEOMETRIC_STIFFNESS": true,
      "SETTLEMENT_GROUP": true,
      "SETTLEMENT_GROUP_VALUE": true,
      "HEAT_OF_HYDRATION_VALUE": true,
      "HEAT_OF_HYDRATION_FUNC_NAME": true,
      "HEAT_OF_HYDRATION_ELEMENT_CONVECTION_BOUNDARY": true,
      "HEAT_OF_HYDRATION_PRESCRIBED_TEMPERATURE": true,
      "HEAT_OF_HYDRATION_HEAT_SOURCE": true,
      "HEAT_OF_HYDRATION_PIPE_COOLING_ELEMENT": true,
      "GRID_MODEL_LOAD_LINE": true
    }
  }
}
```

**POST Request Body — View Display**

```json
{
  "Argument": {
    "VIEW": {
      "UCS_AXIS": true,
      "VIEWPORT_GIZMO": true,
      "VIEW_POINT": true,
      "DESCRIPTION": "Test",
      "LABEL_ORIENTATION": 15
    }
  }
}
```

**POST Response Body**

```json
{
  "DISPLAY": "Display settings updated."
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 요소 표시 항목 + 하중 표시 + 뷰 옵션 설정 ────────────────
payload = {
    "Argument": {
        "ELEMENT": {
            "ELEM_NUMBER": True,          # 요소 번호 표시
            "ELEM_TYPE_NAME": True,       # 요소 타입 이름 표시
            "LOCAL_AXIS": True,           # 국부좌표축 표시
            "LOCAL_AXIS_LABEL": True      # 국부축 라벨(LOCAL_AXIS가 True일 때)
        },
        "LOAD": {
            "CASE_SELECTION": {"TYPE": "st", "NAME": "DL"},   # 정적하중 케이스
            "GROUP_SELECTION": ["Load Group 1"],              # 표시할 하중 그룹
            "LOAD_VALUE": {"FORMAT": "Fixed", "PLACE": 1},    # 고정 소수점 1자리
            "NODAL_LOAD": True,           # 절점 하중 표시
            "BEAM_LOAD": True             # 보 하중 표시
        },
        "VIEW": {
            "UCS_AXIS": True,             # UCS 축 표시
            "VIEWPORT_GIZMO": True,       # 동적 뷰 제어 기즈모
            "LABEL_ORIENTATION": 15       # 라벨 방향(각도)
        }
    }
}
resp = requests.post(f"{BASE_URL}/view/DISPLAY", json=payload, headers=HEADERS)
print("POST:", resp.status_code, resp.json())
```

<!-- om-fields:35996157533977 -->
**Additional fields from the OM source — Display ([35996157533977](https://support.midasuser.com/hc/en-us/articles/35996157533977))**

Rows of the official article's Specifications table that were missing from the section above, copied as in the source.

Keys present only in the Schema/request example (may include typos from the source): `STATIC_EARTH_PRESSRUE`

<!-- /om-fields -->


---

## 7. `/view/RESULTGRAPHIC` — Result Graphic<a id="view-resultgraphic"></a>

> **Function:** Controls how analysis results such as reactions, displacements, beam diagrams, plane/plate stresses and solid stresses are displayed graphically in the model window. Along with the current result mode (`CURRENT_MODE`), load case/combination (`LOAD_CASE_COMB`) and components (`COMPONENTS`), detailed settings such as Contour, Values, Legend, Deform, display options, symmetric mirror, cutting diagram/plane, applied loads and IsoSurface are configured under the `TYPE_OF_DISPLAY` object. This endpoint is `POST`-only.

> The parameters for each result mode (`CURRENT_MODE`) and 33 request examples (including 5 heat of hydration result modes) are in [chapter 302](.././302_VIEW_ResultGraphic.md).

### Input URI

```
{base url}/view/RESULTGRAPHIC
```

### Active Methods

`POST`

### JSON Schema

```json
{
  "RESULTGRAPHIC": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "ArgumentSchema",
    "type": "object",
    "properties": {
      "Argument": {
        "type": "object",
        "properties": {
          "TYPE_OF_DISPLAY": {
            "type": "object",
            "description": "TypeofDisplay",
            "properties": {
              "CONTOUR": {
                "type": "object",
                "description": "ContourDetails",
                "properties": {
                  "OPT_CHECK": { "type": "boolean", "description": "ControltheTypeofDisplay" },
                  "NUM_OF_COLOR": { "type": "integer", "description": "SelecttheNumberofColortoDrawtheContour" },
                  "COLOR_TYPE": {
                    "type": "string",
                    "description": "SelecttheTypeofColors",
                    "enum": ["vrgb", "rgb", "brg", "grayscaled"]
                  },
                  "OPTIONS": {
                    "type": "object",
                    "description": "SpecifyOptionsforContourRepresentation",
                    "properties": {
                      "CONTOUR_FILL": { "type": "boolean", "description": "SelecttheTypeofFill" },
                      "GRADIENT_FILL": { "type": "boolean", "description": "GradientFill" }
                    }
                  }
                }
              },
              "VALUES": {
                "type": "object",
                "description": "ValuesOutputDetails",
                "properties": {
                  "OPT_CHECK": { "type": "boolean", "description": "ControltheTypeofDisplay" },
                  "VALUE_EXP": { "type": "boolean", "description": "SelectExponentialorFixedValue" },
                  "DECIMAL_PT": { "type": "integer", "description": "SelecttheNumberofDecimalPlacestoDisplay" },
                  "SET_ORIENT": { "type": "integer", "description": "SetstheOrientationoftheValue" },
                  "MINMAX_ONLY": {
                    "type": "object",
                    "description": "Enable'MinMaxOnly'",
                    "properties": {
                      "MAXMIN": {
                        "type": "string",
                        "description": "MinMaxTypeofValues",
                        "enum": ["Min&Max", "AbsMax", "Max", "Min"]
                      },
                      "LIMIT_SCALE": { "type": "integer", "description": "LimitScale" }
                    }
                  }
                }
              },
              "LEGEND": {
                "type": "object",
                "description": "LegendDetails",
                "properties": {
                  "OPT_CHECK": { "type": "boolean", "description": "ControltheTypeofDisplay" },
                  "POSITION": {
                    "type": "string",
                    "description": "Positionofthelegendinthedisplaywindow",
                    "enum": ["right", "left"]
                  },
                  "VALUE_EXP": { "type": "boolean", "description": "SelectExponentialorFixedValue" },
                  "DECIMAL_PT": { "type": "integer", "description": "SelecttheNumberofDecimalPlacestoDisplay" }
                }
              },
              "DEFORM": {
                "type": "object",
                "description": "DeformationDetails",
                "properties": {
                  "OPT_CHECK": { "type": "boolean", "description": "ControltheTypeofDisplay" },
                  "SCALE_FACTOR": { "type": "number", "description": "DeformationScaleFactor" },
                  "REAL_DEFORM": { "type": "boolean", "description": "DeformationType" },
                  "REL_DISP": { "type": "boolean", "description": "RelativeDeformation" },
                  "REAL_DISP": { "type": "boolean", "description": "RealStructuralDeformation" }
                }
              },
              "DISP_OPT": {
                "type": "object",
                "description": "DisplayOptionDetails",
                "properties": {
                  "OPT_CHECK": { "type": "boolean", "description": "ControltheTypeofDisplay" },
                  "ELEMENT_CENTER": { "type": "boolean", "description": "PlaceContourinElementCenter" },
                  "VALUE_MAX": { "type": "boolean", "description": "SelectShowingValuesofMaximumorElementCenter" }
                }
              },
              "MIRRORED": {
                "type": "object",
                "description": "SymmetricModelMirrorDetail",
                "properties": {
                  "OPT_CHECK": { "type": "boolean", "description": "ControltheTypeofDisplay" },
                  "MIRROR_BY_1": {
                    "type": "object",
                    "description": "MirrorByHalfModel",
                    "properties": {
                      "DIRECTION": {
                        "type": "string",
                        "description": "MirrorByDirection(Half)",
                        "enum": ["XY", "YZ", "XZ"]
                      },
                      "OFFSET": { "type": "number", "description": "MirrorByOffsetDistance(Half)" }
                    }
                  },
                  "MIRROR_BY_2": {
                    "type": "object",
                    "description": "MirrorByHalfModel",
                    "properties": {
                      "DIRECTION": {
                        "type": "string",
                        "description": "MirrorByDirection(Quarter)",
                        "enum": ["XY", "YZ", "XZ"]
                      },
                      "OFFSET": { "type": "number", "description": "MirrorByOffsetDistance(Quarter)" }
                    }
                  }
                }
              },
              "CUTTING_DIAGRAM": {
                "type": "object",
                "description": "CuttingDiagram",
                "properties": {
                  "OPT_CHECK": { "type": "boolean", "description": "ControltheTypeofDisplay" },
                  "CUTTING_MODE": {
                    "type": "string",
                    "description": "CuttingDiagramMode",
                    "enum": ["line", "plane"]
                  },
                  "CUTTING_NAME": {
                    "type": "array",
                    "description": "SelectCuttingLineorPlane",
                    "items": { "type": "string" }
                  },
                  "NORMAL_TO_PLANE": { "type": "boolean", "description": "DisplaytheGraphDirectionOptionofPlateElements" },
                  "SCALE_FACTOR": { "type": "number", "description": "ScaleFactorforDiagramOutputRatio" },
                  "REVERSE": { "type": "boolean", "description": "ExpresstheDiagramintheReverseDirection" },
                  "VALUE_OUTPUT": { "type": "boolean", "description": "ProducetheOutputinValues" },
                  "MINMAX_ONLY": { "type": "boolean", "description": "ShowonlytheMaximumandMinimumvalues" }
                }
              },
              "CUTTING_PLANE": {
                "type": "object",
                "description": "CuttingPlaneDetailDialog",
                "properties": {
                  "OPT_CHECK": { "type": "boolean", "description": "ControltheTypeofDisplay" },
                  "PLANE_NAME": {
                    "type": "array",
                    "description": "SelecttheCuttingPlanes",
                    "items": { "type": "string" }
                  },
                  "FREE_EDGE": { "type": "boolean", "description": "DrawtheOutlineOption" }
                }
              },
              "APPLIED_LOADS": {
                "type": "object",
                "description": "AppliedLoads(MovingLoadTracerDetail)",
                "properties": {
                  "OPT_CHECK": { "type": "boolean", "description": "ControltheTypeofDisplay" },
                  "SCALE_FACTOR": { "type": "number", "description": "LoadScaleFactor" },
                  "OPT_LOAD_VALUES": { "type": "boolean", "description": "ShowLoadValues" },
                  "VALUE_TYPE": {
                    "type": "string",
                    "description": "SelecttheValueOutputType",
                    "enum": ["Exponential", "Fixed"]
                  },
                  "VALUE_DECIMAL_PT": { "type": "integer", "description": "ValueOutputDecimalPoint" }
                }
              },
              "ISO_SURFACE": {
                "type": "object",
                "description": "IsoSurfaceDetailDialog",
                "properties": {
                  "OPT_CHECK": { "type": "boolean", "description": "ControltheTypeofDisplay" },
                  "DRAW_POLYLINE": { "type": "boolean", "description": "DrawPolygonOutline" },
                  "TRANSPARENCY": { "type": "number", "description": "Transparent(ScreenOnly)" },
                  "FREE_EDGE": { "type": "boolean", "description": "Outline(highlight)theSolidElementMode" },
                  "VALUE_MODE": {
                    "type": "object",
                    "description": "SelecttheValuestobeDisplayedforStress",
                    "properties": {
                      "VALUE_TYPE": {
                        "type": "string",
                        "enum": ["relative", "values"],
                        "description": "IsoSurfaceValuesType"
                      },
                      "VALUE": {
                        "type": "array",
                        "items": { "type": "number" },
                        "description": "IsoSurfaceValues"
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

> **Note:** The JSON Schema above defines only the children of `Argument.TYPE_OF_DISPLAY` in detail. In an actual request, top-level keys for specifying the result mode (`CURRENT_MODE`, `LOAD_CASE_COMB`, `COMPONENTS`, `DISPLAY_OPTIONS`, `OPTIONS`, `OUTPUT_SECT_LOCATION`, etc.) are passed together with `TYPE_OF_DISPLAY`. The available keys differ for each result item (mode), so refer to the manual for that item. Also, the Specifications define additional `TYPE_OF_DISPLAY` child keys not in the schema (`UNDEFORMED`, `ARROW_SCALE_FACTOR`, `OPT_CUR_STEP_DISPLACEMENT`, etc.), and all of them are included in the parameter table below.

### Parameters

#### 1) Type of Display — `Argument.TYPE_OF_DISPLAY` (Object, Optional)

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Type of Display | `TYPE_OF_DISPLAY` | Object | System | Optional |
| (1) | Contour Details | `TYPE_OF_DISPLAY.CONTOUR` | Object | - | Optional |
| (2) | Values Output Details | `TYPE_OF_DISPLAY.VALUES` | Object | - | Optional |
| (3) | Legend Details | `TYPE_OF_DISPLAY.LEGEND` | Object | - | Optional |
| (4) | Deformation Details | `TYPE_OF_DISPLAY.DEFORM` | Object | - | Optional |
| (5) | Display Option Details | `TYPE_OF_DISPLAY.DISP_OPT` | Object | - | Optional |
| (6) | Symmetric Model Mirror | `TYPE_OF_DISPLAY.MIRRORED` | Object | - | Optional |
| (7) | Cutting Diagram | `TYPE_OF_DISPLAY.CUTTING_DIAGRAM` | Object | - | Optional |
| (8) | Cutting Plane Detail | `TYPE_OF_DISPLAY.CUTTING_PLANE` | Object | - | Optional |
| (9) | Applied Loads (moving load tracer) | `TYPE_OF_DISPLAY.APPLIED_LOADS` | Object | - | Optional |
| (10) | IsoSurface Detail | `TYPE_OF_DISPLAY.ISO_SURFACE` | Object | - | Optional |
| (11) | Display Undeformed Shape | `TYPE_OF_DISPLAY.UNDEFORMED` | Object | - | Optional |
| (12) | Arrow Scale Factor | `TYPE_OF_DISPLAY.ARROW_SCALE_FACTOR` | Number | 1 | Optional |
| (13) | Current step displacement | `TYPE_OF_DISPLAY.OPT_CUR_STEP_DISPLACEMENT` | Boolean | false | Optional |
| (14) | Stage/step real displacement | `TYPE_OF_DISPLAY.OPT_STAGE_STEP_REAL_DISPLACEMENT` | Boolean | false | Optional |
| (15) | Include camber displacement | `TYPE_OF_DISPLAY.OPT_INCLUDING_CAMBER_DISPLACEMENT` | Boolean | false | Optional |
| (16) | Current Step Force | `TYPE_OF_DISPLAY.OPT_CUR_STEP_FORCE` | Boolean | false | Optional |
| (17) | Yield Point | `TYPE_OF_DISPLAY.YIELD_POINT` | Object | - | Optional |
| (18) | Include Impact Factor | `TYPE_OF_DISPLAY.OPT_INCLUDE_IMPACT_FACTOR` | Boolean | false | Optional |
| (19) | Mode Shape | `TYPE_OF_DISPLAY.MODE_SHAPE` | Object | - | Optional |
| (20) | Scale Factor | `TYPE_OF_DISPLAY.SCALE_FACTOR` | Number | 1 | Optional |
| (21) | 3rd-order (Cubic) Interpolation | `TYPE_OF_DISPLAY.OPT_CUBIC_INTERPOLATION` | Boolean | false | Optional |
| (22) | 3rd-order (Cubic) Interpolation Factor | `TYPE_OF_DISPLAY.CUBIC_INTERPOLATION_FACTOR` | Number | 0.5 | Optional |

#### 2) Contour Details — `TYPE_OF_DISPLAY.CONTOUR`

| No. | Description | Key | Value Type | Default/enum | Required |
|-----|------|-----|-----------|-------------|------|
| 1 | Contour details | `CONTOUR` | Object | - | Optional |
| (1) | Display type control (show: true / hide: false) | `CONTOUR.OPT_CHECK` | Boolean | false | Optional |
| (2) | Number of contour colors (6 / 12 / 18 / 24) | `CONTOUR.NUM_OF_COLOR` | Integer | 12 | Optional |
| (3) | Color type (V→R→G→B: `"vrgb"`, R→G→B: `"rgb"`, R→B→G: `"rbg"`, Gray Scaled: `"gray scaled"`) | `CONTOUR.COLOR_TYPE` | String | `"vrgb"` | Optional |
| (4) | Contour representation options | `CONTOUR.OPTIONS` | Object | - | Optional |
| i. | Fill method (Contour Fill: true / lines only: false) | `CONTOUR.OPTIONS.CONTOUR_FILL` | Boolean | true | Optional |
| ii. | Gradient fill (when `CONTOUR_FILL` is true) | `CONTOUR.OPTIONS.GRADIENT_FILL` | Boolean | false | Optional |

> Schema `enum` values: `COLOR_TYPE` = `["vrgb", "rgb", "brg", "grayscaled"]` (differs from the Specifications notation; the Specifications values are `"vrgb"`/`"rgb"`/`"rbg"`/`"gray scaled"`).

#### 3) Values Output Details — `TYPE_OF_DISPLAY.VALUES`

| No. | Description | Key | Value Type | Default/enum | Required |
|-----|------|-----|-----------|-------------|------|
| 1 | Values output details | `VALUES` | Object | - | Optional |
| (1) | Display type control (show: true / hide: false) | `VALUES.OPT_CHECK` | Boolean | false | Optional |
| (2) | Exponential/fixed notation (exponential: true / fixed: false) | `VALUES.VALUE_EXP` | Boolean | false | Optional |
| (3) | Decimal places | `VALUES.DECIMAL_PT` | Integer | 0 | Optional |
| (4) | Value orientation (0~180, in increments of 15) | `VALUES.SET_ORIENT` | Integer | 0 | Optional |
| (5) | Enable "MinMax Only" | `VALUES.MINMAX_ONLY` | Object | - | Optional |
| i. | MinMax type (Min.&Max.: `"Min & Max"`, Abs Max.: `"Abs Max"`, Max: `"Max"`, Min: `"Min"`) | `VALUES.MINMAX_ONLY.MAXMIN` | String | `"Min & Max"` | Optional |
| ii. | Limit Scale (0~100) | `VALUES.MINMAX_ONLY.LIMIT_SCALE` | Integer | 0 | Optional |

> Schema `enum` values: `MAXMIN` = `["Min&Max", "AbsMax", "Max", "Min"]`.

#### 4) Legend Details — `TYPE_OF_DISPLAY.LEGEND`

| No. | Description | Key | Value Type | Default/enum | Required |
|-----|------|-----|-----------|-------------|------|
| 1 | Legend details | `LEGEND` | Object | - | Optional |
| (1) | Display type control (show: true / hide: false) | `LEGEND.OPT_CHECK` | Boolean | false | Optional |
| (2) | Legend position (right: `"right"`, left: `"left"`) | `LEGEND.POSITION` | String | `"left"` | Optional |
| (3) | Exponential/fixed notation (exponential: true / fixed: false) | `LEGEND.VALUE_EXP` | Boolean | true | Optional |
| (4) | Decimal places (when `VALUE_EXP` is false) | `LEGEND.DECIMAL_PT` | Integer | 0 | Optional |

#### 5) Deformation Details — `TYPE_OF_DISPLAY.DEFORM`

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Deformation details | `DEFORM` | Object | - | Optional |
| (1) | Display type control (show: true / hide: false) | `DEFORM.OPT_CHECK` | Boolean | false | Optional |
| (2) | Deformation scale factor (magnify/reduce displacements) | `DEFORM.SCALE_FACTOR` | Number | 0 | Optional |
| (3) | Deformation type (Real Deform.: true / Nodal Deform: false) | `DEFORM.REAL_DEFORM` | Boolean | false | Optional |
| (4) | Relative Deformation | `DEFORM.REL_DISP` | Boolean | false | Optional |
| (5) | Real structural deformation (show without scaling: true / auto scale: false) | `DEFORM.REAL_DISP` | Boolean | false | Optional |

#### 6) Display Option Details — `TYPE_OF_DISPLAY.DISP_OPT`

| No. | Description | Key | Value Type | Default | Required |
|-----|------|-----|-----------|--------|------|
| 1 | Display option details | `DISP_OPT` | Object | - | Optional |
| (1) | Display type control (show: true / hide: false) | `DISP_OPT.OPT_CHECK` | Boolean | false | Optional |
| (2) | Place contour at element center (show: true / hide: false) | `DISP_OPT.ELEMENT_CENTER` | Boolean | false | Optional |
| (3) | Show maximum value or element center value (maximum: true / element center: false) | `DISP_OPT.VALUE_MAX` | Boolean | false | Optional |

#### 7) Symmetric Model Mirror Detail — `TYPE_OF_DISPLAY.MIRRORED`

| No. | Description | Key | Value Type | Default/enum | Required |
|-----|------|-----|-----------|-------------|------|
| 1 | Symmetric model mirror details | `MIRRORED` | Object | - | Optional |
| (1) | Display type control (show: true / hide: false) | `MIRRORED.OPT_CHECK` | Boolean | false | Optional |
| (2) | Half model mirror (Half) | `MIRRORED.MIRROR_BY_1` | Object | - | Required |
| i. | Mirror direction (Half) (XY-Plane at Z: `"XY"`, YZ-Plane at X: `"YZ"`, XZ-Plane at Y: `"XZ"`) | `MIRRORED.MIRROR_BY_1.DIRECTION` | String | - | Required |
| ii. | Mirror offset distance (Half) | `MIRRORED.MIRROR_BY_1.OFFSET` | Number | - | Required |
| (3) | 1/4 model mirror (Quarter) | `MIRRORED.MIRROR_BY_2` | Object | - | Optional |
| i. | Mirror direction (Quarter) (`"XY"` / `"YZ"` / `"XZ"`) | `MIRRORED.MIRROR_BY_2.DIRECTION` | String | - | Required |
| ii. | Mirror offset distance (Quarter) | `MIRRORED.MIRROR_BY_2.OFFSET` | Number | - | Required |

#### 8) Cutting Diagram — `TYPE_OF_DISPLAY.CUTTING_DIAGRAM`

| No. | Description | Key | Value Type | Default/enum | Required |
|-----|------|-----|-----------|-------------|------|
| 1 | Cutting diagram | `CUTTING_DIAGRAM` | Object | - | Optional |
| (1) | Display type control (show: true / hide: false) | `CUTTING_DIAGRAM.OPT_CHECK` | Boolean | false | Optional |
| (2) | Cutting mode (Cutting Line: `"line"`, Cutting Plane: `"plane"`) | `CUTTING_DIAGRAM.CUTTING_MODE` | String | `"line"` | Optional |
| (3) | Cutting line/plane selection (name of a defined Cutting Line ᶜᵁᵀᴸ⁾, or a Current UCS plane `"XY"`/`"XZ"`/`"YZ"`, or the unique key of a named plane db/NPLN) | `CUTTING_DIAGRAM.CUTTING_NAME` | Array[String] | - | Required |
| (4) | Plate element graph direction option (normal: true / in-plane: false) | `CUTTING_DIAGRAM.NORMAL_TO_PLANE` | Boolean | true | Optional |
| (5) | Diagram output scale factor | `CUTTING_DIAGRAM.SCALE_FACTOR` | Number | 0 | Optional |
| (6) | Reverse diagram (Reverse: true / Normal: false) | `CUTTING_DIAGRAM.REVERSE` | Boolean | false | Optional |
| (7) | Output as values (on: true / off: false) | `CUTTING_DIAGRAM.VALUE_OUTPUT` | Boolean | false | Optional |
| (8) | Show max/min values only (when `VALUE_OUTPUT` is true) | `CUTTING_DIAGRAM.MINMAX_ONLY` | Boolean | false | Optional |

> ᶜᵁᵀᴸ⁾ : A cutting line defined with the Cutting Line Function (db/CUTL).

#### 9) Cutting Plane Detail Dialog — `TYPE_OF_DISPLAY.CUTTING_PLANE`

| No. | Description | Key | Value Type | Default/enum | Required |
|-----|------|-----|-----------|-------------|------|
| 1 | Cutting plane details | `CUTTING_PLANE` | Object | - | Optional |
| (1) | Display type control (show: true / hide: false) | `CUTTING_PLANE.OPT_CHECK` | Boolean | false | Optional |
| (2) | Cutting plane selection (Current UCS x-y: `"XY"`, x-z: `"XZ"`, y-z: `"YZ"`, or the unique key of a named plane db/NPLN) | `CUTTING_PLANE.PLANE_NAME` | Array[String] | - | Required |
| (3) | Outline drawing option (Free Edge: true / Free Face: false) | `CUTTING_PLANE.FREE_EDGE` | Boolean | true | Optional |

#### 10) Applied Loads (Moving Load Tracer Detail) — `TYPE_OF_DISPLAY.APPLIED_LOADS`

| No. | Description | Key | Value Type | Default/enum | Required |
|-----|------|-----|-----------|-------------|------|
| 1 | Applied loads (moving load tracer) details | `APPLIED_LOADS` | Object | - | Optional |
| (1) | Display type control (show: true / hide: false) | `APPLIED_LOADS.OPT_CHECK` | Boolean | false | Optional |
| (2) | Load scale factor | `APPLIED_LOADS.SCALE_FACTOR` | Number | 0 | Optional |
| (3) | Show load values (on: true / off: false) | `APPLIED_LOADS.OPT_LOAD_VALUES` | Boolean | false | Optional |
| (4) | Value output type (when `OPT_LOAD_VALUES` is true — exponential: `"Exponential"`, fixed: `"Fixed"`) | `APPLIED_LOADS.VALUE_TYPE` | String | `"Exponential"` | Optional |
| (5) | Value output decimal places (when `OPT_LOAD_VALUES` is true, 0 or more) | `APPLIED_LOADS.VALUE_DECIMAL_PT` | Integer | 0 | Optional |

#### 11) IsoSurface Detail Dialog — `TYPE_OF_DISPLAY.ISO_SURFACE`

| No. | Description | Key | Value Type | Default/enum | Required |
|-----|------|-----|-----------|-------------|------|
| 1 | IsoSurface details | `ISO_SURFACE` | Object | - | Optional |
| (1) | Display type control (show: true / hide: false) | `ISO_SURFACE.OPT_CHECK` | Boolean | false | Optional |
| (2) | Draw polygon outline (on: true / off: false) | `ISO_SURFACE.DRAW_POLYLINE` | Boolean | false | Optional |
| (3) | Transparency (screen only, max 255 / min 0) | `ISO_SURFACE.TRANSPARENCY` | Number | 255 | Optional |
| (4) | Highlight solid element outline (Free Face: true / Free Edge: false) | `ISO_SURFACE.FREE_EDGE` | Boolean | true | Optional |
| (5) | Stress display value selection | `ISO_SURFACE.VALUE_MODE` | Object | - | Optional |
| i. | IsoSurface value type (Relative: `"relative"`, Values: `"values"`) | `ISO_SURFACE.VALUE_MODE.VALUE_TYPE` | String | `"relative"` | Optional |
| ii. | IsoSurface value (Relative Type: max 1 / min 0) | `ISO_SURFACE.VALUE_MODE.VALUE` | Array[Number] | - | Required |

### Request / Response JSON

**POST Request Body — Contour Details (Beam Diagram Result)**

```json
{
  "Argument": {
    "CURRENT_MODE": "beamdiagrams",
    "LOAD_CASE_COMB": {
      "TYPE": "ST",
      "NAME": "DL"
    },
    "COMPONENTS": {
      "PART": "total",
      "COMP": "Fx"
    },
    "DISPLAY_OPTIONS": {
      "FIDELITY": "Exact",
      "FILL": "line",
      "SCALE": 1.0
    },
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 6,
        "COLOR_TYPE": "rgb",
        "OPTIONS": {
          "GRADIENT_FILL": false,
          "CONTOUR_FILL": false
        }
      }
    },
    "OUTPUT_SECT_LOCATION": {
      "OPT_I": true,
      "OPT_CENTER_MID": true,
      "OPT_J": true
    }
  }
}
```

**POST Request Body — Values Output Details (Reaction Result)**

```json
{
  "Argument": {
    "CURRENT_MODE": "reactionforces/moments",
    "LOAD_CASE_COMB": {
      "TYPE": "ST",
      "NAME": "DL"
    },
    "COMPONENTS": {
      "COMP": "Fxyz",
      "OPT_LOCAL_CHECK": true
    },
    "TYPE_OF_DISPLAY": {
      "VALUES": {
        "OPT_CHECK": true,
        "DECIMAL_PT": 5,
        "VALUE_EXP": true,
        "MINMAX_ONLY": {
          "MAXMIN": "absmax",
          "LIMIT_SCALE": 5
        },
        "SET_ORIENT": 15
      },
      "ARROW_SCALE_FACTOR": 1.0
    }
  }
}
```

**POST Request Body — Deformation Details (Deformation + Contour)**

```json
{
  "Argument": {
    "CURRENT_MODE": "beamdiagrams",
    "LOAD_CASE_COMB": {
      "TYPE": "ST",
      "NAME": "DL"
    },
    "COMPONENTS": {
      "PART": "total",
      "COMP": "Fx"
    },
    "DISPLAY_OPTIONS": {
      "FIDELITY": "Exact",
      "FILL": "line",
      "SCALE": 1.0
    },
    "TYPE_OF_DISPLAY": {
      "CONTOUR": {
        "OPT_CHECK": true,
        "NUM_OF_COLOR": 6,
        "COLOR_TYPE": "rgb",
        "OPTIONS": {
          "GRADIENT_FILL": false,
          "CONTOUR_FILL": false
        }
      },
      "DEFORM": {
        "OPT_CHECK": true,
        "SCALE_FACTOR": 2.0,
        "REL_DISP": true,
        "REAL_DISP": true,
        "REAL_DEFORM": true
      }
    },
    "OUTPUT_SECT_LOCATION": {
      "OPT_I": true,
      "OPT_CENTER_MID": true,
      "OPT_J": true
    }
  }
}
```

**POST Request Body — Symmetric Model Mirror (Plane/Plate Stress)**

```json
{
  "Argument": {
    "CURRENT_MODE": "Plane-Stress/PlateStresses",
    "LOAD_CASE_COMB": {
      "TYPE": "ST",
      "NAME": "SelfWeight",
      "STEP_INDEX": 1
    },
    "OPTIONS": {
      "LOCAL_UCS": {
        "TYPE": "UCS",
        "UCS_NAME": "CurrentUCS"
      },
      "AVERAGE_NODAL": {
        "TYPE": "Avg.Nodal"
      },
      "SURFACE": "Top"
    },
    "COMPONENTS": {
      "COMP": "Sig-eff"
    },
    "TYPE_OF_DISPLAY": {
      "MIRRORED": {
        "OPT_CHECK": true,
        "MIRROR_BY_1": {
          "DIRECTION": "YZ",
          "OFFSET": 3
        },
        "MIRROR_BY_2": {
          "DIRECTION": "XZ",
          "OFFSET": 5
        }
      }
    }
  }
}
```

**POST Request Body — IsoSurface Detail (Solid Stress)**

```json
{
  "Argument": {
    "CURRENT_MODE": "solidstresses",
    "LOAD_CASE_COMB": {
      "TYPE": "ST",
      "NAME": "DL",
      "STEP_INDEX": 1
    },
    "OPTIONS": {
      "LOCAL_UCS": {
        "TYPE": "UCS",
        "UCS_NAME": "CurrentUCS"
      },
      "AVERAGE_NODAL": {
        "TYPE": "Avg.Nodal"
      }
    },
    "COMPONENTS": {
      "COMP": "Sig-eff"
    },
    "TYPE_OF_DISPLAY": {
      "ISO_SURFACE": {
        "OPT_CHECK": true,
        "DRAW_POLYLINE": true,
        "FREE_EDGE": false,
        "TRANSPARENCY": 50,
        "VALUE_MODE": {
          "VALUE_TYPE": "relative",
          "VALUE": [0, 0.25, 0.5, 0.75, 1]
        }
      }
    }
  }
}
```

**POST Response Body**

```json
{
  "RESULTGRAPHIC": "Result graphic display updated."
}
```

### Python Example

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── POST: 반력(Reaction) 결과를 수치 + 범례로 표시 ─────────────────
def show_reaction_values():
    payload = {
        "Argument": {
            "CURRENT_MODE": "reactionforces/moments",   # 결과 모드: 반력/모멘트
            "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DL"},
            "COMPONENTS": {"COMP": "Fxyz", "OPT_LOCAL_CHECK": True},
            "TYPE_OF_DISPLAY": {
                "VALUES": {
                    "OPT_CHECK": True,
                    "VALUE_EXP": True,
                    "DECIMAL_PT": 5,
                    "SET_ORIENT": 15,
                    "MINMAX_ONLY": {"MAXMIN": "AbsMax", "LIMIT_SCALE": 5}
                },
                "LEGEND": {"OPT_CHECK": True, "POSITION": "right", "VALUE_EXP": True, "DECIMAL_PT": 2},
                "ARROW_SCALE_FACTOR": 1.0
            }
        }
    }
    resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
    print("반력 표시:", resp.status_code, resp.json())


# ── POST: 보 다이어그램 결과를 컨투어 + 변형으로 표시 ──────────────
def show_beam_contour_with_deform():
    payload = {
        "Argument": {
            "CURRENT_MODE": "beamdiagrams",             # 결과 모드: 보 다이어그램
            "LOAD_CASE_COMB": {"TYPE": "ST", "NAME": "DL"},
            "COMPONENTS": {"PART": "total", "COMP": "Fx"},
            "DISPLAY_OPTIONS": {"FIDELITY": "Exact", "FILL": "line", "SCALE": 1.0},
            "TYPE_OF_DISPLAY": {
                "CONTOUR": {
                    "OPT_CHECK": True,
                    "NUM_OF_COLOR": 6,
                    "COLOR_TYPE": "rgb",
                    "OPTIONS": {"CONTOUR_FILL": False, "GRADIENT_FILL": False}
                },
                "DEFORM": {
                    "OPT_CHECK": True,
                    "SCALE_FACTOR": 2.0,
                    "REAL_DEFORM": True,
                    "REL_DISP": True,
                    "REAL_DISP": True
                }
            },
            "OUTPUT_SECT_LOCATION": {"OPT_I": True, "OPT_CENTER_MID": True, "OPT_J": True}
        }
    }
    resp = requests.post(f"{BASE_URL}/view/RESULTGRAPHIC", json=payload, headers=HEADERS)
    print("보 컨투어+변형 표시:", resp.status_code, resp.json())


show_reaction_values()
show_beam_contour_with_deform()
```

---

## End-to-End Workflow<a id="end-to-end-workflow"></a>

The following is the workflow for capturing analysis results as an image together with viewpoint, Active and Display options.

```python
import requests

BASE_URL = "https://moa-engineers.midasit.com:443/civil"
HEADERS = {
    "Content-Type": "application/json",
    "MAPI-Key": "YOUR_MAPI_KEY"
}

# ── STEP 1: 선택 상태 확인 ─────────────────────────────────────────
r1 = requests.get(f"{BASE_URL}/view/SELECT", headers=HEADERS)
print(f"STEP1 SELECT: {r1.status_code}, {r1.json().get('SELECT', {})}")

# ── STEP 2: 시점 설정 ──────────────────────────────────────────────
r2 = requests.post(f"{BASE_URL}/view/ANGLE",
                   json={"Argument": {"HORIZONTAL": 30, "VERTICAL": 15}}, headers=HEADERS)
print(f"STEP2 ANGLE: {r2.status_code}")

# ── STEP 3: 특정 그룹만 활성화 ─────────────────────────────────────
r3 = requests.post(f"{BASE_URL}/view/ACTIVE",
                   json={"Argument": {"ACTIVE_MODE": "Identity",
                                      "IDENTITY_TYPE": "Group",
                                      "IDENTITY_LIST": ["Girder"]}}, headers=HEADERS)
print(f"STEP3 ACTIVE: {r3.status_code}")

# ── STEP 4: 시점·활성화·표시·결과그래픽을 통합하여 이미지 캡처 ─────
capture_payload = {
    "Argument": {
        "SET_MODE": "post",
        "EXPORT_PATH": "C:\\MIDAS\\report\\girder_moment.jpg",
        "WIDTH": 1600, "HEIGHT": 900,
        "ANGLE": {"HORIZONTAL": 30, "VERTICAL": 15},
        "ACTIVE": {"ACTIVE_MODE": "Identity", "IDENTITY_TYPE": "Group", "IDENTITY_LIST": ["Girder"]},
        "DISPLAY": {"PERSPECTIVE": True, "ZOOM_LEVEL": 100},
        "RESULT_GRAPHIC": {
            "CURRENT_MODE": "beam diagrams",
            "LOAD_CASE_COMB": {"TYPE": "CB", "NAME": "cLCB1"},
            "COMPONENTS": {"PART": "total", "COMP": "My"},
            "TYPE_OF_DISPLAY": {"CONTOUR": {"OPT_CHECK": True}, "LEGEND": {"OPT_CHECK": True}}
        }
    }
}
r4 = requests.post(f"{BASE_URL}/view/CAPTURE", json=capture_payload, headers=HEADERS)
print(f"STEP4 CAPTURE: {r4.status_code}")
```
