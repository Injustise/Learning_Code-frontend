# HTML：结构与语义

判断标准只有一条：**标签名要能描述内容是什么**，而不是"看起来像什么"。

## 文档骨架

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>页面标题</title>
    <link rel="stylesheet" href="./css/index.css">
    <link rel="shortcut icon" href="favicon.ico">
</head>
<body> 页面内容 </body>
</html>
```

- `<!DOCTYPE html>`：HTML5 声明，不写会进怪异模式
- `lang="zh-CN"`：语言声明，中文页面要改，影响朗读与翻译提示
- `charset="UTF-8"`：**必须在 head 最前**，否则中文乱码
- `viewport`：移动端适配开关，PC 页也建议保留
- `title`：浏览器标签页文字，SEO 权重最高
- ▲ `charset` 放晚了会出现"中文全是乱码且刷新也不好"

## 文本与语义标签

- 标题 `h1`~`h6`：按层级用，`h1` 全页只一个
- 段落 `p`；换行 `br`；分割线 `hr`
- `strong` 重要（加粗）· `em` 强调（倾斜）· `ins` 插入（下划线）· `del` 删除（删除线）
- 四者都是双标签，且**带语义**，优于纯表现型的 `b` / `i`
- `div` 块级容器，独占一行；`span` 行内容器，不换行；两者**无语义**
- 字符实体：`&nbsp;` 空格 · `&lt;` 小于号 · `&gt;` 大于号 · `&amp;` 与号
- ▲ 连续多个普通空格会被折叠成一个，要多个空格必须写多个 `&nbsp;`
- ▲ 展示 HTML 源码时尖括号必须转义，否则被当标签渲染

## 列表与表格

| 列表 | 结构 | 用途 |
| --- | --- | --- |
| 无序 | `ul > li` | 不需要顺序的并列项 |
| 有序 | `ol > li` | 需要顺序的步骤 |
| 定义 | `dl > dt + dd` | 标题 + 描述成对出现 |

- `ul` / `ol` 内**只能放 `li`**；`dl` 内**只能放 `dt` / `dd`**
- `li` / `dt` / `dd` 内部可放任意内容
- `dt` 与 `dd` 是**同级兄弟**，一个 `dt` 可对应多个 `dd`
- ▲ 在 `ul` 里直接写文字或 `div` 是非法结构，必须包进 `li`

**表格三层嵌套**：`table > tr > td/th`

- `th` 表头（自动加粗居中）· `td` 内容 · `tr` 行
- `thead` / `tbody` / `tfoot`：语义分区，属"了解"级，不加也能显示
- 合并：`rowspan` 跨行（保留**最上**格）· `colspan` 跨列（保留**最左**格）
- 合并三步：定位目标 → 保留一格加属性 → **删掉其余格子**
- ▲ 表格默认没有边框线，要 `border="1"` 或用 CSS
- ▲ 只加 `rowspan` 不删 `td`，整行会多一格、表格向右错位

## 表单

```html
<form action="">
    <label>姓名：<input type="text" placeholder="请输入"></label>
    <label><input type="radio" name="gender" checked> 男</label>
    <label><input type="checkbox" checked> 已阅读</label>
    <input type="file" multiple>
    <select><option>北京</option><option selected>上海</option></select>
    <textarea>默认文字</textarea>
    <button>提交</button>
    <button type="reset">重置</button>
    <button type="button">普通</button>
</form>
```

| `type` | 功能 | 关键属性 |
| --- | --- | --- |
| `text` | 单行文本 | `placeholder` |
| `password` | 密码（掩码显示） | `placeholder` |
| `radio` | 单选 | `name` 分组、`checked` |
| `checkbox` | 多选 | `checked` |
| `file` | 上传 | `multiple` 多选文件 |

- `radio` 靠**同名 `name`** 分组，同组互斥
- 布尔属性只写名字：`checked` / `selected` / `multiple` / `controls`
- `label` 两种写法：`for` = 控件 `id`；或把控件**包在 label 内**
- `label` 的作用是把点击范围扩大到文字
- ▲ 漏写 `name` 或拼写不一致 → 两个 radio 变成"都能选"
- ▲ 表单内 `<button>` 不写 type 默认 `submit`，点击会提交并刷新页面
- ▲ `reset` 恢复的是**初始值**，不是清空
- ▲ `textarea` 是双标签，标签内缩进会显示成空格

## 多媒体与超链接

- `img`：`src` 路径 · `alt` 替代文字（**必写**）· `title` 悬停提示 · `width` 只写一个值保持等比
- `a`：`href` 目标 · `target="_blank"` 新页打开 · `href="#"` 回顶部
- `video` / `audio`：`controls` 显示控制条（布尔属性）
- 路径：`./` 当前目录 · `../` 上一级
- ▲ `img` 路径相对 **HTML 文件**；`background` 路径相对 **CSS 文件**，两者基准不同
- ▲ 同时写死 `width` 和 `height` 且比例不符 → 图片变形
