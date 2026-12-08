# 视觉与交互细节

这一章是"做完"和"做得像样"之间的差距所在。内容零碎，但每一个都在项目里真实用到过。

## transition 过渡

给元素在**两种状态之间切换**时加上动画过程。

```css
img {
    width: 200px;
    height: 200px;
    transition: all 1s;      /* 过渡的属性  花费时间 */
}
img:hover {
    width: 500px;
    height: 500px;
}
```

| 参数 | 说明 |
| --- | --- |
| 过渡的属性 | 具体属性名（如 `width`），或 `all`（所有变化的属性） |
| 花费时间 | 必须带单位，`1s` 或 `300ms` |

**四个子属性**（完整写法）：

```css
transition-property: width;          /* 过渡哪些属性 */
transition-duration: 1s;             /* 持续多久，必需 */
transition-timing-function: ease;    /* 速度曲线：ease 默认 / linear / ease-in / ease-out / ease-in-out / steps() */
transition-delay: 0.2s;              /* 延迟多久开始 */

/* 复合顺序：property  duration  timing-function  delay */
transition: width 1s linear 0.2s;    /* 第一个时间是 duration，第二个才是 delay */
```

> [!WARN] transition 必须写在元素本身
> 这是最经典的错误：
> ```css
> img:hover { transition: all 1s; }   /* 错：移入有过渡，移出瞬间跳回 */
> img { transition: all 1s; }         /* 对：两个方向都有过渡 */
> ```
> 写在 `:hover` 里，只在进入 hover 状态时生效；鼠标移开时选择器不再匹配，过渡消失，元素"啪"地跳回去。

> [!TIP] 时间统一用 s 还是 ms
> 小于 1 秒的动画用 `ms` 更直观（`200ms` 比 `0.2s` 好读）。项目内统一一种即可。

## opacity 透明度

控制**整个元素**（背景 + 内容一起）的透明度。

```css
opacity: 0;      /* 完全透明，不可见 */
opacity: 0.5;    /* 半透明 */
opacity: 1;      /* 不透明（默认） */
```

> [!WARN] opacity 会把内容一起变透明
> 想"背景半透明、文字清晰"，不能用 `opacity`，要用 `rgba` 背景色：
> ```css
> .mask { background-color: rgba(0, 0, 0, 0.42); }  /* 对 */
> .mask { opacity: 0.42; }                          /* 错：里面的文字也淡了 */
> ```

> [!TIP] 淡入淡出的常用套路
> `opacity: 0;` + `transition: opacity 0.3s;`，配合 `:hover { opacity: 1; }`，就是最轻量的遮罩淡入效果。

## cursor 光标类型

鼠标悬停在元素上时指针的样式。

```css
cursor: default;   /* 默认箭头 */
cursor: pointer;   /* 小手，提示可点击 */
cursor: text;      /* 工字型，提示可选文字 */
cursor: move;      /* 十字，提示可移动 */
```

| 取值 | 效果 |
| --- | --- |
| `default` | 默认值，通常是箭头 |
| `pointer` | 小手，提示用户可以点击 |
| `text` | 工字型，提示用户可以选择文字 |
| `move` | 十字光标，提示用户可以移动 |

> [!TIP] 可点击的东西一定要 pointer
> `a` 标签有 `href` 时浏览器自动给小手。但用 `div` / `span` 做按钮、或用 `<a>` 不带 `href` 时，必须手动加 `cursor: pointer`，否则鼠标悬停仍是箭头，用户根本不知道能点。

## vertical-align 垂直对齐

调整**行内元素 / 行内块元素**的垂直对齐方式。最典型的场景是文字与图片并排。

```css
img {
    vertical-align: baseline;  /* 基线对齐（默认） */
    vertical-align: top;       /* 顶部对齐 */
    vertical-align: middle;    /* 居中 */
    vertical-align: bottom;    /* 底部对齐 */
}
```

| 取值 | 效果 |
| --- | --- |
| `baseline` | 基线对齐（**默认**） |
| `top` | 顶部对齐 |
| `middle` | 居中 |
| `bottom` | 底部对齐 |

### 图片底部的空白缝隙

这是必须知道的一个现象：`<img>` 放在 `div` 里，图片底下总会多出几像素空白。

**原因**：浏览器把行内块、行内标签**当作文字处理**，默认按 `baseline` 对齐，而基线下方还要留出"字母下伸部"（如 g、p 的尾巴）的空间，于是图片底部多出一段空白。

**两种解决方式**

```css
/* 方式一：把图片转成块级，不再参与基线对齐（最常用） */
img {
    display: block;
}

/* 方式二：改变垂直对齐方式 */
img {
    vertical-align: middle;   /* 或 top / bottom */
}
```

> [!WARN] 第一种方法之后，vertical-align 就不起作用了
> 一旦 `display: block`，图片已经不是行内元素，`vertical-align` 完全无效。这两条路是**互斥**的，选一条就行，不要混着调。
> 另外 `vertical-align` 只对**行内元素、行内块元素、表格单元格**生效，对块级元素无效。

### 行内与行内块的垂直对齐

图片和文字混排时想让它们中线对齐：

```css
.user img {
    vertical-align: middle;   /* 图片与文字中线对齐 */
    margin-right: 6px;
}
```

## 精灵图（CSS Sprite）

把多张小图拼成一张大图，用"盒子 + 背景图 + 负的 `background-position`"把需要的那一小块"挪"进盒子窗口。

**三个步骤**

1. 创建盒子，盒子尺寸**与小图尺寸完全一致**。
2. 设置盒子背景图为精灵图。
3. 添加 `background-position`，改变背景图位置：
   - 用 PxCook 测量小图的**左上角坐标**；
   - 取**负数**作为 `background-position`（向**左上**移动图片）。

```css
.icon-search {
    width: 16px;      /* 与小图完全一致 */
    height: 16px;
    background-image: url(./images/sprite.png);
    background-repeat: no-repeat;
    background-position: -100px -50px;   /* 小图左上角坐标取负 */
}
```

**原理**：盒子是固定的"取景框"，背景图整体向左上平移，才能把位于大图右下方的目标小图移进框内。

> [!WARN] 精灵图的四个易错点
> 1. 盒子宽高必须与小图**完全一致**，否则会把相邻图标一起露出来。
> 2. 必须写**两个值**。只写一个时另一个方向默认为 `center`，取景框直接对不上。
> 3. 目标小图在大图左上角（坐标 0,0）时写 `0 0`，不要写 `-0px`。
> 4. 必须配 `background-repeat: no-repeat`，否则精灵图会在盒子里平铺。

> [!TIP] 什么时候还值得用精灵图
> 现在多用字体图标和 SVG。精灵图仍有价值的场景：需要一张图里放多张**位图**（游戏素材、多状态按钮），能减少 HTTP 请求。单色图标优先用字体图标。

## 字体图标

展示的是图标，**本质是字体**。把矢量图形做成字体文件，用设置文字的方式设置尺寸和颜色。

### 三个优点

| 优点 | 说明 |
| --- | --- |
| 灵活性 | 可以像改文字一样改**尺寸、颜色**，不会有锯齿 |
| 轻量级 | 体积小、渲染快、减少服务器请求 |
| 兼容性 | 几乎兼容所有主流浏览器 |

**局限**：只适合**简单、颜色单一**的小图标。多色、复杂渐变的图标仍要用图片或 SVG。

### 下载流程（iconfont.cn）

```text
登录 iconfont.cn
  → 素材库 → 官方图标库
  → 进入图标库，选图标，加入购物车
  → 购物车，添加至项目，确定
  → 下载至本地
```

下载后得到：字体文件（`.woff2` / `.woff` / `.ttf`）+ `iconfont.css` + 示例 `demo_index.html`。

> [!WARN] 别只拷字体文件
> 字体文件必须配合 `iconfont.css` 一起用。只拷 `.ttf` 就没有 `@font-face` 声明，图标显示成方块。

### 使用方法

**第一步：引入 `iconfont.css`**

```html
<link rel="stylesheet" href="./iconfont/iconfont.css">
```

这个 css 内部就是 `@font-face`：

```css
@font-face {
    font-family: "iconfont";
    src: url('iconfont.woff2?t=1675303337325') format('woff2'),
         url('iconfont.woff?t=1675303337325')  format('woff'),
         url('iconfont.ttf?t=1675303337325')   format('truetype');
}
```

`src` 按 `woff2 → woff → truetype` 顺序写多份，浏览器取第一个支持的格式。

**第二步：标签使用两个类名**

```html
<span class="iconfont icon-xxx"></span>
```

| 类名 | 作用 |
| --- | --- |
| `iconfont` | 基础样式：字体族、字号、抗锯齿 |
| `icon-xxx` | 具体图标（通过伪元素 `content` 指定编码） |

项目里的实际写法：

```html
<a class="prev" href="#"><i class="iconfont icon-fanhui"></i></a>
```

> [!WARN] 两个类名缺一不可
> - 只写 `icon-xxx`：没有字体族，显示成空白或方块。
> - 只写 `iconfont`：有字体族但没有内容编码，也是空白。

### 三种官方用法

```html
<!-- 用法一：Unicode，class 只需 iconfont -->
<span class="iconfont">&#xe61e;</span>

<!-- 用法二：Font-class（项目使用，推荐：语义清晰、可批量替换） -->
<span class="iconfont icon-fanhui"></span>

<!-- 用法三：Symbol，引入 iconfont.js，用 svg + use 引用，支持多色 -->
<script src="./iconfont/iconfont.js"></script>
<svg class="icon" aria-hidden="true">
    <use xlink:href="#icon-fanhui"></use>
</svg>
```

Symbol 用法需要配套样式：

```css
.icon {
    width: 1em;
    height: 1em;
    vertical-align: -0.15em;
    fill: currentColor;
    overflow: hidden;
}
```

> [!TIP] 项目里为什么选 Font-class
> 类名自带语义（`icon-fanhui` 一眼看出是"返回"），是三种用法里唯一"看代码就知道是什么图标"的。Unicode 用法全是 `&#xe61e;` 这种编码，维护起来极其痛苦。

## 本章速查

| 想做的事 | 写法 |
| --- | --- |
| 加过渡动画 | `transition: all 0.3s`（写在元素本身） |
| 整体透明 | `opacity: 0.5` |
| 背景透明但内容清晰 | `background-color: rgba(0,0,0,.4)` |
| 提示可点击 | `cursor: pointer` |
| 图片底部缝隙 | `img { display: block; }` 或 `vertical-align: middle` |
| 精灵图取图 | 盒子 = 小图尺寸 + `background-position: -x -y` |
| 用字体图标 | `class="iconfont icon-xxx"` |
