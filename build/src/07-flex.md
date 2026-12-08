# Flex 弹性布局

Flex 是目前最主要的一维布局方案。学它的关键不是记属性名，而是先想清楚**谁设属性、管哪个轴**。

## 容器、项目、主轴、侧轴

给**父元素**设置 `display: flex`，它就变成**弹性容器**，它的**直接子元素**成为**弹性项目**。

```css
.container {
    display: flex;   /* 写在这里 = 容器 */
}
```

```figure-flex
```

| 术语 | 含义 |
| --- | --- |
| 弹性容器 container | 设置了 `display: flex` 的元素 |
| 弹性项目 item | 容器的**直接子元素**（孙子元素不算） |
| 主轴 main axis | 项目排列的方向，**默认水平** |
| 侧轴 / 交叉轴 cross axis | 与主轴垂直，**默认垂直** |

一旦设置 `display: flex`，子元素就可以**自动挤压或拉伸**——这是 Flex 最核心的能力，也是它与浮动最本质的区别。

> [!WARN] 三个最常见的误用
> 1. `display: flex` 写在**子元素**上无效。它只会把那个元素变成新容器，而不是让父级布局。
> 2. 只影响**直接子元素**，孙子元素不受影响。
> 3. 主轴不是永远水平的。改成 `flex-direction: column` 后，`justify-content` 与 `align-items` 的作用方向**全部互换**——这是 Flex 最高频的困惑来源。

## 容器属性

写在**父元素**上，控制整体布局。

| 属性 | 作用 | 默认值 |
| --- | --- | --- |
| `display: flex` | 创建弹性容器 | — |
| `flex-direction` | 修改主轴方向 | `row` |
| `justify-content` | 主轴对齐方式 | `flex-start` |
| `align-items` | 侧轴对齐方式（全部项目） | `stretch` |
| `flex-wrap` | 是否换行 | `nowrap` |
| `align-content` | **多行**的行对齐方式 | `flex-start` |

### flex-direction 修改主轴

```css
.container {
    flex-direction: row;              /* 水平，从左向右（默认） */
    flex-direction: column;           /* 垂直，从上向下 */
    flex-direction: row-reverse;      /* 水平，从右向左 */
    flex-direction: column-reverse;   /* 垂直，从下向上 */
}
```

> [!WARN] 改成 column 后属性全部"错位"
> 主轴变垂直之后：
> - `justify-content` 管的是**垂直**方向；
> - `align-items` 管的是**水平**方向。
> 很多人以为"属性失效了"，其实只是轴换了。

### justify-content 主轴对齐

```css
.container {
    justify-content: flex-start;    /* 默认，从起点排列 */
    justify-content: flex-end;      /* 从终点排列 */
    justify-content: center;        /* 居中 */
    justify-content: space-between; /* 两端贴边，空白只在项目之间 */
    justify-content: space-around;  /* 每个项目两侧等距，两端是中间的一半 */
    justify-content: space-evenly;  /* 所有间距完全相等 */
}
```

| 取值 | 空白分布 |
| --- | --- |
| `space-between` | 空白**只在项目之间**，两端项目贴边 |
| `space-around` | 每个项目**两侧**都有空白，两端空白是中间的一半 |
| `space-evenly` | 项目之间、项目与容器边缘**完全相等** |

三个 `space-*` 的差别只有子元素数量少时才明显。只有一个子元素时：`between` 贴左、`around` 居中、`evenly` 居中。

### align-items 侧轴对齐（全部项目）

```css
.container {
    align-items: stretch;    /* 默认：未设侧轴尺寸则拉伸铺满 */
    align-items: center;     /* 侧轴居中 */
    align-items: flex-start; /* 起点对齐 */
    align-items: flex-end;   /* 终点对齐 */
}
```

> [!WARN] stretch 会"吃掉"居中效果
> `align-items: center` 看上去没生效，通常是因为子项**没有设置高度**，被 `stretch` 拉满整个容器高度，铺满之后自然看不出居中。给子项加上高度再看。

### flex-wrap 换行

```css
.container {
    flex-wrap: nowrap;   /* 默认：全部挤在一行，子项被压缩 */
    flex-wrap: wrap;     /* 允许换行 */
}
```

> [!WARN] 默认不换行，是"压缩"不是"折行"
> 子项总宽度超过容器时，Flex 默认会**压缩子项宽度**（甚至压到内容溢出），而不是像浮动那样折行。想要换行必须显式 `flex-wrap: wrap`。

### align-content 行对齐

**只对多行生效**，控制换行后每一行整体在侧轴上的分布。

```css
.container {
    display: flex;
    flex-wrap: wrap;                 /* 前提：必须换行 */
    align-content: space-between;
}
```

取值与 `justify-content` 相同：`flex-start`（默认）、`flex-end`、`center`、`space-between`、`space-around`、`space-evenly`。

> [!WARN] 没换行就看不出效果
> 单行状态下 `align-content` 不产生可见效果。判断"属性写错"之前，先确认 `flex-wrap: wrap` 且确实产生了多行。
> 另外 `align-content` 对齐的是**行**，`align-items` 对齐的是**行内的每个项目**，两者不是一回事。

## 项目属性

写在**子元素**上，只影响自己。

### flex 弹性伸缩比

```css
.item {
    flex: 1;    /* 占满剩余空间（等分） */
}
```

`flex` 分配的是**剩余空间**的比例。`flex: 1` 与 `flex: 2` 的两个项目，宽度比为 1:2。

> [!TIP] flex: 1 的经典用法
> - 搜索框：`.search input { flex: 1; }` 让它吃掉除图标外的全部宽度。
> - 导航：`.recommend ul { flex: 1; }` 让菜单区占满中间，把"修改兴趣"挤到最右。

### align-self 单个项目的侧轴对齐

```css
.container { display: flex; align-items: center; }

.special {
    align-self: flex-end;   /* 只有这一个项目贴底 */
}
```

取值与 `align-items` 相同。它**覆盖**容器上的 `align-items`，只作用于自己。

> [!WARN] 写错位置就无效
> `align-items` 必须写在**容器**上，`align-self` 必须写在**项目**上。写反了完全没有效果，而且不报错。

## Flex 常见配方

```css
/* 一、水平垂直双向居中（最常用） */
.center {
    display: flex;
    justify-content: center;
    align-items: center;
}

/* 二、两端对齐的导航栏 */
.nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

/* 三、左固定 + 右自适应 */
.layout {
    display: flex;
}
.layout .side {
    width: 228px;        /* 固定 */
    flex-shrink: 0;      /* 防止被压缩 */
}
.layout .main {
    flex: 1;             /* 吃掉剩余宽度 */
}

/* 四、卡片网格（换行 + 两端对齐） */
.grid ul {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
}
.grid li {
    width: 228px;        /* 比 1200/5 略小，留出间隙 */
    margin-bottom: 14px;
}

/* 五、单行内图标与文字垂直居中 */
.media {
    display: flex;
    align-items: center;
}
.media img {
    margin-right: 15px;
}
```

> [!TIP] 248 与 228 的取舍
> 1200px 版心放 5 个卡片：`1200 / 5 = 240`。但 `space-between` 需要间隙，所以卡片宽度取 `228px`（240 减去 12 的间隙），这样一行正好 5 个且两端对齐。项目里 `.bd li { width: 228px; }` 就是这个算法。

## 本章速查

| 想做的事 | 写在哪个元素上 | 属性 |
| --- | --- | --- |
| 变成弹性容器 | 父 | `display: flex` |
| 改主轴方向 | 父 | `flex-direction` |
| 主轴对齐 | 父 | `justify-content` |
| 侧轴对齐（全部） | 父 | `align-items` |
| 侧轴对齐（单个） | 子 | `align-self` |
| 允许换行 | 父 | `flex-wrap: wrap` |
| 多行行对齐 | 父 | `align-content` |
| 占满剩余空间 | 子 | `flex: 1` |
