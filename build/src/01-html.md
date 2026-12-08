# HTML 结构与内容

HTML 决定"页面上有什么"，CSS 决定"长什么样"。这一章只关心第一件事：用正确的标签把内容组织成有意义的结构。

判断标准只有一条：**标签名要能描述内容是什么**，而不是"看起来像什么"。需要一行文字加粗，用 `strong` 不用 `b`；需要划分区域，用 `div` 加语义化的 class，而不是一堆无意义的容器。

## 文档骨架与 head

任何页面都从同一副骨架开始。VS Code 输入 `!` 回车即可生成，但要知道每一行的作用。

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>页面标题</title>
</head>
<body>

</body>
</html>
```

**每一行的作用**

| 行 | 作用 | 说明 |
| --- | --- | --- |
| `<!DOCTYPE html>` | 文档类型声明 | 告诉浏览器按 HTML5 解析；不写会进入怪异模式 |
| `<html lang="en">` | 根元素 | `lang` 声明语言，中文页面应改为 `zh-CN` |
| `<meta charset="UTF-8">` | 字符编码 | **必须写在 head 最前面**，否则中文乱码 |
| `viewport` | 视口设置 | 移动端适配的开关，PC 页面也建议保留 |
| `<title>` | 网页标题 | 显示在浏览器标签页，也是 SEO 权重最高的位置 |
| `<body>` | 页面主体 | 所有可见内容都写在这里 |

> [!WARN] charset 的位置
> `<meta charset="UTF-8">` 必须尽量靠前。放在 `<title>` 之后、或放在大量中文内容之后，浏览器可能已经用错误编码解析了前面的字节，中文就变成乱码——而且刷新也不一定恢复。

## 文本格式化与字符实体

### 语义化的四个行内标签

| 标签 | 效果 | 语义 |
| --- | --- | --- |
| `strong` | 加粗 | 重要内容 |
| `em` | 倾斜 | 强调 |
| `ins` | 下划线 | 新插入的内容 |
| `del` | 删除线 | 已删除的内容 |

这四个标签都是**双标签**。它们与 `b` / `i` 的区别在于带语义：屏幕阅读器会重读 `strong` 的内容，而 `b` 只是视觉加粗。

### 字符实体

HTML 里有些字符有特殊含义，直接写会被解析器吃掉，必须用实体表示。

| 显示结果 | 描述 | 实体名称 |
| --- | --- | --- |
| （空格） | 不换行空格 | `&nbsp;` |
| `<` | 小于号 | `&lt;` |
| `>` | 大于号 | `&gt;` |
| `&` | 与号 | `&amp;` |

```html
<!-- 想显示多个连续空格，必须用 &nbsp; -->
<p>前端&nbsp;&nbsp;&nbsp;学习</p>

<!-- 想在页面上展示一段标签源码，必须转义尖括号 -->
<p>&lt;div&gt; 是一个块级标签</p>
```

> [!WARN] 三个高频错误
> 1. 实体**漏写分号**（写成 `&nbsp`）会解析失败，页面上直接显示原始字符。
> 2. HTML 中连续多个普通空格会被折叠成**一个**，这是排版规则不是 bug。
> 3. 要展示 HTML 源码时，`<` 和 `>` 必须转义，否则浏览器会把源码当标签渲染，页面上什么都看不到。

## 布局容器 div 与 span

`div` 和 `span` 是**无语义**的布局标签，本身不表达任何内容含义，只用于划分区域、摆放内容。

```html
<div>div 标签，独占一行</div>
<span>span 标签，不换行</span>
```

| 标签 | 显示模式 | 用途 |
| --- | --- | --- |
| `div` | 块级，独占一行 | 划分大区域：头部、导航、主体、页脚 |
| `span` | 行内，不换行 | 在一行文字内部做局部修饰 |

哪个用得多取决于"要不要占一整行"，与内容类型无关。

> [!TIP] 什么时候不该用 div
> `div` 是最后的选择。能用 `header` / `nav` / `main` / `footer` / `section` / `article` 表达的时候，语义标签更利于 SEO 和无障碍。初学阶段用 `div` + class 完全可以，但要知道这是"没有更好选择"的结果。

## 列表：ul / ol / dl

三种列表都是"**外层容器 + 内层条目**"的嵌套结构，区别在于顺序性与层级关系。

```html
<!-- 无序列表：不需要规定顺序 -->
<ul>
    <li>第一项</li>
    <li>第二项</li>
</ul>

<!-- 有序列表：需要规定顺序 -->
<ol>
    <li>第一步</li>
    <li>第二步</li>
</ol>

<!-- 定义列表：标题 + 描述成对出现 -->
<dl>
    <dt>列表标题</dt>
    <dd>列表描述 / 详情</dd>
</dl>
```

| 列表 | 外层 | 内层 | 用途 |
| --- | --- | --- | --- |
| 无序列表 | `ul` | `li` | 排列整齐、**不需要**规定顺序的区域 |
| 有序列表 | `ol` | `li` | 排列整齐、**需要**规定顺序的区域 |
| 定义列表 | `dl` | `dt`（标题）、`dd`（描述） | 标题与释义成对出现的内容 |

**嵌套规则（最容易错的地方）**

- `ul` 和 `ol` 里面**只能放 `li`**，不能直接写文字或 `div`。
- `dl` 里面**只能放 `dt` 和 `dd`**。
- `li`、`dt`、`dd` 内部**可以放任何内容**，包括图片、链接、甚至另一个列表。

```html
<!-- 正确：文字在 li 内部 -->
<ul>
    <li>首页</li>
</ul>

<!-- 错误：文字直接放在 ul 里 -->
<ul>
    首页
    <li>课程</li>
</ul>
```

> [!WARN] dt 与 dd 是同级
> `dd` 不是嵌在 `dt` 里的，两者是**平级兄弟**。一个 `dt` 可以对应多个 `dd`，见下面的页脚导航写法。

```html
<!-- 网页底部分组导航：dt 是列标题，dd 是列内的每个链接 -->
<dl>
    <dt>合作伙伴</dt>
    <dd>合作机构</dd>
    <dd>合作老师</dd>
</dl>
```

## 表格：结构、表头与合并

表格是**三层嵌套**：`table` 套 `tr`（行），`tr` 套 `td` / `th`（单元格）。不能跳过 `tr` 直接写 `td`。

```html
<table border="1">
    <thead>
        <tr>
            <th>姓名</th>
            <th>语文</th>
            <th>数学</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>张三</td>
            <td>88</td>
            <td>100</td>
        </tr>
    </tbody>
    <tfoot>
        <tr>
            <td>总结</td>
            <td colspan="2">全市第一</td>
        </tr>
    </tfoot>
</table>
```

| 标签 | 说明 |
| --- | --- |
| `table` | 表格 |
| `tr` | 行（table row） |
| `th` | **表头**单元格（自动加粗、居中） |
| `td` | **内容**单元格 |
| `thead` / `tbody` / `tfoot` | 头部 / 主体 / 底部区域，属"了解"级，用于语义划分 |

> [!WARN] 表格默认没有边框线
> 这是初学最容易误判的一点：没写 `border` 属性时，页面上看不到任何线，但表格结构是好的。加 `border="1"` 才会出现线条。实际开发中用 CSS 的 `border-collapse: collapse` 控制，属性写法只用于练习。

### 单元格合并

合并的本质是"**保留一个格子，删掉其余格子**"。属性值必须是数字，表示要跨的行数或列数。

| 合并方式 | 保留哪个单元格 | 属性 | 说明 |
| --- | --- | --- | --- |
| 跨行合并 | 保留**最上**的 | `rowspan` | 竖着并，管行 |
| 跨列合并 | 保留**最左**的 | `colspan` | 横着并，管列 |

三个步骤，缺一不可：

1. 明确要合并的目标区域。
2. 保留最左/最上的单元格，加上 `rowspan` 或 `colspan`，取值是要合并的**格子数量**。
3. **删掉被合并的其余单元格**。

```html
<!-- 跨列：末行"总结"后面横跨两列 -->
<tr>
    <td>总结</td>
    <td colspan="2">全市第一</td>
</tr>

<!-- 跨行：数学列的 100 由两行并成一格 -->
<tr>
    <td>张三</td>
    <td rowspan="2">100</td>
</tr>
<tr>
    <td>李四</td>
    <!-- 此处不再写数学单元格 -->
</tr>
```

> [!WARN] 只加属性不删格子 = 表格错位
> 最常见的错误是给第一个格子加了 `rowspan="2"`，却忘了删掉下一行对应的 `td`。这时下一行会多出一个格子，整张表向右错位。判断标准：合并后每行 `td` 的**实际数量**不再相等，这是正常的，不要为了"看起来整齐"补回空格子。

## 表单：收集用户输入

表单是 HTML 里控件最多、属性最碎的一块。核心只有一个标签 `input`，靠 `type` 切换功能。

```html
<form action="">
    <label>姓名：<input type="text" placeholder="请输入真实姓名"></label>
    <br>
    <label>密码：<input type="password" placeholder="请输入密码"></label>
    <br>
    <label>性别：</label>
    <label><input type="radio" name="gender" checked> 男</label>
    <label><input type="radio" name="gender"> 女</label>
    <br>
    <label>爱好：<input type="checkbox" checked> 敲前端代码</label>
    <br>
    <label>城市：
        <select>
            <option>北京</option>
            <option selected>上海</option>
        </select>
    </label>
    <br>
    <label>描述：<textarea>默认提示文字</textarea></label>
    <br>
    <button>注册</button>
    <button type="reset">重新填写</button>
</form>
```

### input 的 type 取值

| type 值 | 说明 | 关键属性 |
| --- | --- | --- |
| `text` | 文本框，单行文本 | `placeholder` |
| `password` | 密码框，输入显示为圆点 | `placeholder` |
| `radio` | 单选框 | `name` 分组、`checked` 默认选中 |
| `checkbox` | 多选框（复选框） | `checked` 默认选中 |
| `file` | 上传文件 | `multiple` 允许多选 |

### 单选与多选的核心区别

```html
<!-- 单选：name 相同 = 同一组 = 互斥 -->
<input type="radio" name="gender" checked> 男
<input type="radio" name="gender"> 女

<!-- 多选：可以同时勾选多个 -->
<input type="checkbox" checked> 敲前端代码
<input type="checkbox"> 敲 HTML 代码
```

| 属性 | 作用 | 说明 |
| --- | --- | --- |
| `name` | 控件分组 | **同组只能选中一个**；`gender` 与 `Gender` 是两个组 |
| `checked` | 默认选中 | 布尔属性，只写属性名，不加 `="true"` |
| `multiple` | 文件多选 | 布尔属性，只写属性名 |

> [!WARN] 漏写 name 是单选失效的头号原因
> 两个 `radio` 都没写 `name`，或者拼写不一致（大小写、单复数），就会变成"两个都能选"，完全失去单选效果。这不是浏览器 bug。

### label：扩大点击范围

`label` 让"点文字"也能选中控件，有两种写法：

```html
<!-- 写法一：for 与 id 关联 -->
<input type="radio" id="man">
<label for="man">男</label>

<!-- 写法二：把控件包在 label 内部，不需要任何属性 -->
<label><input type="radio"> 女</label>
```

- 写法一的关键是 **`for` 的值 = 控件的 `id` 值**，两者必须完全一致。
- 支持 `label` 扩大点击范围的控件：文本框、密码框、上传文件、单选框、多选框、下拉菜单、文本域。

### 其余控件的要点

| 控件 | 写法 | 要点 |
| --- | --- | --- |
| 文本域 | `<textarea>默认文字</textarea>` | **双标签**，必须成对；标签内的缩进会显示成空格 |
| 下拉菜单 | `select` 套 `option` | `selected` 指定默认项；不写则默认第一项 |
| 按钮 | `<button type="">按钮</button>` | 不写 `type` 默认 `submit` |

**button 的三种 type**

| type 值 | 行为 |
| --- | --- |
| `submit` | 提交表单（**默认**） |
| `reset` | 恢复控件到 HTML 里写的初始值（不是清空） |
| `button` | 普通按钮，无内置行为，配合 JavaScript |

> [!WARN] 表单里的普通按钮忘了写 type
> 在 `<form>` 里写 `<button>删除</button>` 想做个普通按钮，结果点一下就**提交表单并刷新页面**。必须显式写 `type="button"`。这是表单页面最常见的意外刷新原因。

> [!TIP] reset 不是清空
> `reset` 恢复的是页面**初始值**。如果 HTML 里写了 `<input value="张三">`，reset 之后仍然是"张三"，而不是空。

## 多媒体与其他常用标签

```html
<!-- 图片：src 路径，alt 是加载失败时的替代文字 -->
<img src="./images/1.jpg" alt="描述性文字" title="鼠标悬停提示" width="250">

<!-- 超链接：target="_blank" 新标签页打开 -->
<a href="https://example.com" target="_blank">跳转</a>

<!-- 视频：controls 显示控制条（布尔属性） -->
<video src="./video/test.mp4" controls></video>

<!-- 水平分割线 -->
<hr>
```

| 属性 | 所属 | 作用 |
| --- | --- | --- |
| `src` | img / video | 资源路径（相对 / 绝对 / 网络地址） |
| `alt` | img | 图片加载失败时显示的文字，同时供屏幕阅读器朗读 |
| `title` | img / a | 鼠标悬停时显示的文字 |
| `href` | a | 跳转目标；`#` 表示当前页（回到顶部） |
| `target` | a | `_blank` 新页面打开 |
| `controls` | video / audio | 显示播放控制条 |

> [!WARN] alt 不是可选项
> `alt` 写得敷衍（`alt="图片"`）等于没写。它承担三件事：图片损坏时的替代说明、屏幕阅读器的朗读内容、搜索引擎的图片理解。装饰性图片才写 `alt=""`（空值），表示"不必朗读"。

> [!NOTE] 路径写法
> - `./` 当前目录，`../` 上一级目录。
> - 图片路径相对于 **HTML 文件**所在位置；CSS 里的图片路径相对于 **CSS 文件**所在位置——这是最容易错位的一处，两者基准不同。

## 本章速查

| 要做的事 | 标签 / 属性 |
| --- | --- |
| 语义化加粗 / 强调 | `strong` / `em` |
| 显示空格 / 尖括号 | `&nbsp;` / `&lt;` `&gt;` |
| 划分区域 | `div`（块）/ `span`（行内） |
| 无序 / 有序 / 定义列表 | `ul>li` / `ol>li` / `dl>dt+dd` |
| 表格三层结构 | `table > tr > td/th` |
| 合并单元格 | `rowspan`（跨行）/ `colspan`（跨列） |
| 单选框分组 | `name` 相同 |
| 默认选中 | `checked`（radio/checkbox）、`selected`（option） |
| 扩大点击范围 | `label` + `for`/`id`，或包裹控件 |
| 多行文本 | `textarea`（双标签） |
| 文件多选 | `input type="file" multiple` |
| 按钮类型 | `button type="submit/reset/button"` |
