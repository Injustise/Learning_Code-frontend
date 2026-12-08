# 盒模型

页面上每一个元素都是一个矩形盒子。这一章是全书的枢纽——**绝大多数"样式为什么不生效"的问题，最终都归到盒模型上**。

## 盒子的四个组成部分

从内到外四层，顺序固定：

```figure-box
```

| 层 | 属性 | 说明 |
| --- | --- | --- |
| 内容区 | `width` / `height` | 文字、图片实际占的区域 |
| 内边距 | `padding` | 内容与边框之间的距离，**撑大盒子** |
| 边框线 | `border` | 盒子边界，**撑大盒子** |
| 外边距 | `margin` | 盒子与盒子之间的距离，**在盒子外面** |

两个关键结论：

- **背景色和背景图铺到 `border` 以内**（即 padding + content 区域），这是理解背景图定位的基准。
- **`margin` 不属于盒子本身**，所以它不撑大盒子，也不参与宽高计算。

## 边框线 border

`border` 是复合属性，由**三要素**组成，顺序任意。

```css
/* 四边相同 */
div {
    width: 200px;
    height: 200px;
    border: 2px solid red;
}

/* 单方向设置 */
div {
    border-top:    2px solid  red;
    border-right:  3px dashed green;
    border-bottom: 4px dotted blue;
    border-left:   5px solid  orange;
}
```

| 要素 | 取值示例 |
| --- | --- |
| 粗细 | `1px`、`2px` |
| 样式 | `solid` 实线、`dashed` 虚线、`dotted` 点线 |
| 颜色 | `red`、`#ddd`、`rgba(0,0,0,.2)` |

**单方向属性名**：`border-方位名词`，即 `border-top` / `border-right` / `border-bottom` / `border-left`。

> [!WARN] 样式不能省
> `border: 2px red;` 缺少线条样式，边框**完全不显示**。三要素里只有"样式"是必须给出的，粗细和颜色可以省略（省略则用默认值）。这是"写了 border 却没线"的唯一原因。

> [!TIP] 常见组合写法
> - 下划线式的标签：`border-bottom: 2px solid #004aff;`
> - 透明的隔断边框（用于解决 margin 塌陷，不影响视觉）：`border-top: 1px solid transparent;`
> - 表格细线：`border-collapse: collapse;` 配合 `td { border: 1px solid #ddd; }`

## 内边距 padding

设置**内容与盒子边缘**之间的距离。四边可以统一设，也可以单独设。

```css
/* 四边相同 */
padding: 30px;

/* 单方向 */
padding-top: 10px;
padding-right: 20px;
padding-bottom: 40px;
padding-left: 80px;
```

**多值写法**（顺时针：上 → 右 → 下 → 左）

| 取值个数 | 示例 | 含义 |
| --- | --- | --- |
| 1 个 | `padding: 10px;` | 四边都是 10px |
| 2 个 | `padding: 10px 80px;` | 上下 10px，左右 80px |
| 3 个 | `padding: 10px 40px 80px;` | 上 10px，左右 40px，下 80px |
| 4 个 | `padding: 10px 20px 40px 80px;` | 上 10、右 20、下 40、左 80 |

记忆口诀：**上右下左顺时针，值不够时对边补齐**（缺左则左=右，缺下则下=上）。

> [!WARN] padding 不能为负数
> 只能是正数或 0。想"缩小"间距应该减 `margin`，`margin` 才允许负数。

## 外边距 margin

设置盒子**外面**的距离。**不撑大盒子**。

```css
margin: 50px;            /* 四边 50px */
margin: 50px 100px;      /* 上下 50，左右 100 */
margin-left: 100px;      /* 只推左边 */
margin: 0 auto;          /* 水平居中 */
```

### 水平居中的写法

**版心居中**（把内容区固定在页面中间）是必须掌握的写法：

```css
.wrapper {
    width: 1200px;    /* 必须有宽度！ */
    margin: 0 auto;   /* 上下 0，左右 auto */
}
```

两个前提缺一不可：

1. 盒子**必须有宽度**（`width` 不能缺省，也不能是 `auto`）。
2. `auto` 只对**水平方向**有效。

> [!WARN] `margin: auto 0;` 不能垂直居中
> 这是最高频的写反错误。上下方向的 `auto` 一律按 0 处理，垂直居中要另找办法（flex 的 `align-items: center`，或绝对定位 + transform，见第 8 章）。

> [!WARN] 没给宽度就没有居中效果
> `div` 默认占满父级宽度，此时 `margin: 0 auto` 左右没有剩余空间可分配，看起来"居中失效"。加上 `width` 立刻就对了。
> 另外行内元素（`span`、`a`）的 `margin: 0 auto` 无效，只能用父级 `text-align: center`。

## 尺寸计算与 box-sizing

**这是本章最重要的一节。**

### 默认（content-box）的计算公式

```text
盒子总宽 = width + padding-left + padding-right + border-left + border-right
盒子总高 = height + padding-top + padding-bottom + border-top + border-bottom
```

`margin` **不进这个公式**。

**实例**：一个盒子 `width: 200px; height: 200px;`，配 `padding: 10px 20px 40px 80px;` 和 `border: 5px solid;`

```text
宽 = 200 + 80(左padding) + 20(右padding) + 5 + 5 = 310px
高 = 200 + 10(上padding) + 40(下padding) + 5 + 5 = 260px
```

你写的是 200×200，浏览器画出来的是 310×260。**加 border 或 padding 会撑大盒子**，这就是"尺寸对不上"的根源。

### 两种解决方式

```css
/* 方式一：手动做减法（不推荐，改一次算一次） */
width: 190px;   /* 想得到 200 宽，自己扣掉 border 和 padding */

/* 方式二：内减模式（推荐，一行解决） */
box-sizing: border-box;
```

**`box-sizing: border-box` 的含义**：`width` 表示"border 以内的整体宽度"，padding 和 border 从里面扣，内容区自动缩小，**盒子外观尺寸不再变**。

| 取值 | `width` 的含义 | 盒子实际宽度 |
| --- | --- | --- |
| `content-box`（默认） | 只算内容区 | `width + padding + border` |
| `border-box` | 含 padding 和 border | 就是 `width` |

### 项目里的做法

所有项目的 `base.css` 第一段都是这三行：

```css
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}
```

一次性把所有元素切成内减模式，之后写布局再也不用做减法。这是现代前端项目的标准起手式。

> [!TIP] 为什么表单控件特别需要 border-box
> `input` 设 `width: 100%` 再加 `padding`，用默认的 `content-box` 会直接撑出父容器、导致横向滚动条。换成 `border-box` 就正常。

## 清除默认样式

```css
/* 1. 清掉所有标签的默认内外边距 */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

/* 2. 去掉列表的项目符号 */
li {
    list-style: none;
}

/* 3. 去掉链接下划线 */
a {
    color: #333;
    text-decoration: none;
}
```

> [!WARN] 重置的边界
> - `*` 通配符会遍历全部元素，性能开销略高，但中小项目无感。
> - 重置 `margin`/`padding` **不会**影响 `border`。`input`、`button` 的默认边框要单独处理：`border: 0;`。
> - `<ul>` 的缩进来自默认 `padding-left`，重置后消失是正常的。
> - `list-style: none` 只是视觉上去掉符号，语义上仍然是列表。

## 外边距合并（兄弟之间）

**垂直排列的兄弟元素**，相邻的上/下 `margin` 会合并，最终取两者中的**较大值**生效，而不是相加。

```css
.one { margin-bottom: 50px; }
.two { margin-top: 20px; }

/* 实际间距是 50px，不是 70px */
```

| 要点 | 说明 |
| --- | --- |
| 方向 | **只在垂直方向**（上下）合并，左右不合并 |
| 结果 | 取较大值 |
| 触发条件 | 两个块级元素垂直相邻，中间**没有** border / padding / 内容隔断 |
| 特殊情况 | 空元素（高度 0、无 border/padding）自身的上下 margin 会自合并 |

**三种规避方式**

1. 做间距规范时**只给一个方向**设 margin（统一写下 margin）。
2. 给父级加 `padding` 或 `border` 隔断。
3. 改用 flex / grid 布局（flex 子项之间不合并）。

## 外边距塌陷（父子之间）

**父级与子级**之间，子级的上外边距会"传染"给父级，导致**父级跟着一起向下移动**，而不是子级在父级内部下移。

```css
.father { background-color: pink; }
.son {
    margin-top: 50px;   /* 结果：父级整体下移 50px，而不是子级在父级内部下移 */
    width: 100px;
    height: 100px;
    background-color: orange;
}
```

**三种解决方法**（任选其一）

```css
/* 方法一：取消子级 margin，父级用 padding 代替 */
.father { padding-top: 50px; }

/* 方法二：父级设置 overflow: hidden（触发 BFC） */
.father { overflow: hidden; }

/* 方法三：父级设置 border-top（透明边框不影响视觉） */
.father { border-top: 1px solid transparent; }
```

三种方法的共同本质：**给父级制造"隔断"**，让父子 margin 不再直接相邻。

| 方法 | 副作用 |
| --- | --- |
| `padding` | 会增加父级尺寸，且改变内容位置 |
| `overflow: hidden` | 最常用，但会**裁剪**超出父级的子元素（阴影、下拉菜单会被切掉） |
| `border-top` | 会多一条可见线，需配 `transparent` |

> [!WARN] 只发生在上外边距
> 塌陷主要由 `margin-top` 引起。子级的 `margin-bottom` 表现为"父级高度不包含这段外边距"，症状不同但同样是父子 margin 相邻导致的。

## 行内元素的内外边距

**行内元素**（`span`、`a`、`em`）加 `margin` 和 `padding` **无法改变垂直位置**。

```css
span {
    margin: 50px;       /* 水平方向有效，垂直方向无效 */
    padding: 20px;      /* 水平方向有效，垂直方向无效 */

    line-height: 100px; /* 这个才能改变垂直位置 */
}
```

| 方向 | margin / padding 是否生效 |
| --- | --- |
| 水平（左右） | 生效，能左右推开 |
| 垂直（上下） | **不生效**，不参与行盒高度计算 |

**要让行内元素真正受宽高和垂直 margin 控制**，转成 `inline-block` 或 `block`：

```css
span {
    display: inline-block;
    width: 100px;
    height: 40px;
    margin-top: 20px;   /* 现在生效了 */
}
```

## 溢出 overflow

控制内容超出盒子时的显示方式。

```css
overflow: hidden;   /* 溢出隐藏 */
overflow: scroll;   /* 始终显示滚动条 */
overflow: auto;     /* 溢出才显示滚动条 */
```

| 取值 | 效果 |
| --- | --- |
| `visible` | 默认，溢出部分照常显示（会盖住下面的元素） |
| `hidden` | 溢出部分裁掉，不可见也不可滚动 |
| `scroll` | 无论是否溢出，都预留滚动条位置 |
| `auto` | 溢出才出现滚动条（日常首选） |

单方向控制：`overflow-x` / `overflow-y`。

> [!TIP] overflow: hidden 的三个"兼职"
> 除了裁剪内容，它还顺带能做三件事：
> 1. **清除浮动**（父级包住浮动子级）；
> 2. **解决 margin 塌陷**；
> 3. 配合 `white-space: nowrap` 做**单行文字省略号**：
> ```css
> .ellipsis {
>     width: 200px;
>     overflow: hidden;
>     white-space: nowrap;
>     text-overflow: ellipsis;
> }
> ```

## 圆角 border-radius

```css
/* 正圆：正方形 + 半径 = 边长的一半 */
img {
    width: 200px;
    height: 200px;
    border-radius: 50%;      /* 或 100px */
}

/* 胶囊：长方形 + 半径 = 高度的一半 */
.btn {
    width: 200px;
    height: 80px;
    border-radius: 40px;
}
```

| 想要的形状 | 盒子条件 | 半径取值 |
| --- | --- | --- |
| 正圆 | **正方形** | 边长的一半 / `50%` |
| 胶囊 | 任意长方形 | **高度的一半** |
| 圆角矩形 | 任意 | 一个适中的固定值 |

> [!WARN] 长方形给 50% 不是圆
> `border-radius: 50%` 在长方形上得到的是**椭圆**，不是正圆。正圆的前提是盒子本身是正方形。

> [!TIP] 圆角会裁剪背景
> 圆角不只裁边角，也会裁剪背景色和背景图。所以"圆形头像"用 `border-radius: 50%` 直接作用于 `img` 就行，不需要额外遮罩。

## 盒子阴影 box-shadow

```css
/* 属性值：x偏移  y偏移  模糊半径  扩散半径  颜色  内外阴影 */
box-shadow: 0 1px 2px 0 rgba(221,221,221,0.5);
box-shadow: 4px 4px 10px 2px rgba(0,0,0,0.2);
box-shadow: 4px 4px 10px 2px rgba(0,0,0,0.2) inset;  /* 内阴影 */
```

| 参数 | 是否必须 | 说明 |
| --- | --- | --- |
| x 轴偏移 | **必须** | 正数向右 |
| y 轴偏移 | **必须** | 正数向下 |
| 模糊半径 | 可选 | 越大越虚 |
| 扩散半径 | 可选 | 正数让阴影变大 |
| 颜色 | 可选 | 常用 `rgba` 控制浓淡 |
| `inset` | 可选 | 内阴影；默认是外阴影 |

> [!TIP] 阴影不占布局空间
> `box-shadow` 不影响盒子尺寸、不影响居中计算、不撑开父级。所以卡片可以放心加阴影。

## 显示模式转换 display

```css
display: block;         /* 块级：独占一行，可设宽高 */
display: inline-block;  /* 行内块：一行排列，且可设宽高 */
display: inline;        /* 行内：一行排列，宽高无效 */
```

| 取值 | 是否独占一行 | 能否设宽高 | 典型标签 |
| --- | --- | --- | --- |
| `block` | 是 | 能 | `div`、`p`、`h1`、`li` |
| `inline-block` | 否 | **能** | `input`、`button`、`img` |
| `inline` | 否 | 不能 | `span`、`a`、`em` |

> [!TIP] inline-block 是把"行内元素"变成"可设宽高的盒子"的常用手段
> 导航链接、按钮、图标容器，几乎都是 `a { display: inline-block; width: ...; }` 或 `display: block` + `float/flex`。

> [!WARN] inline-block 会带基线对齐问题
> 行内块元素默认按 `baseline` 对齐，底部会留一条缝隙（见第 9 章的 `vertical-align`）。

## 本章速查

| 属性 | 作用 | 关键点 |
| --- | --- | --- |
| `border` | 边框 | 三要素：粗细 样式 颜色，**样式必须有** |
| `padding` | 内边距 | 1~4 值，上右下左，不可为负 |
| `margin` | 外边距 | 不撑大盒子；`0 auto` 水平居中（需有宽度） |
| `box-sizing` | 盒模型模式 | `border-box` = 内减模式 |
| `overflow` | 溢出 | `hidden` / `auto`，兼职能清浮动、修塌陷 |
| `border-radius` | 圆角 | 正圆 `50%`，胶囊取高度一半 |
| `box-shadow` | 阴影 | x y 必写，`inset` 内阴影 |
| `display` | 显示模式 | `block` / `inline-block` / `inline` |
| `width/height` | 尺寸 | 默认只算内容区 |
