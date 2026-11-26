[TOC]

# 1. Frontend

## 1.1 目录

```
frontend/
├── index.html                 HTML 入口
├── package.json               依赖和运行命令
├── package-lock.json          锁定依赖版本
├── vite.config.js             Vite 配置
├── jsconfig.json              编辑器的 JS 路径配置
├── .env.development           开发环境变量
├── public/
│   └── favicon.ico            浏览器标签图标
│
└── src/                       你主要编写代码的地方
    ├── main.js                创建并启动 Vue 应用
    ├── App.vue                根组件
    │
    ├── assets/                样式、图片等资源
    │   ├── css/global.css
    │   └── imgs/logo.png
    │
    ├── layouts/
    │   └── Layout.vue         后台公共布局
    │
    ├── views/                 具体页面
    │   ├── Login.vue
    │   ├── Register.vue
    │   ├── Home.vue
    │   └── Lab.vue
    │
    ├── router/
    │   └── index.js           路由配置和路由守卫
    │
    ├── api/
    │   └── auth.js            登录接口的请求函数
    │
    └── utils/                 可复用的工具和状态逻辑
        ├── request.js         axios 实例与拦截器
        ├── auth.js            token、用户信息的本地存取
        └── user.js            响应式用户信息
```

**一、页面是如何启动的？**

```
浏览器加载 index.html
    ↓
执行 src/main.js
    ↓
创建以 App.vue 为根组件的应用
    ↓
注册路由、Element Plus 和图标组件
    ↓
挂载到 index.html 的 <div id="app"></div>
```

其中：

- `index.html` 提供挂载位置，也包含浏览器标签标题。
- `main.js` 负责应用初始化。
- `App.vue` 是最外层 Vue 组件。



**二、`layouts`、`views`、`router` 怎么配合？**

| 位置      | 负责什么                 | 你的例子                     |
| --------- | ------------------------ | ---------------------------- |
| `layouts` | 多个页面共用的外壳       | 顶部标题、左侧菜单、右侧出口 |
| `views`   | 每个页面自己的内容       | 登录表单、首页、实验室页面   |
| `router`  | 地址与组件之间的对应规则 | `/manager/home` 对应首页     |



**三、`api/auth.js` 和 `utils/auth.js` 为什么同名？**

它们处理登录相关的不同事情：

| 文件               | 职责                                                      |
| ------------------ | --------------------------------------------------------- |
| `api/auth.js`      | **向后端发送请求**，例如 `loginApi(form)`                 |
| `utils/request.js` | 统一处理请求地址、超时、携带 token、响应和错误提示        |
| `utils/auth.js`    | **操作浏览器本地存储**，保存、读取、删除 token 和用户信息 |
| `utils/user.js`    | 管理页面使用的**响应式用户信息**，并调用存储工具保存数据  |

其中 `utils/auth.js` 操作的是 `localStorage`，所以刷新页面后仍能读取保存的数据；`utils/user.js` 中的 `ref` 则用于让页面跟随用户数据更新。



**四、把一次登录串起来看。**

```
Login.vue：输入账号密码，点击登录
    ↓
api/auth.js：loginApi(form)
    ↓
utils/request.js：通过 axios 发送请求
    ↓
后端返回结果
    ↓
Login.vue：判断结果，调用 saveLoginData
    ↓
utils/user.js：
    ├── 调用 utils/auth.js 保存 token 和用户信息
    └── 更新响应式 userInfo
    ↓
Login.vue：提示成功，跳转首页
    ↓
Home.vue：读取 userInfo，显示用户名
```



**五、根目录的配置文件什么时候看？**

| 文件                           | 什么时候会用到                                               |
| ------------------------------ | ------------------------------------------------------------ |
| `package.json`                 | 看装了哪些库，以及 `npm run dev` 执行什么；你这里对应 `vite` |
| `.env.development`             | 配置开发时的后端基础地址                                     |
| `vite.config.js`               | 配置开发工具，例如把 `@` 指向 `src`                          |
| `jsconfig.json`                | 帮助编辑器识别 `@/…` 路径                                    |
| `assets/css/global.css`        | 全站通用样式                                                 |
| `.prettierrc.json`、`.vscode/` | 格式化和编辑器辅助配置                                       |



# 2. Backend

## 2.1 目录

```
backend/
├── .env                          环境配置值
├── .venv/                        Python 虚拟环境
├── .DS_Store                     macOS 自动生成的目录信息
├── requirements.txt              后端依赖清单
│
└── app/
    ├── __init__.py               app 包初始化文件
    ├── __pycache__/              Python 自动生成的缓存
    ├── main.py                   FastAPI 应用入口
    ├── config.py                 读取并管理配置
    ├── database.py               数据库引擎、会话、模型基类
    │
    ├── api/                      接口定义与路由
    │   ├── __init__.py           汇总登录、用户等路由
    │   ├── auth.py               登录接口
    │   ├── user.py               当前用户信息接口
    │   └── __pycache__/
    │
    ├── common/                   公共响应与异常处理
    │   ├── __init__.py
    │   ├── response.py           统一响应结构
    │   ├── exceptions.py         自定义异常与异常处理器
    │   └── __pycache__/
    │
    ├── dependences/              公共依赖
    │   ├── __init__.py
    │   ├── auth.py               提取 token、验证并获取当前用户
    │   └── __pycache__/
    │
    ├── models/                   数据库模型
    │   ├── __init__.py
    │   ├── user.py               User 模型，对应 users 表
    │   └── __pycache__/
    │
    ├── schemas/                  请求与响应的数据结构
    │   ├── __init__.py
    │   ├── auth.py               LoginRequest、LoginResponse
    │   ├── user.py               UserResponse
    │   └── __pycache__/
    │
    └── utils/                    可复用的工具函数
        ├── __init__.py
        ├── password.py           密码哈希与验证
        ├── jwt.py                JWT 签发、验证与解码
        └── __pycache__/
```

**启动命令**

```
source .venv/bin/activate
uvicorn app.main:app --reload
```



## 2.2 第5节

### 2.2.1请求怎么找到登录函数

地址由三部分组成：

```
/api             api/__init__.py 的总前缀
    + /auth      api/auth.py 的路由前缀
    + /login     @router.post("/login")
─────────────────────────────────────
POST /api/auth/login
```

`POST` 是请求方法，路径相同但方法不同，也不一定能匹配这个接口。



## 2.3 第8节

### 2.3.1 前端看到的用户信息是如何一步步构造的

```
Login.vue
  调用 loginApi(form)
        ↓
api/auth.js
  调用 request({ url, method, data })
        ↓
request 就是 request.js 导出的 service 实例
        ↓
Axios 自动执行该实例的请求拦截器
        ↓
读取 token，修改请求头，返回 config
        ↓
Axios 根据处理后的 config 发送请求
```

完整流程：

````
**你判断得对：后端返回的数据不是拦截器构造的。拦截器收到的是 Axios 已经取得的响应，它只是取出其中的响应体。**

我们把这条链拆开看。

**① `loginApi` 是你写的“登录专用函数”，`request` 是共用的“发请求工具”。**

[utils/request.js](./frontend/src/utils/request.js) 创建并导出 axios 实例：

```js
const service = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
  timeout: 30000
})

export default service
```

[api/auth.js](./frontend/src/api/auth.js) 导入这个实例，起名为 `request`：

```js
import request from '@/utils/request'
```

然后把登录需要的配置交给它：

```js
export function loginApi(data) {
  return request({
    url: 'api/auth/login',
    method: 'post',
    data
  })
}
```

所以：

```text
loginApi(form)
    ↓ 把登录地址、POST 方法、form 交给 request
request({ url, method, data })
    ↓
Axios 发送请求
```

**`loginApi` 负责说明“这次要发什么请求”，`request` 负责实际执行请求以及通用处理。**

**② 业务响应的内容，由后端确定。**

在后端 [api/auth.py](./backend/app/api/auth.py)，登录成功后：

```python
return Response.success(
    message="登录成功",
    data=LoginResponse(
        token=token,
        user=UserResponse.model_validate(user)
    ),
)
```

结构由这些模型共同确定：

| 后端定义 | 决定的结构 |
|---|---|
| `Response` | 外层的 `code、message、data` |
| `LoginResponse` | `data` 里面的 `token、user` |
| `UserResponse` | `user` 里面允许返回的用户字段 |

FastAPI 将它们序列化为 JSON，通过 HTTP 返回给浏览器。

**③ Axios 收到后，再包装成自己的响应对象。**

以下省略部分字段，响应拦截器收到的对象大致是：

```js
{
  status: 200,        // HTTP 状态
  headers: { /* 响应头 */ },

  data: {            // 后端返回的 JSON 响应体
    code: 200,
    message: "登录成功",
    data: {
      token: "eyJ...",
      user: { name: "小明" }
    }
  }
}
```

这里有两层 `data`：

- **外层 `data`**：Axios 规定，用来存放后端响应体。
- **内层 `data`**：你后端的 `Response` 类规定，用来存放业务数据。

**④ 响应拦截器取出响应体，交给等待结果的页面。**

用不同变量名看会更清楚：

```js
service.interceptors.response.use((axiosResponse) => {
  return axiosResponse.data
})
```

这一步没有重新构造登录数据，只是取出上面对象的外层 `data`。

于是页面中：

```js
const loginResult = await loginApi(form)
```

`loginResult` 就是：

```js
{
  code: 200,
  message: "登录成功",
  data: {
    token: "eyJ...",
    user: { name: "小明" }
  }
}
```

你原代码把拦截器参数和页面变量都叫 `res`，容易看混。**它们是两个不同作用域里的变量：拦截器的 `res` 是 Axios 响应对象，页面的 `res` 是经过拦截器处理后得到的响应体。**

整条返回链是：

```text
后端 return：确定业务数据
    ↓ HTTP 响应
Axios：包装成包含 status、headers、data 的对象
    ↓
响应拦截器：return axiosResponse.data
    ↓
loginApi 返回的 Promise 得到这个处理结果
    ↓
页面 await：取得业务响应体
```
````

<img src="./others/登录请求完整流程图.png" alt="登录请求完整流程图" style="zoom: 33%;" />

### 2.3.2 前后端是如何连接的？

**1. 真正把前后端连起来的，是浏览器向后端地址发送 HTTP 请求的那一步。**

你可以先把它们看成两个独立运行的程序：

```
前端开发服务：http://localhost:5173
后端服务：    http://127.0.0.1:8000
```

前端通过这两处配置，确定要请求哪里：

```
// request.js：后端基础地址来自环境变量
baseURL: import.meta.env.VITE_API_BASE_URL
```

你的环境变量值是：

```
VITE_API_BASE_URL=http://127.0.0.1:8000
```

登录接口再补充具体路径、方法和数据：

```
// api/auth.js
return request({
  url: 'api/auth/login',
  method: 'post',
  data
})
```

因此，Axios 最终发送：

```
POST http://127.0.0.1:8000/api/auth/login
```

完整过程是：

```
【浏览器中的前端代码】
点击登录
  → login()
  → loginApi(form)
  → request(...)，经过请求拦截器
             │
             │ Axios 发送 HTTP 请求 ← 前后端在这里通信
             ↓
【运行在 8000 端口的后端】
Uvicorn 接收请求
  → FastAPI 按 POST 和 /api/auth/login 匹配接口
  → 执行 Python 的 login() 函数
  → 返回 JSON
             │
             │ HTTP 响应
             ↓
【浏览器中的前端代码】
Axios 收到响应
  → 响应拦截器处理
  → await 得到结果
  → 更新页面、跳转
```

所以，**`loginApi()` 是前端内部的函数调用；Axios 发出的 HTTP 请求才到达后端。** 后端不需要知道你的 Vue 文件放在哪里，只要接收到匹配地址和方法的请求即可。

CORS 则负责让浏览器允许这种跨源访问，本身不负责发送登录请求。



## 2.4 第13节

### 2.4.1 用户列表查询 前后端

**前端的 `params` 保存“用户当前想怎么查询”；后端定义的参数规定“接口接收什么，以及怎样处理”。** 两边承担不同职责。

你的前端代码：

```
const params = reactive({
  page: 1,
  pageSize: 10,
  keywords: ''
})
```

保存的是页面当前状态：

- 当前查看第几页。
- 每页显示多少条。
- 搜索框输入了什么。

例如用户点击第 2 页：

```
params.page = 2
```

然后发送请求：

```
request({
  url: '/api/user/list', // 示例接口
  method: 'get',
  params
})
```

Axios 会把这些值放进 URL 查询参数：

```
/api/user/list?page=2&pageSize=10&keywords=
```

后端再接收它们。假设接口定义为：

```
def get_users(
    page: int = 1,
    pageSize: int = 10,
    keywords: str = "",
):
    # 根据这些参数筛选、分页查询数据库
    ...
```

两者区别是：

|              | 前端 `params`          | 后端接口参数                 |
| ------------ | ---------------------- | ---------------------------- |
| 主要用途     | 保存页面查询状态       | 接收、验证并使用请求数据     |
| 什么时候变化 | 用户搜索、翻页时       | 每次收到请求时取得对应值     |
| 默认值的意义 | 页面刚打开时用什么条件 | 请求没有提供该参数时用什么值 |

例如，**前端传了 `page=2`，后端就使用 `2`；前端没传，后端才使用默认值 `1`。**

它们不是同一个对象，也不会自动同步，而是通过 HTTP 请求传递数据：

```
前端保存查询条件 → 发送请求 → 后端接收条件 → 查询数据库
```

另外，前端变量名 `params` 可以自己起；**真正发出去的字段名 `page`、`pageSize`、`keywords`，需要与后端约定一致**，否则后端可能读不到你想传的值。



### 2.4.2 挂载与钩子

**1．“组件挂载完成”是指：Vue 已经把组件的初始界面创建出来，并放进网页的 DOM 中。**

比如你的用户列表组件：

```
<template>
  <div>
    <h1>用户列表</h1>
    <el-table :data="tableData" />
  </div>
</template>
```

打开页面时，可以粗略理解为：

```
执行 setup，准备数据和函数
    ↓
根据 template 创建页面元素
    ↓
将元素放入网页 → 挂载完成
    ↓
执行 onMounted 中登记的函数
```

因此：

```
onMounted(() => {
  load()
})
```

表示：**先让这个组件的初始界面就位，再请求列表数据。**

注意：挂载完成不代表后端数据、图片都加载好了。例如此时表格可能还是空的，等 `load()` 请求完成后才显示记录。

**2．“钩子”是框架留给你的一个执行时机，让你指定“到这个时候做什么”。**

组件会经历创建、挂载、更新、卸载等阶段。Vue 在这些阶段提供了一些函数，让你登记自己的代码，这些就叫**生命周期钩子**。

例如：

| 钩子          | 执行时机            | 常见用途                   |
| ------------- | ------------------- | -------------------------- |
| `onMounted`   | 组件挂载完成后      | 请求初始数据、操作页面元素 |
| `onUpdated`   | 组件完成 DOM 更新后 | 处理更新后的页面元素       |
| `onUnmounted` | 组件卸载后          | 清除定时器等资源           |

你可以把：

```
onMounted(() => {
  load()
})
```

读成一句话：

> **“Vue，等组件挂载完成时，请帮我调用这个函数。”**

`onMounted` 提供执行时机，`() => { load() }` 则是你希望到时候执行的代码。



## 2.5 第14节

### 2.5.1 user_services.py 与 user.py

> `user.py` 接收 HTTP 请求，`user_service.py` 完成业务操作。

例如新增用户：

```
前端发送 POST /api/user
    ↓
api/user.py：接收请求、验证参数、检查管理员身份
    ↓
services/user_service.py：检查账号、处理密码、写入数据库
    ↓
api/user.py：包装结果，返回给前端
```

看你的接口：

```
@router.post("")
def create_user(
    data: UserCreateRequest,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db),
):
    res = user_service.create_user(db, data)
    return Response.success(data=res)
```

这一层主要负责：

- **接口地址和方法**：`POST /api/user`。
- **输入格式**：`UserCreateRequest`。
- **访问身份**：`get_current_admin`。
- **准备数据库会话**：`get_db`。
- **返回格式**：`Response.success(...)`。

真正“怎么创建用户”，交给：

```
# services/user_service.py
def create_user(db: Session, data: UserCreateRequest):
    # 检查账号是否已存在
    # 对密码进行哈希处理
    # 创建用户、提交数据库
    # 返回用户信息
    ...
```

**服务函数是普通 Python 函数，不会因为写好了就自动变成 HTTP 接口。** 必须有路由来接收前端请求，再调用它。

你可能觉得重复，是因为两个函数都叫 `create_user`。但它们在不同模块里：

```
# 接口函数调用服务函数
user_service.create_user(db, data)
```



### 2.5.2 Depends

**可以直接调用，但你必须自己准备它需要的所有参数。`Depends` 的作用，就是让 FastAPI 替你准备这些参数，并管理相关的清理工作。**

关键在于：**`get_current_user()` 本身也有依赖。**

你的代码大致是：

```
def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    payload = decode_access_token(token)
    user = db.query(User).filter(
        User.id == payload["user_id"]
    ).first()
    # 检查用户……
    return user
```

它需要：

- `token`：从请求头取得。
- `db`：通过 `get_db` 创建的数据库会话。

**如果你自己直接写：**

```
user = get_current_user()
```

Python 不会自动理解 `Depends`。这里的 `token` 和 `db` 会得到作为默认值的 **`Depends` 声明对象**，而不是真正的 Token 和数据库会话，因此后面的解析、查询会失败。

如果要直接调用，就需要明确传入真实值：

```
user = get_current_user(
    token=已经从请求头取出的Token,
    db=已经创建的数据库会话,
)
```

但这意味着你要自己完成取 Token、创建会话、最后关闭会话等步骤。

而接口写成：

```
@router.get("/me")
def get_user_info(
    current_user: User = Depends(get_current_user),
):
    return Response.success(
        data=UserResponse.model_validate(current_user)
    )
```

FastAPI 会顺着依赖关系准备数据：

```
收到请求
    ├── oauth2_scheme：从请求头取出 Token
    └── get_db：提供数据库会话
               ↓
    用真实的 token、db 调用 get_current_user
               ↓
    把返回的用户交给 current_user
               ↓
    执行 get_user_info
```

如果身份验证抛出异常，FastAPI 就不会继续执行接口；数据库会话也会按依赖清理流程关闭。

所以两者区别是：

| 写法                          | 谁准备参数                         |
| ----------------------------- | ---------------------------------- |
| `get_current_user(token, db)` | 你自己准备并调用                   |
| `Depends(get_current_user)`   | FastAPI 解析依赖、准备参数，再调用 |

**`Depends` 不是另一种调用函数的语法，而是给 FastAPI 的声明：“执行接口前，请先解决这个依赖，把结果交给我。”**



### 2.5.3 弹窗

如果你指的是“新增用户”的弹窗，**当前代码中，点击“新增”按钮时会弹出。**

它通过三处代码连接起来。

**① 初始状态：弹窗关闭**

```
const dialogVisible = ref(false)
```

**② 弹窗是否显示，由 `dialogVisible` 控制**

```
<el-dialog
  v-model="dialogVisible"
  :title="form.id ? '编辑' : '新增'"
>
```

- `dialogVisible` 为 `true`：显示弹窗。
- `dialogVisible` 为 `false`：关闭弹窗。

**③ 点击“新增”，把状态改成 `true`**

按钮：

```
<el-button @click="handleCreate">新增</el-button>
```

处理函数：

```
const handleCreate = () => {
  resetForm()                 // 清空表单，设置默认值
  dialogVisible.value = true  // 打开弹窗
}
```

所以完整过程是：

```
点击“新增”
    ↓
执行 handleCreate()
    ↓
resetForm() 重置表单
    ↓
dialogVisible.value = true
    ↓
Vue 更新界面，显示弹窗
```

另外：

```
:title="form.id ? '编辑' : '新增'"
```

**只决定弹窗标题，不决定是否弹出。** 你当前的 `resetForm()` 把 `id` 设为 `null`，所以打开时标题是“新增”。

点击弹窗右上角的关闭按钮时，`v-model` 会将 `dialogVisible` 更新为 `false`。目前代码还没有接入“编辑”按钮打开弹窗的逻辑。



### 2.5.4 普通函数与异步函数

**先用一个判断方法：函数里需要用 `await` 等待异步结果，就写 `async`；只是同步修改数据，普通函数即可。**

结合你的项目看。

**① 普通函数：操作可以立即完成**

例如清空表单、打开弹窗：

```
const handleCreate = () => {
  resetForm()
  dialogVisible.value = true
}
```

这些操作不需要等待后端结果，所以不用 `async`。

类似的还有：

```
const handleSearch = () => {
  params.page = 1
  load()
}
```

这里虽然调用了异步的 `load()`，但**没有等待它完成后再做什么**，所以 `handleSearch` 可以是普通函数。

**② `async` 函数：需要等待结果，再继续处理**

例如查询数据：

```
const load = async () => {
  const res = await getUserPageList(params)

  // 等请求成功返回后，才使用结果
  tableData.value = res.data.list
}
```

必须先取得 `res`，才能更新列表，所以使用 `await`，外面的函数相应写 `async`。

保存表单也是一样：

```
const handleSubmit = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return

  const res = await createUserApi(form)

  if (res.code === 200) {
    dialogVisible.value = false
    await load()
  }
}
```

这里依次等待：**校验结果 → 保存结果 → 列表刷新完成**。

**③ 调用异步函数，不代表外层一定要写 `async`**

```
onMounted(() => {
  load()
})
```

挂载回调只是启动查询，不需要等待查询结束，因此可以用普通函数。

如果后面有依赖查询结果的操作，才写：

```
onMounted(async () => {
  await load()
  console.log('初始数据加载完成')
})
```

可以记成：

| 需求                         | 写法              |
| ---------------------------- | ----------------- |
| 修改变量、重置表单、打开弹窗 | 普通函数          |
| 发起异步操作，但不等待它     | 可以用普通函数    |
| 等异步结果，再执行后面的代码 | `async` + `await` |

**`async` 不会自动发送请求，也不会把代码放到后台线程；它主要让你能在函数中使用 `await`，并让函数返回 Promise。**
