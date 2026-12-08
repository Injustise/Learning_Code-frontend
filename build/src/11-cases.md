# 实战案例拆解

这一章把前面所有知识点放回真实代码里。每个案例都是工作区里实际写完的页面，按「目标 → 结构 → 关键 CSS → 用到的知识点」四段拆解，可以直接对照原文看。

## 新闻详情页：纯文字排版

**目标**：一个居中的标题 + 若干段正文，正文首行缩进，图片来源说明用灰色小字。

**结构**：没有布局技巧，纯语义标签。

```html
<h1>五羊星座首发星发射</h1>
<div class="grey">2026-10-22 08:35:11 来源：央视新闻客户端</div>
<p>今天（21日）上午，我国自主研制的五羊星座首发星……</p>
<div class="pic"><img src="../picture/04_01.png" alt="pic"></div>
<p>五羊星座首发星采用非太阳同步低倾角低轨设计……</p>
```

**关键 CSS**

```css
h1 {
    text-align: center;
    font-weight: 400;    /* 清掉 h1 默认加粗 */
    font-size: 30px;
    color: #333;
}
p {
    text-indent: 2em;    /* 首行缩进两字符 */
    font-size: 18px;
    color: #333;
}
.grey {
    font-size: 14px;
    color: #999;         /* 弱化的元信息 */
}
.pic {
    text-align: center;  /* 行内图片居中 */
}
```

**用到的知识点**

- `h1` 默认加粗，要显式 `font-weight: 400` 才能得到细体大标题（3.4）。
- `text-indent: 2em` 而非 `32px`，这样换字号不用改代码（3.7）。
- 图片居中不能靠 `margin: 0 auto`（`img` 是行内块），要用父级 `text-align: center`（3.8）。
- `.grey` 是典型的"局部样式覆盖"——`p` 的颜色是 `#333`，`.grey` 用**类选择器**权重 (0,0,1,0) 覆盖标签的 (0,0,0,1)（2.7）。

> [!TIP] 这个页面的价值
> 它证明了"排版类页面只需要语义标签 + 文本属性"。不需要任何 `div` 容器、不需要定位。判断依据是内容本身有没有结构含义。

## 人物简介页：语义标签与图片属性

**目标**：标题 + 分割线 + 正文（含链接）+ 图片 + 列表 + 插入/加粗等行内语义。

**关键代码**

```html
<h1 class="header">若叶睦</h1>
<hr>
<p>曾是 <a href="https://...">CRYCHIC</a> 的吉他手，
   <a href="https://...">丰川祥子</a> 的青梅竹马。</p>

<img src="../picture/test01.jpg" alt="mortis" title="mortis" width="250">

<ul>
    <li>其中格外<strong>喜欢黄瓜</strong>。
        <ins>Ave Mujica解散风波</ins>过去后她表示想改<strong>换种苦瓜</strong>了。</li>
</ul>

<a href="./01_祥move.html" target="_blank">祥、移動</a>
```

**用到的知识点**

| 写法 | 说明 |
| --- | --- |
| `alt` | 图片加载失败时显示，供屏幕阅读器朗读 |
| `title` | 鼠标悬停时显示的文字 |
| `width="250"` | 只写宽度，高度自动等比缩放 |
| `target="_blank"` | 新标签页打开 |
| `strong` / `ins` | 语义化的加粗 / 插入内容 |
| `hr` | 语义上的主题分隔线 |

> [!WARN] width 只写一个值
> `width="250"` 时高度按原图比例自动计算。如果同时写 `width` 和 `height`，比例与原图不一致就会**变形**。除非确实需要非等比缩放，否则只写宽度。

## 热词按钮：显示模式与行高居中

**目标**：五个竖排的蓝色块，文字白色水平垂直居中，悬停变色。

**关键 CSS**

```css
a {
    display: block;      /* 行内元素 → 块级，才能设宽高且独占一行 */
    width: 200px;
    height: 80px;
    background-color: #3064bb;

    text-decoration: none;
    font-size: 18px;
    line-height: 80px;   /* 行高 = 高度 → 单行文字垂直居中 */
    text-align: center;  /* 水平居中 */
    color: #fff;
}

a:hover {
    background-color: #608dd9;
}
```

**用到的知识点**

- `a` 是行内元素，不能设宽高，必须 `display: block`（4.13）。
- **单行文字垂直居中 = 行高等于容器高度**（3.6）。这是最快、最不依赖布局方案的居中方式。
- `text-decoration: none` 去掉链接默认下划线（3.9）。
- `:hover` 只改背景色，其余继承（2.5）。

> [!TIP] 为什么不用 Flex 居中
> 单行文字用 `line-height` 一行就能解决，比 `display: flex` 少两行且不改变元素性质。**能用属性解决的就不要上布局方案**。

## 圆角卡片

**目标**：白底卡片，圆形头像，标题 + 描述，整体居中。

```css
.card {
    margin: 50px auto;   /* 水平居中 */
    padding: 40px;

    width: 270px;
    height: 250px;
    background-color: #fff;

    text-align: center;  /* 内部所有行内内容居中 */
    border-radius: 10px; /* 卡片圆角 */
}
```

```html
<div class="card">
    <img style="border-radius: 50%;" src="../picture/test02.jpg" alt="mortis">
    <h3>MORTIS</h3>
    <p>忘却死亡，迎接新生</p>
</div>
```

**用到的知识点**

| 效果 | 实现 |
| --- | --- |
| 卡片居中 | `margin: 50px auto`（盒子必须有宽度） |
| 卡片圆角 | `border-radius: 10px` |
| 圆形头像 | `border-radius: 50%`（图片本身是正方形） |
| 内容居中 | 父级 `text-align: center` |

> [!WARN] 圆形头像的前提
> `border-radius: 50%` 只有在**正方形**图片上才是正圆。原图是长方形的话会得到椭圆，需要先裁剪或限定宽高。

## Banner：背景图与行内块按钮

**目标**：整块背景图，右对齐的标题与按钮，按钮悬停变色。

```css
.banner {
    height: 500px;

    background-image: url(../picture/bg01.png);
    background-repeat: no-repeat;
    background-size: cover;      /* 铺满，宁可裁切 */

    text-align: right;           /* 内容整体右对齐 */
}

.banner a {
    display: inline-block;       /* 行内块：能设宽高，又能和文字同行 */
    width: 125px;
    height: 40px;
    border-radius: 8px;
    background-color: #66ccff;

    font-size: 20px;
    line-height: 40px;
    text-align: center;
    text-decoration: none;
    color: #fff;
}

.banner a:hover {
    background-color: #FF4F8B;
}
```

**用到的知识点**

- `background-size: cover` 让背景图完整覆盖且保持比例（5.4）。
- 按钮是 `a`，默认行内，**必须 `display: inline-block`** 才能设宽高（4.13）。
- 按钮文字垂直居中仍用 `line-height: 40px`（3.6）。
- `text-align: right` 让整块内容靠右，比逐个设 `margin-left` 更省事（3.8）。

> [!TIP] inline-block vs block 的选择
> 需要"能设宽高"且"和别的行内元素同行" → `inline-block`。
> 需要"独占一行"或"整块可点" → `block`。
> 导航里的 `a` 通常用 `block`（整行都可点），按钮用 `inline-block`（并排）。

## 新闻列表：小标签与背景图图标

**目标**：一个 360px 宽的小模块，顶部一个橙色上边框的"新闻"标签，下面六条带闪电图标的列表项。

```css
.news .head a {
    display: inline-block;
    margin: -1px;                 /* 盖住父级 1px 边框，让标签与边框严丝合缝 */

    width: 48px;
    height: 34px;
    border-top: 3px solid #ff8400;
    border-right: 1px solid #dbdee1;
    background-color: #fff;

    text-align: center;
    line-height: 32px;            /* 34 - 2(边框) = 32 */
    font-size: 14px;
    color: #333;
}

.news .list a {
    padding-left: 20px;           /* 给图标让出位置 */
    background: url(../picture/lightning.png) no-repeat 0 center / 16px 16px;
    font-size: 12px;
    line-height: 24px;
    color: #666;
}
```

**用到的知识点**

- **负 margin 消除边框叠加**：父级有 `border: 1px`，标签自身也要贴边，用 `margin: -1px` 抵消，否则标签会比父级边缘缩进一像素（4.4）。
- **行高补偿边框**：容器高 34px、上下边框各 1px，内容高 32px，所以 `line-height` 要写 32 而非 34（4.1）。
- **背景图做前置图标**：`padding-left` 让位 + `background-position: 0 center` 钉在左侧垂直居中 + `/ 16px 16px` 控制图标尺寸（5.2 / 5.7）。

> [!TIP] 这是最轻量的"文字带图标"方案
> 不需要额外标签、不需要伪元素、不需要 flex。一条 `background` 简写就够。缺点是图标尺寸固定、不能换色。

## Flex 弹性容器

**目标**：1200×418 的容器内，四个 500×88 的横条，两行两列，行与行、列与列之间均匀分布。

```css
.box ul {
    display: flex;
    flex-wrap: wrap;                    /* 允许换行 */
    justify-content: space-between;     /* 主轴：两端对齐 */
    align-content: space-between;       /* 侧轴：行之间均匀分布 */
    height: 418px;
    padding: 80px 40px;
}

.box li {
    display: flex;      /* 每个卡片内部再套一层 flex，做图文并排 */
    width: 500px;
    height: 88px;
    background-color: #fff;
}

.box .pic { margin-right: 15px; }
```

**用到的知识点**

- `flex-wrap: wrap` 是前提，不写就是四个卡片挤在一行被压缩（7.2）。
- **`justify-content` 管主轴、`align-content` 管多行**，两者同时用才能"行列都均匀"（7.2）。
- `align-content` 只对多行生效——这也是为什么必须有 `flex-wrap`。
- 外层 flex 排布卡片，内层 flex 排布"图 + 文"，**flex 可以嵌套**（7.2）。

> [!WARN] 高度必须写死才能看到 align-content
> `align-content` 分配的是"行与行之间"的空白。如果容器高度由内容撑开，没有多余空间可分配，就完全看不出效果。本例必须写 `height: 418px`。

## 轮播图：定位与 hover

**目标**：图片轮播结构，左右箭头默认隐藏、悬停出现，底部两个小圆点指示器。

```css
.banner {
    position: relative;   /* 子绝父相：给下面三个绝对定位元素当参照 */
    width: 534px;
    height: 312px;
    overflow: hidden;     /* 裁掉第二张图 */
}

.banner img {
    display: block;       /* 消除图片底部缝隙 */
    width: 534px;
    height: 312px;
    border-radius: 12px;
}

.banner ul { display: flex; }   /* 两张图横向排列 */

/* 左右箭头 */
.banner .prev,
.banner .next {
    display: none;        /* 默认隐藏 */
    position: absolute;
    top: 50%;
    transform: translateY(-50%);   /* 垂直居中 */

    width: 20px;
    height: 30px;
    background-color: rgba(0,0,0,0.3);
}

.banner:hover .prev,
.banner:hover .next {
    display: block;       /* 悬停整块时出现 */
}

/* 底部指示点 */
.banner ol {
    display: flex;
    position: absolute;
    bottom: 20px;
    left: 50%;
    transform: translateX(-50%);   /* 水平居中 */

    background-color: rgba(255,255,255,0.3);
    border-radius: 10px;
}
```

**用到的知识点**

| 效果 | 实现 |
| --- | --- |
| 子元素相对父级定位 | 父 `position: relative` + 子 `position: absolute`（8.3） |
| 垂直居中（已知高度未知也行） | `top: 50%` + `translateY(-50%)`（8.6） |
| 水平居中 | `left: 50%` + `translateX(-50%)`（8.6） |
| 悬停显示 | `.banner:hover .prev { display: block; }`（2.5） |
| 裁掉多余图片 | `overflow: hidden`（4.10） |
| 消除图片底部缝隙 | `img { display: block; }`（9.4） |
| 半透明遮罩 | `rgba(0,0,0,0.3)`（3.10） |
| 单侧圆角 | `border-radius: 0 15px 15px 0`（4.11） |

> [!TIP] 这个页面把所有定位知识串起来了
> - **子绝父相**解决"箭头放在图片上"；
> - **translate 居中**解决"箭头垂直居中、圆点水平居中"；
> - **hover 后代选择器**解决"悬停才显示"——注意选择器是 `.banner:hover .prev`，意思是"当 banner 被悬停时，它内部的 prev"。

## 学成在线：完整项目分层

这是唯一一个完整的多模块页面（1200px 版心 + 五个大区块），也是前面所有知识的综合应用。

### 文件分层

```text
08_study/
|-- index.html          结构
|-- css/
|   |-- base.css        重置 + 全局字体
|   `-- index.css       页面样式（395 行）
|-- images/             固定素材（logo、搜索图标、箭头）
`-- uploads/            内容图（banner、课程封面、用户头像）
```

### 版心与双层结构

```css
.wrapper {
    margin: 0 auto;
    width: 1200px;
}

.header {
    height: 100px;
    background-color: #fff;    /* 外层铺满 */
}
.header .wrapper {
    display: flex;             /* 内层限宽并横向排列 */
    padding-top: 30px;
}
```

### 头部四件套：logo / 导航 / 搜索 / 用户

```css
/* logo 用背景图 + 隐藏文字（SEO 友好） */
.logo a {
    display: block;
    width: 195px;
    height: 40px;
    background-image: url(../images/logo.png);
    font-size: 0;              /* 把文字"藏"起来，仍保留在 DOM 里 */
}

/* 搜索框：flex 让 input 吃掉剩余宽度 */
.search {
    display: flex;
    width: 412px;
    height: 40px;
    background-color: #f3f5f7;
    border-radius: 20px;
}
.search input {
    flex: 1;                   /* 占满除图标外的宽度 */
    background-color: transparent;
    border: 0;
    outline: none;             /* 去掉焦点框 */
}

/* 搜索图标：父级 flex 下的子项，align-self 单独居中 */
.search a {
    align-self: center;
    width: 16px;
    height: 16px;
    background-image: url(../images/search.png);
}
```

> [!TIP] 三个值得抄的技巧
> 1. **`font-size: 0` 隐藏文字**：logo 用背景图显示，但 HTML 里仍写 `<a>study</a>` 供搜索引擎识别。`font-size: 0` 让文字不可见又不从 DOM 移除。
> 2. **`flex: 1` 吃掉剩余宽度**：搜索框宽度固定 412，图标固定 16，`input` 用 `flex: 1` 自动占满中间，不用算减法。
> 3. **`align-self: center` 单独居中**：`input` 需要撑满高度，图标只需要垂直居中，两者对齐方式不同，所以图标单独用 `align-self`。

### Banner：侧导航 + 课程表

```css
.banner {
    height: 420px;
    background-color: #0092cb;
}
.banner .wrapper {
    display: flex;
    justify-content: space-between;    /* 左导航贴左，课程表贴右 */
    height: 420px;
    background-image: url(../uploads/banner.png);
}

.banner .left {
    width: 190px;
    background-color: rgba(0,0,0,0.42);  /* 半透明黑，让背景图透出来 */
}

/* 课程表垂直居中：align-self 在父级 flex 下单独生效 */
.banner .right {
    align-self: center;
    width: 218px;
    height: 305px;
    background-color: #209dd5;
    border-radius: 10px;
}
```

**左侧导航每项带右箭头**：

```css
.banner .left a {
    display: block;
    height: 46px;
    line-height: 46px;
    background: url(../images/right.png) no-repeat right center;
    color: #fff;
}
.banner .left a:hover {
    background: url(../images/right-hover.png) no-repeat right center;
    color: #00a4ff;
}
```

这是"**用背景图换图实现 hover 换图标**"的经典写法：不需要额外元素，改一条 `background` 就完成图标切换。

### 五列卡片：228px 的算法

```css
.bd ul {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
}
.bd li {
    width: 228px;         /* 1200 / 5 = 240，留 12 间隙 → 228 */
    height: 271px;
    margin-bottom: 14px;
}
```

**为什么是 228**：版心 1200，一行 5 个，平均 240，但 `space-between` 需要间隙，所以卡片取 228，剩下的 12px 由 `justify-content` 自动分配成 4 个间隙（每个 3px 视觉上偏窄，实际搭配 `margin` 微调）。

> [!WARN] 最后一行不满时的坑
> `justify-content: space-between` 在最后一行不满时，会把剩余元素**两端撑开**，导致最后一行"孤零零两个卡片分居左右"。解决办法：给容器加 `justify-content: flex-start` 配合固定 `margin`，或者补足数量的占位元素。

### 页脚：三列分组

```css
.footer .wrapper {
    display: flex;
    justify-content: space-between;
}
.footer .right {
    display: flex;
}
.footer .right dl {
    margin-right: 130px;
}
```

```html
<div class="right">
    <dl>
        <dt>合作伙伴</dt>
        <dd><a href="#">合作机构</a></dd>
        <dd><a href="#">合作老师</a></dd>
    </dl>
    <!-- 重复三组 -->
</div>
```

`dt` 是列标题、`dd` 是列内链接，一个 `dl` 就是一列（1.4）。

### 这个项目覆盖的知识点

| 区块 | 主要知识点 | 章节 |
| --- | --- | --- |
| base.css | 重置、`font` 复合、继承 | 2.7 / 3.11 / 4.6 |
| wrapper | 版心居中 `margin: 0 auto` | 4.4 |
| header | flex 横向排列、`flex: 1`、`align-self` | 7.2 / 7.3 |
| logo | 背景图 + `font-size: 0` | 5.2 |
| search | 表单重置 `border: 0` `outline: none` | 4.6 |
| banner | 双层背景、`rgba` 遮罩、`align-self` | 5.4 / 3.10 / 7.3 |
| 左导航 | 背景图 hover 换图、`line-height` 居中 | 5.7 / 3.6 |
| 课程表 | `border-radius`、`dl` 分组 | 4.11 / 1.4 |
| 卡片列表 | `flex-wrap` + `space-between` + 228 算法 | 7.2 |
| 页脚 | `dl` 三列、flex 分布 | 1.4 / 7.2 |

> [!TIP] 复盘建议
> 这个项目真正的难点不是某个属性，而是**尺寸链条**：1200 版心 → 228 卡片 → 156 图片高 → 115 文字区。任何一环改动都要重算后面。这也是为什么第 10 章强调"先定尺寸再调位置"。
