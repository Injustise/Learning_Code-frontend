# 文字与排版

区分方法看前缀：`font-*` 与 `line-height` 管**字形**，`text-*` 与 `color` 管**排布**。

## 字体属性

**font-family**：字体名列表，从**左向右**依次查找，找到第一个装了的就用

```css
font-family: Microsoft YaHei, Heiti SC, tahoma, arial, sans-serif;
```

- 用**英文逗号**分隔，末尾必须写**通用字体族**兜底（`sans-serif` 无衬线）
- 带空格的字体名不加引号；`"\5B8B\4F53"` 是"宋体"的 Unicode 转义写法
- ▲ 写成中文逗号 `，` 会让整条声明失效

**font-size**：文字尺寸，PC 端最常用 `px`

- ▲ 必须带单位，`font-size: 30` 无效且不报错

**font-weight**：`400` 正常 / `700` 加粗，等价关键字 `normal` / `bold`

- 标题、`strong`、`b` 默认加粗，做细体标题要显式 `font-weight: 400`
- ▲ 数字写法不加单位，`700px` 是错的

**font-style**：`normal` / `italic`

- 最常见的用途是**清除**倾斜：`em`、`i` 默认斜体，只要语义不要外观时写 `normal`

**line-height**：多行文本的行距

- 两种写法：`30px` 固定值；`2` 表示当前字号的**倍数**
- ▲ 纯数字**不加单位**，`2px` 是 2 像素会压扁文字
- 单行文字垂直居中：`line-height` = 容器高度

## 文本属性

| 属性 | 取值 | 要点 |
| --- | --- | --- |
| `text-indent` | `2em`（推荐）/ `px` | 只缩**首行**；`1em` = 当前字号 |
| `text-align` | `left` / `center` / `right` | 只管**水平**，管内容不管盒子 |
| `text-decoration` | `none` / `underline` / `line-through` / `overline` | `none` 去链接下划线 |
| `color` | `#333` / `rgba()` | 只影响文字，不影响背景 |

- `text-indent: 2em` 随字号自动变，不用改代码
- ▲ `text-align: center` 不能让块级盒子自己居中，那是 `margin: 0 auto` 的活
- ▲ `underline` 是下划线，`line-through` 是删除线，容易记反

## font 复合属性与垂直对齐

**font 简写**：一个属性对应多个值，空格隔开，**必须按顺序**

```text
font: 是否倾斜  是否加粗  字号/行高  字体
font: italic   700      30px/2    楷体;
```

- 斜杠 `/` 连接字号与行高，两侧**不留空格**
- **字号和字体必须写**，否则整条 `font` 不生效
- ▲ `font` 会**重置**未写出的子属性（如把原有的 `font-weight: 700` 冲成 400）
- ▲ 稳妥做法：要么把需要的都写进 `font`，要么把 `font` 写在最前面

**vertical-align**：调整**行内 / 行内块**元素的垂直对齐

- 取值：`baseline`（默认）/ `top` / `middle` / `bottom`
- 图片底部缝隙的成因：行内块按**基线**对齐，基线下方还留了字母下伸的空间
- 两种解法：`img { display: block }`（最常用）或 `vertical-align: middle`
- ▲ 转成 `display: block` 后 `vertical-align` 就完全无效了，两条路互斥
- ▲ 只对行内、行内块、表格单元格生效，块级元素无效

## 颜色与单位

| 颜色写法 | 示例 | 用途 |
| --- | --- | --- |
| 关键字 | `red` | 测试 |
| rgb | `rgb(0,164,255)` | 各通道 0–255 |
| rgba | `rgba(0,0,0,0.42)` | **半透明遮罩** |
| 十六进制 | `#00a4ff` / `#333` | **设计稿取值** |

- 十六进制简写：每两位相同可省一位，`#000000` → `#000`，`#ffcc00` → `#fc0`
- ▲ `rgba` 有四个参数，少写 `a` 就退化成 `rgb`
- ▲ 透明度写 `0.5` 不是 `50`
- ▲ `#f0c0a0` 不满足"每两位相同"，不能简写

| 单位 | 相对谁 | 典型用途 |
| --- | --- | --- |
| `px` | 固定像素 | PC 端一切尺寸 |
| `%` | 父级宽 / 自身 / 盒子（视属性） | 宽度、圆角、背景尺寸 |
| `em` | 当前元素字号 | `text-indent: 2em` |
| `rem` | 根元素字号 | 移动端适配 |
| `vw` / `vh` | 视口宽 / 高 | 全屏区块 |

- ▲ 同一个 `%` 有四个不同参照：`width` 相对父级、`border-radius` 相对自身、`translate` 相对自身宽、`background-size` 相对盒子
