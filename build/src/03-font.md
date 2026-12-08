# 字体与文本样式

这一章管的都是"文字本身"。区分方法是看前缀：`font-*` 与 `line-height` 属于**字体**（文字的字形、大小、粗细），`text-*` 与 `color` 属于**文本**（文字的排布、对齐、装饰）。

## 属性总览

| 描述 | 属性 | 归类 |
| --- | --- | --- |
| 字体大小 | `font-size` | 字体 |
| 字体粗细 | `font-weight` | 字体 |
| 字体是否倾斜 | `font-style` | 字体 |
| 行高 | `line-height` | 字体 |
| 字体族 | `font-family` | 字体 |
| 字体复合属性 | `font` | 字体（简写） |
| 文本缩进 | `text-indent` | 文本 |
| 文本水平对齐 | `text-align` | 文本 |
| 文本修饰线 | `text-decoration` | 文本 |
| 文字颜色 | `color` | 文本 |

## 字体族 font-family

```css
/* 单一字体 */
font-family: 楷体;

/* 推荐写法：多个字体名，逗号分隔，最后兜底字体族 */
font-family: Microsoft YaHei, Heiti SC, tahoma, arial, Hiragino Sans GB, "\5B8B\4F53", sans-serif;
```

| 规则 | 说明 |
| --- | --- |
| 多个字体名 | 用**英文逗号**隔开，浏览器**从左向右依次查找**，找到第一个系统里装了的就用它 |
| 最后必须兜底 | 结尾写**字体族名**：`sans-serif`（无衬线，推荐）或 `serif`（有衬线） |
| 带空格的字体名 | `Microsoft YaHei` 不需要加引号；含特殊字符或纯数字开头的需要加 |
| Unicode 转义 | `"\5B8B\4F53"` 就是"宋体"，用转义是为了避免文件编码导致中文乱码 |

**无衬线 vs 有衬线**：笔画末端没有小脚的是无衬线（`sans-serif`），有装饰性小脚的是衬线（`serif`）。屏幕阅读推荐无衬线，印刷排版才用衬线。

> [!WARN] 两个致命细节
> 1. 必须是**英文逗号** `,`。写成中文逗号 `，` 会让整条声明失效。
> 2. 结尾的 `sans-serif` 是**通用字体族**，不是具体字体名，必须放在最后作为兜底。写在中间会导致后面所有字体都不生效。

## 字体大小 font-size

```css
p { font-size: 30px; }
```

属性值是文字尺寸，**PC 端网页最常用的单位是 `px`**。`px` 是固定像素，不随浏览器字号设置缩放。

> [!WARN] 别忘单位
> `font-size: 30;` 是无效声明，浏览器直接忽略这一行（且不报错）。除 `0` 以外，字号必须带单位。

## 字体粗细 font-weight

```css
/* 数字写法（开发使用） */
font-weight: 400;   /* 正常 */
font-weight: 700;   /* 加粗 */

/* 关键字写法（等价） */
font-weight: normal;
font-weight: bold;
```

| 效果 | 数字 | 关键字 |
| --- | --- | --- |
| 正常 | `400` | `normal` |
| 加粗 | `700` | `bold` |

> [!WARN] 数字不加单位
> `font-weight: 700px;` 是错的。数字本身就是权重，没有单位。

> [!TIP] 标题的加粗要主动重置
> `h1` ~ `h6`、`strong`、`b` 默认带加粗。做视觉上"细体大标题"时，必须显式写 `font-weight: 400;`，否则标题永远是粗的。项目里所有 `h3` 都写了这一行，原因就在这里。

## 字体倾斜 font-style

```css
font-style: normal;   /* 正常（不倾斜） */
font-style: italic;   /* 倾斜 */
```

这个属性最常见的用途其实是**清除**倾斜：`em` 和 `i` 标签默认是斜体，只想用它们的语义而不想要斜体外观时，写 `font-style: normal;`。

## 行高 line-height

```css
line-height: 30px;   /* 固定值 */

/* 当前标签字号为 16px 时，下面这行等于 32px */
line-height: 2;
```

| 写法 | 含义 |
| --- | --- |
| `数字 + px` | 固定行高 |
| **纯数字** | 当前标签 `font-size` 的**倍数**，无单位 |

> [!WARN] 倍数写法不带 px
> `line-height: 2;` 是"字号的 2 倍"，`line-height: 2px;` 是"2 像素"——后者会把文字压成一团。**纯数字永远不加单位**。

> [!TIP] 单行文字垂直居中的套路
> 让行高等于容器高度，文字就会在容器里垂直居中：容器 `height: 46px;` 配 `line-height: 46px;`。项目里所有导航项、按钮文字都是这么写的。

## 文本缩进 text-indent

```css
text-indent: 20px;   /* 固定值 */
text-indent: 2em;    /* 推荐：1em = 当前标签字号 */
```

**推荐用 `em`**：`1em` 等于当前标签的字号大小，所以字号变了缩进会跟着变。中文段落习惯"首行缩进 2 字符"，写 `text-indent: 2em;` 即可——字号 16px 时自动等于 32px，20px 时自动等于 40px，不用改代码。

> [!WARN] 只影响首行
> `text-indent` 只缩进**第一行**。想让整段文字左缩进，要用 `padding-left` 或 `margin-left`。

## 文本对齐 text-align

```css
text-align: left;     /* 左对齐（默认） */
text-align: center;   /* 居中 */
text-align: right;    /* 右对齐 */
```

> [!WARN] 它让"内容"居中，不是让"盒子"居中
> `text-align: center;` 让盒子**内部的行内内容**（文字、`img`、`inline-block` 元素）居中。它不能让块级盒子自己在父级里居中——那是 `margin: 0 auto;` 的活（见第 4 章）。
> 另外 `text-align` 只管**水平**方向，垂直方向是 `vertical-align` 的事。

## 文本修饰线 text-decoration

```css
text-decoration: none;          /* 无 */
text-decoration: underline;     /* 下划线 */
text-decoration: line-through;  /* 删除线 */
text-decoration: overline;      /* 上划线 */
```

最典型的用法是去掉 `a` 标签默认的下划线：

```css
a {
    color: #333;
    text-decoration: none;
}
```

> [!WARN] underline 与 line-through 别记反
> `underline` 是下划线（在文字**下方**），`line-through` 是删除线（**穿过**文字中间）。

## 文字颜色 color

四种表示方式，开发中最常用后两种：

| 表示方式 | 写法 | 取值范围 | 使用场景 |
| --- | --- | --- | --- |
| 颜色关键字 | `red`、`green`、`blue` | 英文颜色名 | 学习测试 |
| rgb | `rgb(r, g, b)` | 各通道 **0 - 255** | 了解 |
| rgba | `rgba(r, g, b, a)` | `a` 透明度 **0 - 1** | **开发使用**（透明色） |
| 十六进制 | `#RRGGBB` | `#000000`、`#ffcc00` | **开发使用**（设计稿复制） |

```css
color: #00a4ff;                    /* 主题蓝 */
color: #333;                       /* 简写：#333333 */
background-color: rgba(0,0,0,0.42);/* 半透明黑遮罩 */
```

**十六进制简写规则**：每两位数字相同可缩为一位。`#000000` → `#000`，`#ffcc00` → `#fc0`。`#f0c0a0` 不符合规则，不能简写。

> [!WARN] 三个常见错误
> 1. `rgba` 有**四个**参数，少写 `a` 就退化成 `rgb`，透明度失效。
> 2. 透明度写成 `50` 是错的（那是百分数思维），应为 `0.5`。
> 3. 逗号必须是英文逗号。

## font 复合属性

`font` 是字体属性的简写，一个属性对应多个值，各值之间用**空格**隔开，并且**必须按顺序**书写。

```css
div {
    font: italic 700 30px/2 楷体;
}

/* 顺序模板 */
font: 是否倾斜 是否加粗 字号/行高 字体
```

| 位置 | 值 | 对应单一属性 | 示例 |
| --- | --- | --- | --- |
| 1 | 是否倾斜 | `font-style` | `italic` |
| 2 | 是否加粗 | `font-weight` | `700` |
| 3 | **字号/行高** | `font-size` / `line-height` | `30px/2` |
| 4 | 字体 | `font-family` | `楷体` |

**两条硬规则**

1. **字号和字体值必须书写**，否则整条 `font` 声明不生效。
2. **必须按顺序**，交换顺序会导致解析失败。

斜杠 `/` 用来连接字号与行高，`/` 两侧**不留空格**：`30px/2` 正确，`30px / 2` 有风险。

> [!WARN] font 会把没写的子属性重置掉
> `font` 是简写属性，**未写出的子属性会被重置为默认值**，而不是保留原来的值。所以：
> ```css
> p { font-weight: 700; }
> p { font: 14px/1.5 "Microsoft YaHei"; }   /* 上面的 700 被重置为 400 */
> ```
> 稳妥做法二选一：要么把需要的值全写进 `font`，要么把 `font` 写在**最前面**，后面再用单属性覆盖它。

## 本章速查

| 属性 | 作用 | 常用取值 | 默认值 |
| --- | --- | --- | --- |
| `font-family` | 字体族 | 字体名列表，末尾 `sans-serif` | 由系统决定 |
| `font-size` | 字体大小 | `30px` | 16px |
| `font-weight` | 字体粗细 | `400` / `700`、`normal` / `bold` | `400` |
| `font-style` | 是否倾斜 | `normal` / `italic` | `normal` |
| `line-height` | 多行文本行距 | `30px`、`2`（无单位倍数） | 由字体决定 |
| `font` | 字体简写 | `italic 700 30px/2 楷体` | 会重置子属性 |
| `text-indent` | 首行缩进 | `2em`（推荐）、`px` | `0` |
| `text-align` | 水平对齐 | `left` / `center` / `right` | `left` |
| `text-decoration` | 修饰线 | `none` / `underline` / `line-through` / `overline` | `none` |
| `color` | 文字颜色 | `#333`、`rgba(r,g,b,a)` | 继承 |
