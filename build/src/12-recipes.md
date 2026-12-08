# 布局配方库

这一章按「**你要解决什么问题**」组织，不按属性组织。遇到具体问题时从这里入手，比翻属性表快得多。

每个配方都标注了来源章节，需要理解原理时按编号回查。

## 居中问题

居中是最常遇到的问题，也是方法最多的一类。按场景选：

| 场景 | 方案 | 代码核心 |
| --- | --- | --- |
| 块级盒子水平居中 | `margin: 0 auto` | 必须有 `width` |
| 行内内容（文字/图片）水平居中 | 父级 `text-align: center` | — |
| 单行文字垂直居中 | `line-height` = 容器高度 | 只能单行 |
| 块级盒子双向居中（现代） | Flex | 三行 |
| 元素/弹窗双向居中（需悬浮） | 绝对定位 + transform | 三层 |
| 行内元素垂直居中 | `vertical-align: middle` | 只对行内/行内块 |

### 水平居中

```css
/* 块级盒子 */
.box {
    width: 400px;
    margin: 0 auto;
}

/* 行内内容（文字、img、inline-block） */
.father {
    text-align: center;
}
```

> [!WARN] 两种方式不能混用
> `margin: 0 auto` 对**行内元素**无效（`span`、`a` 默认是行内）。
> `text-align: center` 对**块级元素自身**无效，它只让内部的行内内容居中。

### 单行文字垂直居中

```css
.btn {
    height: 46px;
    line-height: 46px;   /* 等于高度 */
}
```

这是最轻量的垂直居中，导航项、按钮、标签全部适用。**限定条件是单行**——多行文字用它会挤在一起。

### Flex 双向居中（推荐）

```css
.center {
    display: flex;
    justify-content: center;
    align-items: center;
}
```

### 绝对定位双向居中（元素需悬浮）

```css
.center {
    position: absolute;
    left: 50%;
    top: 50%;
    transform: translate(-50%, -50%);
}
```

需要父级 `position: relative`。适用于弹窗、loading、播放按钮——那些必须"浮在内容之上"的元素。

### 已知宽高的负边距写法

```css
.center {
    position: absolute;
    left: 50%;
    top: 50%;
    margin-left: -100px;  /* 宽度的一半 */
    margin-top: -50px;    /* 高度的一半 */
}
```

比 `transform` 多一个"必须知道尺寸"的限制，现在基本被 `transform` 取代。

## 版心与全屏背景

**问题**：背景色要铺满整屏，内容要固定在 1200px 居中。

```css
.wrapper {
    width: 1200px;
    margin: 0 auto;
}
```

```html
<div class="header">            <!-- 外层：背景铺满 -->
    <div class="wrapper">       <!-- 内层：内容限宽 -->
        …
    </div>
</div>
```

```css
.header {
    height: 100px;
    background-color: #fff;
}
.header .wrapper {
    display: flex;
    padding-top: 30px;
}
```

来源：4.4、10.4。

## 两栏布局

**问题**：左边固定宽度，右边自适应。

```css
.layout {
    display: flex;
}
.layout .side {
    width: 228px;
    flex-shrink: 0;     /* 关键：防止被压缩 */
}
.layout .main {
    flex: 1;            /* 吃掉剩余空间 */
}
```

> [!WARN] 漏写 flex-shrink: 0 的后果
> Flex 子项默认 `flex-shrink: 1`，可以收缩。右侧内容过宽时，左侧固定宽度会被**压窄**。加 `flex-shrink: 0` 才能真正"固定"。

## 卡片网格

**问题**：一行 N 个卡片，两端对齐，自动换行。

```css
.grid ul {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
}
.grid li {
    width: 228px;          /* 1200 / 5 = 240，减去间隙 */
    margin-bottom: 14px;
}
```

**宽度算法**：`卡片宽 = 版心宽 / 每行个数 - 间隙`。

| 版心 | 每行个数 | 平均 | 建议卡片宽 |
| --- | --- | --- | --- |
| 1200 | 5 | 240 | 228 |
| 1200 | 4 | 300 | 285 |
| 1200 | 3 | 400 | 380 |

来源：7.2、11.9。

## 文字与图标对齐

### 方案一：背景图 + padding（最轻量）

```css
.link {
    padding-left: 20px;
    background: url(icon.png) no-repeat 0 center / 16px 16px;
}
```

适合图标**颜色跟随图片**、不需要改色的场景。

### 方案二：行内块 + vertical-align

```html
<p><img src="icon.png" class="ico"> 文字内容</p>
```

```css
.ico {
    vertical-align: middle;   /* 与文字中线对齐 */
    margin-right: 6px;
}
```

### 方案三：Flex（最稳）

```css
.media {
    display: flex;
    align-items: center;
}
.media img { margin-right: 15px; }
```

适合图标与多行文字混排，不受基线影响。

### 方案四：字体图标

```html
<span class="iconfont icon-fanhui"></span>
```

图标即文字，颜色和字号都跟随 CSS，`vertical-align` 微调位置。

来源：5.7、9.4、9.7。

## 图片底部缝隙

**现象**：`<img>` 放在 `div` 里，底部总多出 3~5px 空白。

```css
/* 方案一：转块级（最常见） */
img { display: block; }

/* 方案二：改垂直对齐 */
img { vertical-align: middle; }

/* 方案三：父级字号归零（少用，会影响文字） */
.father { font-size: 0; }
```

来源：9.4。

## 文本溢出省略

### 单行

```css
.ellipsis {
    width: 200px;
    overflow: hidden;
    white-space: nowrap;        /* 强制不换行 */
    text-overflow: ellipsis;    /* 溢出显示省略号 */
}
```

三个属性缺一不可。

### 多行（延伸）

```css
.ellipsis-2 {
    display: -webkit-box;
    -webkit-line-clamp: 2;      /* 显示几行 */
    -webkit-box-orient: vertical;
    overflow: hidden;
}
```

> [!NOTE] 关于延伸内容
> 多行省略写法属于 WebKit 扩展属性，课程笔记未涉及。列在这里是因为商品标题、课程简介几乎必然用到。它不属于本阶段考核范围，但可以放心抄。

### 表格与卡片里的省略

```css
.card-title {
    display: block;
    overflow: hidden;
    white-space: nowrap;
    text-overflow: ellipsis;
}
```

来源：4.10。

## 清除浮动

```css
/* 推荐：双伪元素 */
.clearfix::before,
.clearfix::after {
    content: "";
    display: table;
}
.clearfix::after {
    clear: both;
}
```

来源：6.4。

## 遮罩层与弹窗

**问题**：全屏半透明遮罩，中间一个弹窗。

```css
.mask {
    position: fixed;        /* 铺满视口，滚动不动 */
    left: 0;
    top: 0;
    width: 100%;
    height: 100%;
    background-color: rgba(0, 0, 0, 0.5);
    z-index: 90;
}

.dialog {
    position: fixed;
    left: 50%;
    top: 50%;
    transform: translate(-50%, -50%);
    z-index: 100;
    background-color: #fff;
    border-radius: 10px;
}
```

来源：8.4、8.6、8.7。

> [!TIP] z-index 取值留间隔
> 遮罩 90、弹窗 100，中间留 10 个值给后续可能插入的层级（如提示条 95）。紧挨着写 `z-index: 1` / `2` 早晚要重排。

## 固定头部与滚动内容

```css
.header {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 60px;
    z-index: 10;
}

/* 关键：给主体让出头部高度，否则内容被遮住 */
.main {
    padding-top: 60px;
}
```

> [!WARN] 脱标元素不占位
> `fixed` 后头部脱离标准流，下面的内容会顶上去被遮住。必须给主体加 `padding-top`（或给 `body` 加）补回这段高度。

## 高度撑满剩余空间

```css
.page {
    display: flex;
    flex-direction: column;
    height: 100vh;         /* 或父级固定高度 */
}
.page .body {
    flex: 1;               /* 撑满剩余 */
    overflow: auto;        /* 内容多时内部滚动 */
}
```

来源：7.2（`flex-direction: column` 让主轴变垂直）。

## 一行内左右分布

**问题**：左边标题，右边"查看更多"，垂直居中并两端对齐。

```css
.hd {
    display: flex;
    justify-content: space-between;   /* 两端对齐 */
    align-items: center;              /* 垂直居中 */
    height: 60px;
}
```

这是项目里 `.hd` 模块的标准写法，出现频率极高。

来源：7.2。

## 配方选择决策表

| 你遇到的现象 | 用哪个配方 | 章节 |
| --- | --- | --- |
| 盒子居中不了 | 检查有没有 `width` | 4.4 |
| 垂直居中不了 | 单行用 `line-height`，多行用 flex | 3.6 / 7.2 |
| 两栏右侧溢出 | `flex-shrink: 0` | 12 |
| 卡片最后一行错位 | `space-between` 的固有行为 | 11.9 |
| 图片底部有缝 | `display: block` | 9.4 |
| 长文字撑破布局 | 单行省略三件套 | 12 |
| 父级高度为 0 | 清浮动 | 6.4 |
| 子元素 margin 顶飞父级 | 修 margin 塌陷 | 4.8 |
| 固定头部遮住内容 | 主体加 `padding-top` | 12 |
| 角标跑到页面右上角 | 父级加 `position: relative` | 8.3 |
| hover 的过渡移出时消失 | `transition` 写到元素本身 | 9.1 |
| 图标显示成方块 | 字体图标缺 `iconfont` 类 | 9.7 |
| 背景图不显示 | 盒子没有宽高 | 5.2 |
| 圆角变成椭圆 | 盒子里不是正方形 | 4.11 |
