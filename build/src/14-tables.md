# 速查表

纯查表用的一章。不解释原理，只给"名字 → 取值 → 记住什么"。

## 属性总表（按用途）

### 字体与文本

| 属性 | 常用取值 | 记住什么 |
| --- | --- | --- |
| `font-size` | `16px` | PC 端用 px，必须带单位 |
| `font-weight` | `400` / `700` | 数字不加单位；标题要重置 |
| `font-style` | `normal` / `italic` | 常用来清掉 `em` 的斜体 |
| `font-family` | 字体名列表 + `sans-serif` | 英文逗号，末尾兜底 |
| `line-height` | `30px` / `2` | 纯数字是倍数，不加单位 |
| `font` | `italic 700 30px/2 楷体` | 顺序固定，字号和字体必写 |
| `text-indent` | `2em` | 只缩首行，em 随字号变 |
| `text-align` | `left` / `center` / `right` | 只管水平，管内容不管盒子 |
| `text-decoration` | `none` / `underline` / `line-through` | 去链接下划线用 none |
| `color` | `#333` / `rgba(0,0,0,.5)` | 只影响文字，不影响背景 |

### 盒模型

| 属性 | 常用取值 | 记住什么 |
| --- | --- | --- |
| `width` / `height` | `200px` | 默认只算内容区 |
| `padding` | `10px` / `10px 20px` | 上右下左，不可为负 |
| `margin` | `0 auto` / `50px` | 不撑大盒子，可为负 |
| `border` | `1px solid #ddd` | 样式必须有 |
| `box-sizing` | `border-box` | 内减模式，项目标配 |
| `overflow` | `hidden` / `auto` | hidden 兼职能清浮动 |
| `border-radius` | `50%` / `8px` | 正圆要正方形 |
| `box-shadow` | `0 1px 2px rgba(0,0,0,.1)` | x y 必写，inset 内阴影 |
| `display` | `block` / `inline-block` / `inline` | 转模式不改语义 |

### 背景

| 属性 | 常用取值 | 记住什么 |
| --- | --- | --- |
| `background-color` | `#fff` / `rgba(0,0,0,.42)` | 半透明用 rgba |
| `background-image` | `url(...)` | 路径相对 CSS 文件 |
| `background-repeat` | `no-repeat` | 默认会平铺 |
| `background-position` | `center` / `-100px -50px` | 水平在前，数字可负 |
| `background-size` | `cover` / `contain` | cover 裁切，contain 留白 |
| `background-attachment` | `fixed` | 改变定位参照系 |
| `background` | 色 图 平铺 位置/尺寸 | 位置与尺寸用 `/` 连 |

### 布局

| 属性 | 常用取值 | 记住什么 |
| --- | --- | --- |
| `float` | `left` / `right` | 脱标，父级要清浮动 |
| `clear` | `both` | 只作用于块级 |
| `position` | `relative` / `absolute` / `fixed` | 只有 relative 不脱标 |
| `top` / `right` / `bottom` / `left` | `0` / `50%` | 无 `up`、`down` |
| `z-index` | `10` / `100` | 元素必须已定位 |
| `display: flex` | 写在父级 | 只影响直接子级 |
| `flex-direction` | `row` / `column` | 改了它，两轴对齐互换 |
| `justify-content` | `space-between` / `center` | 管主轴 |
| `align-items` | `center` / `stretch` | 管侧轴，全部项目 |
| `align-self` | `center` | 写在子项上，管自己 |
| `flex-wrap` | `wrap` | 默认不换行 |
| `align-content` | `space-between` | 只对多行生效 |
| `flex` | `1` | 分配剩余空间 |

### 交互与视觉

| 属性 | 常用取值 | 记住什么 |
| --- | --- | --- |
| `transition` | `all .3s` | 写在元素本身 |
| `opacity` | `0` ~ `1` | 连内容一起透明 |
| `cursor` | `pointer` | 可点击元素必加 |
| `vertical-align` | `middle` / `top` | 只对行内/行内块 |

## 选择器速查

| 选择器 | 写法 | 权重 | 说明 |
| --- | --- | --- | --- |
| 通配符 | `*` | 0,0,0,0 | 全部元素 |
| 标签 | `div` | 0,0,0,1 | 所有同名标签 |
| 类 | `.box` | 0,0,1,0 | 可复用、可叠加 |
| id | `#box` | 0,1,0,0 | 全页唯一 |
| 后代 | `div span` | 累加 | 所有层级 |
| 子代 | `div > span` | 累加 | 只直接子级 |
| 并集 | `div, p` | 各自算 | 共用样式 |
| 交集 | `p.box` | 累加 | 同时满足 |
| 伪类 | `:hover` | 同所在选择器 | 元素状态 |
| 链接伪类 | `:link` `:visited` `:hover` `:active` | 同上 | 顺序 LVHA |
| 结构伪类 | `:first-child` `:last-child` `:nth-child(N)` | 同上 | N 从 1 开始 |
| 伪元素 | `::before` `::after` | 0,0,0,1 | 必须写 content |
| 行内样式 | `style=""` | 1,0,0,0 | — |

## 权重速查

**公式**

```text
（行内样式, id 个数, 类 个数, 标签 个数）
```

**比较顺序**：从左到右逐位比较，**不进位**。`!important` 最高，继承最低。

| 写法 | 权重 |
| --- | --- |
| `*` | (0,0,0,0) |
| `div` | (0,0,0,1) |
| `::before` | (0,0,0,1) |
| `.box` | (0,0,1,0) |
| `.box div` | (0,0,1,1) |
| `.box .item` | (0,0,2,0) |
| `#box` | (0,1,0,0) |
| `#box .item div` | (0,1,1,1) |
| `style=""` | (1,0,0,0) |
| `!important` | 最高 |

## Emmet 速查

| 想生成 | 输入 |
| --- | --- |
| 带类的 div | `div.box` |
| 带 id 的 div | `div#box` |
| 兄弟 | `div+p` |
| 父子 | `div>p` |
| 三个 span | `span*3` |
| 带内容 | `div{内容}` |
| 类 + 内容 | `div.box{内容}` |
| 标准 HTML 骨架 | `!` |
| 宽度 100px | `w100`（CSS 内） |
| margin 居中 | `m0-auto`（CSS 内） |

## 单位速查

| 单位 | 含义 | 用在哪 |
| --- | --- | --- |
| `px` | 像素，固定值 | PC 端一切尺寸 |
| `%` | 相对**父级**（或自身，视属性而定） | 宽度自适应、`border-radius` |
| `em` | 相对**当前元素**字号 | `text-indent`、间距 |
| `rem` | 相对**根元素**字号 | 移动端适配（本阶段未用） |
| `vw` / `vh` | 视口宽 / 高的百分比 | 全屏区块 |

> [!WARN] 百分比的参照对象因属性而异
> `width: 50%` 相对**父级宽度**；`border-radius: 50%` 相对**自身**宽高；`background-size: 50%` 相对**盒子宽**；`translate(-50%)` 相对**自身宽**。同一个 `%`，四个不同参照。

## 颜色速查

| 写法 | 示例 | 用途 |
| --- | --- | --- |
| 关键字 | `red` | 测试 |
| rgb | `rgb(0, 164, 255)` | 了解 |
| rgba | `rgba(0, 0, 0, 0.42)` | **半透明遮罩** |
| 十六进制 | `#00a4ff` / `#333` | **设计稿取值** |

## 项目常用色值

| 用途 | 色值 |
| --- | --- |
| 主题蓝 | `#00a4ff` |
| 正文深灰 | `#333` |
| 次要文字 | `#666` |
| 弱化文字 | `#999` |
| 边框线 | `#e0e0e0` / `#ddd` |
| 页面底色 | `#f3f5f7` |
| 强调橙 | `#fa6400` / `#ff8400` |

## 常用数值

| 场景 | 常见值 |
| --- | --- |
| 版心宽度 | `1200px` |
| 正文字号 | `14px` / `16px` |
| 行高 | `1.5` 倍 |
| 卡片间距 | `14px` ~ `15px` |
| 圆角 | `4px` / `8px` / `10px` |
| 头部高度 | `60px` / `100px` |
