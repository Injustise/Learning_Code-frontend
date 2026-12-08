# 属性速查表

按属性名首字母排序，一条一行。「取值」是最常用的写法，「记住」是这一行最容易错的地方。

| 属性 | 常用取值 | 记住 |
| --- | --- | --- |
| `align-content` | `flex-start` / `center` / `space-between` | 只对多行生效 |
| `align-items` | `center` / `stretch` / `flex-start` | 侧轴，全部项目 |
| `align-self` | `center` / `flex-end` | 写在子项，管自己 |
| `background` | 色 图 平铺 位置/尺寸 | 位置与尺寸用 `/` 连 |
| `background-attachment` | `fixed` | 背景不随滚动 |
| `background-color` | `#fff` / `rgba(0,0,0,.42)` | 半透明用 rgba |
| `background-image` | `url(路径)` | 路径相对 CSS 文件 |
| `background-position` | `center` / `-100px -50px` | 水平在前，可负 |
| `background-repeat` | `no-repeat` / `repeat-x` | 默认会平铺 |
| `background-size` | `cover` / `contain` | cover 裁切、contain 留白 |
| `border` | `1px solid #ddd` | 三要素里样式必须有 |
| `border-collapse` | `collapse` | 表格细线 |
| `border-radius` | `50%` / `8px` | 正圆需正方形 |
| `box-shadow` | `x y 模糊 扩散 色` | `inset` 为内阴影 |
| `box-sizing` | `border-box` | 内减模式，项目标配 |
| `clear` | `both` | 只对块级有效 |
| `color` | `#333` / `rgba()` | 只影响文字 |
| `content` | `""` / `"★"` | 伪元素必须写 |
| `cursor` | `pointer` / `text` / `move` | 可点击必加 pointer |
| `display` | `block` / `inline-block` / `inline` | 转模式不改语义 |
| `flex` | `1` | 分配剩余空间 |
| `flex-direction` | `row` / `column` | 改了它两轴互换 |
| `flex-shrink` | `0` | 禁止被压缩 |
| `flex-wrap` | `wrap` / `nowrap` | 默认不换行 |
| `float` | `left` / `right` | 脱标，父级要清浮动 |
| `font` | `italic 700 30px/2 楷体` | 字号 + 字体必写 |
| `font-family` | 字体名列表, `sans-serif` | 英文逗号，末尾兜底 |
| `font-size` | `16px` | PC 端用 px，必须带单位 |
| `font-style` | `normal` / `italic` | 常用于清掉斜体 |
| `font-weight` | `400` / `700` | 数字不加单位 |
| `height` | `200px` | 默认只算内容区 |
| `justify-content` | `space-between` / `center` | 主轴对齐 |
| `left` | `0` / `50%` | 定位偏移 |
| `line-height` | `30px` / `2` | 纯数字 = 倍数 |
| `list-style` | `none` | 去项目符号 |
| `margin` | `0 auto` / `50px` | 不撑大盒子，可为负 |
| `opacity` | `0` ~ `1` | 连内容一起透明 |
| `outline` | `none` | 去表单焦点蓝框 |
| `overflow` | `hidden` / `auto` / `scroll` | hidden 兼清浮动 |
| `padding` | `10px` / `10px 20px` | 上右下左，不可为负 |
| `position` | `relative` / `absolute` / `fixed` | 只有 relative 不脱标 |
| `text-align` | `left` / `center` / `right` | 只管水平 |
| `text-decoration` | `none` / `underline` | 去链接下划线 |
| `text-indent` | `2em` | 只缩首行 |
| `text-overflow` | `ellipsis` | 配 `nowrap` + `hidden` |
| `top` | `0` / `50%` | 无 up、down |
| `transition` | `all .3s` / `width 1s` | 写在元素本身 |
| `vertical-align` | `middle` / `top` / `baseline` | 只对行内 / 行内块 |
| `white-space` | `nowrap` | 强制不换行 |
| `width` | `200px` | 块级默认占满父级 |
| `z-index` | `10` / `100` | 必须已定位 |

**选择器速查**

| 写法 | 选中什么 | 权重 |
| --- | --- | --- |
| `*` | 全部元素 | 0,0,0,0 |
| `div` | 所有同名标签 | 0,0,0,1 |
| `.box` | 所有该类名标签 | 0,0,1,0 |
| `#box` | id 唯一的那个 | 0,1,0,0 |
| `div span` | 所有层级的后代 | 累加 |
| `div > span` | 只直接子级 | 累加 |
| `div, p` | 多组，共用样式 | 各自算 |
| `p.box` | 是 p 且 class 是 box | 累加 |
| `:hover` | 鼠标悬停状态 | 同所在选择器 |
| `::before` / `::after` | 元素内部最前 / 最后 | 0,0,0,1 |
| `:first-child` / `:last-child` | 兄弟里第一个 / 最后一个 | 同伪类 |
| `:nth-child(N)` | 第 N 个，N 从 1 开始 | 同伪类 |

**权重速查**：`（行内, id 个数, 类个数, 标签个数）`，从左向右逐位比，**不进位**；`!important` 最高，继承最低。
