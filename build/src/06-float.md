# 浮动

浮动是 Flex 之前的布局主力，现在它的位置退到了"**图文混排**"这一个场景。但清除浮动是必考题，也是老项目维护的必备知识。

## 浮动的语法与效果

```css
.box-left {
    float: left;    /* 左浮动 */
}
.box-right {
    float: right;   /* 右浮动 */
}
```

四个取值：`left`、`right`、`none`（默认）、`inherit`。日常只用前两个。

## 浮动的四个特点

| # | 特点 | 说明 |
| --- | --- | --- |
| 1 | **顶对齐** | 多个浮动盒子从父级顶部开始横向排列，不会各自错落 |
| 2 | **具备行内块特点** | 浮动后可以设宽高，`span`、`a` 也能加宽高 |
| 3 | **父级宽度不够会换行** | 一行放不下时自动折到下一行（不是 flex 的 `flex-wrap`，是被"挤"下去） |
| 4 | **脱标** | 脱离标准流，不占位 |

```css
/* 行内元素浮动后立刻能设宽高 */
span {
    float: left;
    width: 100px;
    height: 40px;
    background-color: #00a4ff;
}
```

## 脱标带来的问题

**浮动元素脱离标准流**，父级不再被子级撑开，父级高度变成 0。这会导致父级后面的兄弟元素"顶上来"，与浮动内容重叠。

```html
<div class="father">          <!-- 高度塌陷成 0 -->
    <div class="son" style="float: left;">左</div>
    <div class="son" style="float: left;">右</div>
</div>
<div class="next">我会顶上来，压住浮动内容</div>
```

这就是所谓"**高度塌陷**"。解决办法就是下面要讲的**清除浮动**。

## 清除浮动

清除浮动的目的只有一个：**让父级重新"包住"浮动子级**，恢复父级的正常高度。

四种方法，按推荐程度排序：

### 方法一：额外标签法

在父元素内容的**最后**添加一个块级元素，设置 `clear: both`。

```html
<div class="father">
    <div class="son" style="float: left;">左</div>
    <div class="son" style="float: left;">右</div>
    <div style="clear: both;"></div>   <!-- 额外标签 -->
</div>
```

缺点：增加无意义的空标签，结构不干净。

### 方法二：单伪元素法

```css
.clearfix::after {
    content: "";
    display: block;
    clear: both;
}
```

### 方法三：双伪元素法（推荐）

```css
.clearfix::before,
.clearfix::after {
    content: "";
    display: table;
}

.clearfix::after {
    clear: both;
}
```

这是最推荐的写法。`::before` 还顺带解决了子元素 `margin-top` 塌陷的问题。

### 方法四：overflow

给父元素加 `overflow: hidden`，利用 BFC 特性让父级包住浮动子级。

```css
.father {
    overflow: hidden;
}
```

> [!WARN] 四种方法的易错点
> 1. 方法一的额外标签必须是**块级元素**，且必须加在**内容的最后**。行内元素 `clear` 无效，位置写错也清不到。
> 2. 方法二漏写 `display: block` 时，`clear` 对行内伪元素无效，看起来"没生效"。
> 3. 方法三的两个伪元素都要写 `content` 和 `display: table`，只在 `::after` 上加 `clear: both`。
> 4. 方法四会**裁剪溢出内容**。如果子元素有阴影、下拉菜单、超出父级的装饰，会被切掉。

> [!TIP] 什么时候必须清浮动
> 只有"父级没有固定高度、且子级浮动"时才需要。如果父级已经显式写了 `height`，脱标也不影响布局，可以不清。

## 图文混排：浮动的本命场景

浮动的**本质作用是实现图文混排**：让图片浮动，文字不浮动，文字就会环绕在图片周围。

```html
<div class="article">
    <img src="./pic.jpg" style="float: left; margin-right: 12px;" alt="">
    <p>这段文字会自动环绕在图片右侧……</p>
</div>
```

规则很纯粹：**要让谁环绕，就只让另一方浮动**。文字本身加 `float` 就不会环绕了。

## 本章速查

| 要解决的问题 | 写法 |
| --- | --- |
| 左 / 右浮动 | `float: left` / `float: right` |
| 清除浮动（推荐） | 双伪元素 `.clearfix::before/::after` |
| 清除浮动（最快） | 父级 `overflow: hidden` |
| 清除浮动（结构干净） | 单伪元素 `::after { content:""; display:block; clear:both; }` |
| 图文混排 | 图片 `float`，文字不浮动 |
