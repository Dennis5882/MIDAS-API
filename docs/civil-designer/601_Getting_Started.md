# 入门学习

| 序号 | 名称 |
| --- | --- |
| 1 | [总体概况](#overview) |
| 2 | [MIDAS API运行原理](#how-midas-api-works) |
| 3 | [第一次尝试MIDAS CIVIL Designer API](#first-try) |
| 4 | [Base URL and API-Key](#base-url-and-api-key) |
| 5 | [API 补充知识](#api-background) |
| 5.1 | [API](#api) |
| 5.2 | [REST API](#rest-api) |
| 5.3 | [WebSocket API](#websocket-api) |
| 5.4 | [JSON (JavaScript Object Notation)](#json) |

## 1. 总体概况<a id="overview"></a>

1. **平台语言多样性**：MIDAS [API](#api)适用于任何使用 HTTP 请求的应用程序，包括 C、C++、C#、VB、VBA、Java、JavaScript、Typescript、Python 等。这使得它能够形成具有各种应用程序特征的应用程序。
2. **通用的数据格式**：MIDAS CIVIL Designer Open API 只使用[JSON](#json)格式的数据，每个应用程序都解析和利用 JSON。大多数应用程序都提供基本库或用户库来处理 JSON，这大大简化了数据处理和交互的整个流程，因为在大多数编程语言中，如 Python、Java 或 C#，都有相应的库可以处理 JSON 数据。这使得 JSON 成为跨平台和跨语言通信的理想格式。
3. **基于 WEB 服务器的交互**：MIDAS CIVIL Designer 不直接与应用程序交互，而是利用[REST API](#rest-api)技术通过 Web 与服务器通信，然后使用[WebSocket](#websocket-api)技术与连接的 MIDAS CIVIL Designer 进行交互。服务器（如 AWS）充当 MIDAS 产品和应用程序之间的中介。**真正意义上实现了 MIDAS CIVIL Designer 程序与应用端的分离，也正是基于此，API 技术全方位拓展了 MIDAS CIVIL Designer 程序的应用场景。**
4. **多客户端处理与协作**：服务器可以同时处理多个 WebSocket 客户端（MIDAS 产品）。这些不同的产品通过“[MAPI-Key](#base-url-and-api-key)”进行标识，客户端在请求 REST API 指定产品时，必须在标头上包含“MAPI 密钥”。

> 综上所述，基于 Web 端的 MIDAS API 具有平台/语言独立性、数据格式统一、可扩展性强、结构整合、服务器中介以及多客户端处理等优势。这些优势使得 MIDAS API 成为一个**灵活、高效和稳定**的 API 解决方案。

## 2. MIDAS API运行原理<a id="how-midas-api-works"></a>

### API vs Web API

传统[API](#api)和 Web API 有不同的特点，如下所述。

| 特征 | 传统 API | Web API |
| --- | --- | --- |
| 访问方式 | 主要在编程语言中调用 | 通过 HTTP 协议发出的 Web 请求 |
| 通信协议 | 可用的各种协议 | 主要使用 HTTP/HTTPS |
| 请求和响应格式 | 可用的各种数据格式 | 主要使用 JSON 或 XML |
| 使用目的 | 主要用于程序之间的集成或利用库 | 主要用于在 Web 应用程序之间共享数据或将服务公开给外部开发人员 |
| 安全 | 关于认证和授权的可用定制 | 使用 OAuth 2.0 和 API 密钥和授权进行认证 |
| 访问控制 | 主要在本地网络或计算机上访问 | 通过互联网访问以进行远程控制 |
| 平台依赖关系 | 可行的依赖关系取决于语言或平台 | 可以通过 Web 浏览器或 HTTP 客户端独立于平台使用。 |

上面的列表可以是每个方法的特征，它们可以同时是优点和缺点。

### MIDAS API 架构

MIDAS API 是基于 Web 和网络 API 技术的集成结果。它可以提供更有效、更稳定的服务。

MIDAS CIVIL Designer不直接与应用程序进行交互。

> MIDAS API 采用服务器充当中介，在 MIDAS 产品和应用程序之间交互数据，其中：
>
> - **应用程序通过 WEB，使用[REST API](#rest-api)与服务器通信；**
> - **服务器与连接的 MIDAS 产品，使用[WebSocket](#websocket-api)技术通信**。

- 用户可以通过本地的应用程序和编程语言，间接控制 midas CIVIL Designer 程序。

- 服务器可以同时处理多个 WebSocket 客户端 (MIDAS 产品)。这些不同的产品通过 “mapi-key” 标识。因此，客户端 (应用程序) 在请求 REST API 指定产品时必须在标头上包含 “mapi-key”。

  这个操作模型意味着，如果一个客户有多个 MAPI-Key，他就可以在一个地方管理多种产品。

  详细可参见[Base URL and API-Key](#base-url-and-api-key)。

### 运行流程

1. 客户端通过 HTTP 协议从服务器获取 REST API 请求。

   1. HTTP 方法："GET"
   2. URL："/db/node"（不区分大小写）
   3. Headers："MAPI-Key"："######"

2. 服务器检索到请求并请求节点信息。

3. 产品向服务器发送节点信息。

4. 服务器获取节点信息后再次将其发送给客户端。

由于这些运作特征，用户可能会对本地 PC 上发生的一切感到困惑。MIDAS CIVIL Designer不直接与应用程序交互，正如之前所提到的，API 的操作通过服务器进行，例如上述示例中的服务器。

### 特点

MIDAS API 是一个 web API，具有多种功能。

以下是一些关键特征：

1. 平台/语言独立性：

   1. 它可用于使用 HTTP 请求的任何应用程序 (C，C++，C#，VB，VBA，Java，JavaScript，Typescript，Python 等)。
   2. 它允许形成具有各种应用特性的应用程序。

2. 数据格式限制：

   1. 使用 JSON 作为数据格式，是每个应用程序、每个开发语言都支持解析的数据格式。
   2. 大多数应用程序提供基本库或用户库来处理 JSON。

3. 可扩展性：

   1. 它具有可拓展性，可用于远程访问，多个客户端连接以及通过基于 web 的连接进行控制。
   2. 这使得能够在服务器和多个客户端之间进行有效的通信和协作。

## 3. 第一次尝试MIDAS CIVIL Designer API<a id="first-try"></a>

### 准备工作

- 安装 midas Civil Designer软件；
- 具有 Civil Designer API 权限的产品密钥号。

### 首先，将 CIVIL Designer 和服务器连接起来

- 在 MIDAS CIVIL Designer 中点击 **菜单栏 👉 工具 👉 API 设置**

  ![第一次尝试MIDAS CIVIL Designer API](images/api-settings-menu.png)

- 用户能够通过“API 设置”，检查 Base URL、Mapi-key、和状态。

  也可以设置自动连接，以后每次打开程序的时候，就自动连接了服务器。

  ![第一次尝试MIDAS CIVIL Designer API](images/api-settings-connected.png)

提示：如果建立连接失败，请进行以下检查：

- 检查网络状态，包含防火墙、网关、VPN 等
- 刷新 MAPI-Key，并再次尝试连接

## 4. Base URL and API-Key<a id="base-url-and-api-key"></a>

要使用 MIDAS CIVIL Designer API，必须了解**Base URL**和**API Key**。

### Base URL

通常，Base URL 充当 API 的根地址，根据这个根地址来计算所有端点的相对地址。例如，以下是一个简单的 REST API 示例：

```text
Base URL: https://api.example.com

Endpoints:
- /users
- /posts
- /comments
```

> 在这种情况下，baseURL 是 `https://api.example.com`，而端点 "/users"、"/posts" 和 "/comments" 是相对于这个 baseURL 而言的。
>
> - 获取用户信息的端点： `https://api.example.com/users`；
> - 获取帖子信息的端点： `https://api.example.com/posts`；
> - 获取评论信息的端点： `https://api.example.com/comments`；

使用 baseURL，API 客户端可以在与 API 服务器通信时不重复服务器地址。这有助于简化代码并使维护更容易。

### API Key

API Key 是一种安全字符串，授予访问权限使用 Web API。MIDAS 提供的是一个字符串。它识别并验证了需要调用 API 的客户端。 其主要作用包括:

1. **身份验证和访问控制：** API Key 识别和验证向服务器发送 API 请求的客户端，服务器只接受和处理具有正确 API 密钥的请求。
2. **用户识别：** 通过 API Key 可以识别和验证使用 API 的用户或应用程序。这有助于日志记录、分析和跟踪使用情况。
3. **访问控制和权限管理**：API Key 帮助管理客户端的访问级别，并分配权限。它允许对不同的 API 端点或功能进行限制或授权。
4. **安保措施：** API Key 作为 API 的附加安全层，防止对 API 的滥用和未经授权的使用，尤其是在 API 公开的情况下。

API Key 通常包括在 HTTP 的请求标头(Header)或请求参数(parameter)中，两种方式：

- **请求标头(Header)**：将 API Key 作为 HTTP 请求标头的一部分
- **请求参数(parameter)**：在请求 URL 查询字符串中包含 API Key

> 由于 API Key 包含敏感信息，因此在传输和存储时需要谨慎处理。

### MIDAS API 里的 base URL & API Key

**MIDAS API 同时使用了 baseURL 和 API Key 的概念，你可以在 MIDAS 程序的 API 设置中看到它。**

![Base URL and API-Key](images/api-settings-disconnected.png)

- 不同的产品、不同的国家、不同的服务器，所用的 base URL 都是不一样的。
- MIDAS 产品中的 API Key 叫作 MAPI-Key。MAPI-Key 可以刷新，但是是随机生成的。

> 1）MAPI-Key 和电脑 IP 有关，和模型无关。
>
> 2）向服务器发送 API 指令时，如果填写别人的 MAPI-Key，可以驱动别人电脑上的 MIDAS 程序。

## 5. API 补充知识<a id="api-background"></a>

### 5.1 API<a id="api"></a>

API 是一种规范或协议，用于在软件应用程序之间交互。API 是一个至关重要的工具，用于共享信息和有效通信。API 具有以下重要特点：

1. 接口的作用：API 作为一个接口，允许开发人员与其他软件组件或服务交互。这使得应用程序可以利用其他系统的数据和功能。
2. 功能和数据访问：使用 API 可以访问其他应用程序的功能和数据。它允许应用程序获取必要的信息并实现其功能。它有助于避免重复任务并提高效率。
3. 开发人员之间的通信：API 有助于软件开发人员之间的顺畅通信。这使得不同的团队或组织可以更轻松地构建和集成软件。开发人员可以通过 API 调用其他产品和系统，即使他们不知道这些产品和系统是如何实现的。
4. 可扩展性和灵活性：API 使应用程序扩展其功能和添加新功能更加容易。这使得系统可以更灵活地开发和集成。

API 在现实生活中的应用有很多。

操作系统 API 是一种常见的 API 形式，通常用于个人计算机。它允许应用程序 API 访问和利用操作系统（如 Windows、MAC 等）提供的服务和资源。

文件系统管理是操作系统 API 中常用的功能之一。当不同的应用程序打开和保存文件时，会弹出一个类似的用户界面窗口。这是一种常见的情况，因为通过操作系统 API 访问文件系统。

以下是被广泛使用的 API，特别是在现代的网络和 Web 环境中。

1. 社交媒体分享按钮：你可能已经在网站或应用程序中看到了社交媒体分享按钮，如 Facebook、Instagram、Twitter 等。这些按钮允许您使用各自社交媒体平台的 API 共享内容。
2. 天气应用程序：天气预报应用程序使用外部天气服务的 API 来获取实时天气信息并向用户提供。
3. 地图和导航应用程序：地图应用程序使用 Google Maps、Apple Maps 等导航服务提供商的 API 提供地图数据和路线。
4. 在线支付：在线购物网站使用支付网关服务提供商的 API 处理信用卡和支付信息。
5. 社交媒体登录：许多网站和应用程序允许用户使用社交媒体登录 API，如 Facebook、Google 或 Twitter。
6. 银行和金融服务：银行和金融机构使用 API 来执行任务，如查看账户余额、自动转账、处理付款和与其他银行和金融系统进行交易。
7. 视频流媒体：OTT 平台使用自己的 API 提供内容，并且这些 API 也提供给第三方应用程序和网站。
8. 推送通知：移动应用程序使用推送通知服务提供商的 API 向用户发送新消息、更新和警报。

API 确实与 Web 服务、操作系统、数据库和其他服务进行交互。它们在移动应用程序、Web 应用程序和服务器通信中都是至关重要的。API 对开发人员和企业来说都是必不可少的，可以扩展现有系统并集成到其他系统中。

### 5.2 REST API<a id="rest-api"></a>

#### REST API 定义

REST 是一种用于互联网服务之间通信的架构风格。它使用 HTTP 协议来表示资源和传递状态。这种 Web 技术提供了高效且标准化的客户端和服务器之间的通信。

REST API 最初是 Dr. Roy Fielding 博士论文中定义的网络架构，用于在互联网上交换信息。

#### REST API 原则

**REST API 遵循以下几个重要原则**:

- 资源识别：每个资源（数据或对象）都由统一资源标识符（URI）标识。
- 状态无关：每个请求都包含足够的信息，并可以独立于服务器进行处理。
- 连接性：客户端和服务器之间的交互是状态无关的，包括请求和响应，其中包含必要的信息。
- 客户端-服务器：客户端和服务器独立开发，不需要相互了解。

##### HTTP 方法和资源

RESTful API 通过 HTTP 方法（POST，PUT，GET，DELETE 等）访问和操作资源。

- POST → 创建
- PUT → 修改
- GET → 获取
- DELETE → 删除

RESTful API 使用 URL 标识资源，并使用 HTTP 方法与资源交互。

例如，如果使用 URL“/user/jay”执行 GET 请求，服务器将读取名为“jay”的“用户”资源并返回响应。

##### HTTP 响应状态码

REST API 返回响应时，还会返回状态码（状态代码）。最常用的代码如下：

- 200 OK：请求成功。
- 201 Created：请求创建的资源成功创建。
- 400 Bad Request：服务器无法理解请求，通常是由于无效的语法引起的。
- 404 Not Found：服务器无法找到请求的资源。
- 500 Internal Server Error：一个通用的错误消息，当服务器遇到意外情况时会返回。

#### 使用 REST API 的场景

REST API 在许多场景下都得到了广泛的应用。以下是一些具有代表性的使用场景：

1. **Web & Mobile 应用程序：** REST API 被广泛用于构建 Web 服务，允许下载数据到 Web 和移动应用程序进行更新。例如，社交媒体应用程序通过 REST API 更新用户资料、帖子、粉丝列表等。
2. **云服务集成**：各种云服务（如 Dropbox 和 Google Drive）通过 REST API 支持文件和数据共享，并用于与其他应用程序的集成。
3. **物联网（Internet of Things）：** IoT 设备和应用程序通常通过 RESTful API 相互通信和与云服务进行通信。
4. **支付网关**：在线支付平台使用 REST API 安全地处理支付交易，处理信用卡信息，并管理支付网关。
5. **软件集成**：使用 REST API 将其他软件和系统集成在一起。REST API 用于数据共享和企业系统之间的自动化。
6. **数据分析和可视化**：REST API 从外部数据中提取和集成数据，以实时显示数据并生成报告。
7. **社交媒体集成**：社交媒体平台提供 REST API，允许开发人员集成共享、身份验证和访问用户数据等功能。

这些只是一些示例，REST API 在广泛的行业和应用程序中被用于促进不同软件系统之间的通信和数据交换。

### 5.3 WebSocket API<a id="websocket-api"></a>

WebSocket API 是一种用于实现实时双向通信的协议。WebSocket API 是一个强大的工具，用于在 Web 应用程序和 Web 服务器之间交换数据。通过该 API，客户端和服务器可以维护持久连接，使它们可以在任何时候发送和接收数据。这种功能支持各种应用程序，包括实时更新、聊天系统、游戏平台、通知和股票价格更新等。

WebSocket API 与 HTTP 协议一起用于 Web 应用程序的开发。然而，WebSocket 与 HTTP 不同，因为它在初始配置后保持连接，支持双向通信，而 HTTP 则采用单向通信模型。通过使用 WebSocket API，可以实现以下优点：

- 实时通信：WebSocket 使数据快速实时交换成为可能，从而支持及时处理实时更新、聊天消息和游戏事件等。
- 高效通信：比 HTTP 更高效，减少了不必要的请求和响应的开销。
- 服务器推送：客户端可以从服务器直接接收数据，而无需等待，因为服务器可以向客户端推送数据。

#### WebSocket 协议介绍

WebSocket 是基于 TCP 的协议，为客户端和服务器之间提供双向通信。这允许接收方立即对消息做出响应，并且连接始终保持打开状态。与 HTTP 协议不同，HTTP 协议基于单次连接设置，WebSocket 允许在连接建立后进行持续通信。

#### WebSocket 的连接和断开

WebSocket 连接的建立步骤如下：

1. 客户端向服务器发送 WebSocket 连接请求。
2. 服务器接收并批准客户端的请求。
3. 连接建立后，双方可以请求和响应消息。
4. WebSocket 连接在客户端或服务器关闭连接之前持续存在。

WebSocket 在许多场景中得到应用，如实时聊天、实时游戏和股票价格更新等，增强了 Web 应用的实时能力。

#### WebSocket API 的用例

WebSocket API 适用于各种用例。以下是一些关键示例：

1. **实时聊天应用：** 开发支持用户之间实时消息交换的聊天应用。
2. **实时游戏：** 处理实时事件和玩家之间的交互在多人游戏中。
3. **通知服务：** 构建支持实时通知和更新的服务。
4. **股票价格更新：** 实时更新股票价格和交易信息。

通过使用 WebSocket API 实现这些用例，增强了用户体验并允许有效处理实时数据。

### 5.4 JSON (JavaScript Object Notation)<a id="json"></a>

#### JSON 是什么？

JSON 是一种轻量级数据格式，用于交换数据。它包括一种易于人类和机器理解的文本格式。

JSON 代表 JavaScript 对象表示法，是一种简单的数据格式表示方式。JSON 由“属性”和“值”对组成，可以轻松表示数据格式。因此，JSON 在当今被广泛使用。

#### JSON 的特点

- 可读性：易于人类阅读和理解的文本格式。
- 轻量级：存储和传输数据非常有效，比其他格式更轻便。
- 语言无关性：JSON 支持各种编程语言，并且非常适合在不同语言之间传输数据。

#### JSON 数据结构

##### (1) 基本结构

JSON 根据花括号来分类数据。

- { } 表示对象

  ```json
  { "name": "Alice" }
  ```

- \[ ] 表示数组

  ```json
  [ "white", "red", "yellow", "green", "blue" ]
  ```

##### (2) 数据格式

JSON 有以下基本数据格式：

- 键值对（属性值对）。
- 对象：一组无序的键值对集合。
- 数组：有序的值集合。

**(2.1）键值对（属性值对）**

键位于冒号（:）左侧，字符串，使用对象引号包裹。值位于冒号（:）右侧。

```json
{
    "name": "Alice",
    "age": 25,
    "city": "New York"
}
```

**(2.2) 对象**

对象包含大括号和由多个键值对组成。它们没有顺序，按逗号分类，并且可以包含在其他对象或数组中。

示例

```json
{
    "name": "Bob",
    "age": 30,
    "address": {
        "street": "123 Main St",
        "city": "Los Angeles"
    }
}
```

示例：数组

```json
{
    "name": "John",
    "age": 35,
    "languages": ["JavaScript", "Python", "Java"],
    "address": {
        "street": "123 Main St",
        "city": "Exampleville"
    }
}
```

示例：其他对象

```json
{
    "person": {
        "1": {
            "name": "Alice",
            "age": 28,
            "city": "New York"
        },
        "2": {
            "name": "Bob",
            "age": 35,
            "city": "Los Angeles"
        }
    }
}
```

**(2.3) 数组**

数组包含方括号，并由多个键值对组成。它们有顺序，按逗号分类，并且可以包含在其他对象或数组中，并以索引开头，可以是 0 或 1。

示例

```json
{
    "person": {
        "name": "Alice",
        "age": 28,
        "hobbies": [
            "reading",
            "hiking",
            "painting"
        ],
        "address": {
            "street": "123 Main St",
            "city": "New York"
        }
    },
    "pets": [
        {
            "type": "dog",
            "name": "Buddy"
        },
        {
            "type": "cat",
            "name": "Whiskers"
        }
    ]
}
```

##### (3) 数据类型

JSON 数据类型包括：

- 对象
- 数组
- 字符串
- 数字
- 布尔 （逻辑）
- 空值（明确缺失）

从这一部分开始，让我们看看字符串、数字和布尔数据类型。

**(3.1) 字符串**

字符串用双引号括起来，可以是空的或包含多个 Unicode 文本。注意，字符串只能用双引号括起来，单引号不合法。

还有一些转义字符可以使用：

- \\" 双引号
- \\\\ 反斜杠
- \\/ 斜杠
- \\b 退格
- \\f 换页符
- \\n 换行
- \\r 回车
- \\t 制表符
- \\u 后跟一个 4 位十六进制数（Unicode 字符）

转义字符经常用于表示路径，如下所示。

```json
{
    "folderPath": "C:\\root\\documents\\projects"
}
```

**(3.2) 数字**

数字用十进制表示，不能以 0 开头。它们可能有小数部分，以小数点开头。此外，它们可以有以 10 为基础的指数，用'e'或'E'符号与加号或减号表示。数字不应用双引号括起来。

示例

```json
{
    "year": 2023,
    "latitude": 40.7128,
    "longitude": -74.0060,
    "earth_distance_km": 1.496e8,
    "earth_distance2_km": 1.496e+8,
    "speed_of_light_mps": 3e+8,
    "speed_of_light2_mps": 3E+8,
    "atomic_mass_kg": 2.34e-27,
    "atomic_mass2_kg": 2.34E-27
}
```

**(3.3) 布尔**

布尔只有 true 或 false，不用双引号括起来。

```json
{
    "isStudent": true,
    "isWorking": false,
    "isOnline": true,
    "hasLicense": false
}
```

#### JSON 用途

JSON 广泛用于 Web 应用程序和服务之间的数据交换。它在 RESTful API、Web 服务和 Web 应用程序中广泛用于传输和接收结构化数据。

---

Copyright © SINCE 1989 MIDAS Information Technology Co., Ltd. All rights reserved.
