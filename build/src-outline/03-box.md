# 盒子与尺寸

页面上每个元素都是一个矩形盒子。**绝大多数"样式为什么不生效"最终都归到这一章**。

## 盒模型的四层

从内到外：**内容区 → 内边距 → 边框线 → 外边距**

| 层 | 属性 | 是否撑大盒子 |
| --- | --- | --- |
| 内容区 | `width` / `height` | — |
| 内边距 | `padding` | **是** |
| 边框线 | `border` | **是** |
| 外边距 | `margin` | 否（在盒子外面） |

**默认（content-box）尺寸公式**

```text
盒子总宽 = width + padding-left + padding-right + border-left + border-right
盒子总高 = height + padding-top + padding-bottom + border-top + border-bottom
```

- 例：`width:200px` + `padding:10px 20px 40px 80px` + `border:5px` → 实际宽 `200+80+20+5+5 = 310px`
- `margin` **不进公式**，它只在盒子外面推开别人
- `box-sizing: border-box`（内减模式）：`width` 直接表示盒子外观宽度，padding/border 从里面扣
- ▲ 忘记 `border-box` → 盒子永远比写的大一圈
- ▲ 背景色/背景图铺到 **border 以内**（padding + content），这是理解背景定位的基准

## border · padding · margin

**border**：复合属性，三要素"粗细 样式 颜色"，**顺序随意**

- 样式：`solid` 实线 / `dashed` 虚线 / `dotted` 点线
- 单方向：`border-top` / `border-right` / `border-bottom` / `border-left`
- ▲ 三要素里**只有样式不能省**，`2px red` 不显示边框

**padding**：内容与盒子边缘的距离，**不能为负**

| 值个数 | 示例 | 含义 |
| --- | --- | --- |
| 1 | `padding: 10px` | 四边相同 |
| 2 | `padding: 10px 80px` | 上下 10 / 左右 80 |
| 3 | `padding: 10px 40px 80px` | 上 10 / 左右 40 / 下 80 |
| 4 | `padding: 10px 20px 40px 80px` | 上右下左 |

- 记忆：**上右下左顺时针，值不够时对边补齐**

**margin**：盒子外面的距离，**可为负**，不撑大盒子

- 水平居中：`margin: 0 auto` —— **盒子必须有宽度**
- ▲ `margin: auto 0` 不能垂直居中，上下 `auto` 一律按 0 处理
- ▲ 没给 `width` 时 `margin: 0 auto` 看不出效果

## margin 合并与塌陷

**合并**（兄弟之间）

- 垂直相邻的两个块级元素，上下 margin 取**较大值**，不是相加
- 只发生在垂直方向，左右不合并
- 规避：只给一个方向写 margin；父级加 `padding` / `border`；或改用 flex

**塌陷**（父子之间）

- 子级 `margin-top` 会"传染"给父级，导致父级整体下移
- 三种解法：父级加 `padding-top` / `overflow: hidden` / `border-top`
- 三种解法的共同本质：**给父级制造隔断**，让父子 margin 不再相邻
- ▲ `overflow: hidden` 最常用，但会裁剪超出父级的子元素（阴影、下拉菜单）

## 显示模式与行内元素

| 取值 | 独占一行 | 能设宽高 | 典型标签 |
| --- | --- | --- | --- |
| `block` | 是 | 能 | `div` `p` `h1` `li` |
| `inline-block` | 否 | **能** | `input` `button` `img` |
| `inline` | 否 | 不能 | `span` `a` `em` |

**行内元素的三条限制**

- 设 `width` / `height` **无效** → 转 `inline-block`
- 设上下 `margin` / `padding` **无效**，不参与行盒高度 → 只能靠 `line-height` 改垂直位置
- `margin: 0 auto` **无效** → 用父级 `text-align: center`

- ▲ 显示模式转换只改渲染行为，不改 HTML 语义
- ▲ `inline-block` 会带基线对齐问题，底部可能出现缝隙

## 溢出 · 圆角 · 阴影

| 属性 | 常用取值 | 说明 |
| --- | --- | --- |
| `overflow` | `hidden` / `auto` / `scroll` | `auto` 最常用；`hidden` 兼职能清浮动、修塌陷 |
| `border-radius` | `50%` / `8px` | 正圆需正方形；胶囊取高度一半 |
| `box-shadow` | `x y 模糊 扩散 颜色` | `inset` 内阴影；x y 必写 |

- `overflow`：`scroll` 永远留滚动条槽，`auto` 溢出才出
- 单方向控制：`overflow-x` / `overflow-y`
- 圆角会裁剪背景色和背景图，所以圆形头像直接加 `border-radius: 50%` 即可
- 阴影**不占布局空间**，不影响尺寸和居中计算
- ▲ 长方形给 `50%` 得到的是椭圆，不是圆

## 重置默认样式

```css
* { margin: 0; padding: 0; box-sizing: border-box; }
li { list-style: none; }
a  { text-decoration: none; color: #333; }
body {
    font: 14px/1.5 "Microsoft Yahei", sans-serif;
    color: #333;
}
```

- 前四行是所有项目的起手式，放在 `base.css` 最前面
- `body` 用 `font` 复合属性一次设定字号、行高、字体族，靠**继承**全页生效
- ▲ 重置 `margin`/`padding` 不影响 `border`，`input`/`button` 的默认边框要单独写 `border: 0`
- ▲ `outline: none` 用来去掉表单聚焦时的蓝色焦点框
