# 布局

布局解决"元素摆在哪"。四条路：标准流（默认）、浮动、Flex、定位。

## 标准流与版心

- 标准流规则：块级元素**从上到下**排，行内/行内块**从左到右**排
- 版心（内容区固定宽度居中）：

```css
.wrapper { width: 1200px; margin: 0 auto; }
```

- 全屏背景 + 居中内容需要**双层结构**：

```html
<div class="header">          <!-- 外层：背景铺满 -->
    <div class="wrapper">     <!-- 内层：内容限宽 -->
    </div>
</div>
```

- ▲ 外层直接写 `width: 1200px`，背景色就只有 1200 宽，两侧露白

## 浮动与清除浮动

- `float: left / right`：让盒子向左/右浮动
- 四个特点：**顶对齐** · **具备行内块特点**（能设宽高） · 父级不够宽**会换行** · **脱标**
- 脱标后果：父级不被子级撑开 → **高度塌陷**，后面的元素顶上来
- 本质用途：**图文混排**（只让图片浮动，文字不浮动才环绕）

**清除浮动的四种写法**

```css
/* 推荐：双伪元素 */
.clearfix::before,
.clearfix::after { content: ""; display: table; }
.clearfix::after  { clear: both; }

/* 单伪元素 */
.clearfix::after { content: ""; display: block; clear: both; }

/* 父级 overflow */
.father { overflow: hidden; }
```

- 第四种：额外标签法——父内容最后加一个块级 `<div style="clear: both"></div>`
- ▲ 额外标签必须是**块级**且放在**最后**，否则清不到
- ▲ 单伪元素漏 `display: block` 时 `clear` 无效
- ▲ `overflow: hidden` 会裁掉溢出内容

## Flex 弹性布局

给**父元素**设 `display: flex`，父变**弹性容器**，直接子元素变**弹性项目**。

**主轴与侧轴**：主轴默认**水平**，侧轴默认**垂直**。`flex-direction: column` 后两者互换。

**容器属性**（写在父级）

| 属性 | 取值 | 作用 |
| --- | --- | --- |
| `display` | `flex` | 创建弹性容器 |
| `flex-direction` | `row` / `column` / `row-reverse` / `column-reverse` | 改主轴方向 |
| `justify-content` | `flex-start` / `flex-end` / `center` / `space-between` / `space-around` / `space-evenly` | **主轴**对齐 |
| `align-items` | `stretch` / `center` / `flex-start` / `flex-end` | **侧轴**对齐（全部项目） |
| `flex-wrap` | `nowrap`（默认）/ `wrap` | 是否换行 |
| `align-content` | 同 `justify-content` | **多行**的行对齐 |

**项目属性**（写在子级）

- `flex: 1` —— 占满剩余空间，按比例分配
- `flex-shrink: 0` —— 禁止被压缩（固定宽度必加）
- `align-self` —— 单独改这一个项目的侧轴对齐

- 三个 `space-*` 的区别：`between` 空白只在项目之间；`around` 每个项目两侧等距；`evenly` 所有间距完全相等
- ▲ `display: flex` 只影响**直接子元素**，孙子元素不受影响
- ▲ 默认 `nowrap`，超宽时是**压缩子项**而不是折行
- ▲ `align-content` 只对**多行**生效，没 `flex-wrap: wrap` 就看不出效果
- ▲ `align-items: center` 没效果，多半是子项没设高度被 `stretch` 拉满了
- ▲ 改成 `column` 后，`justify-content` 与 `align-items` 的方向**全部互换**

## 定位

| 定位 | 属性值 | 脱标 | 参照物 | 显示模式 |
| --- | --- | --- | --- | --- |
| 相对 | `relative` | **否** | 自己原来的位置 | 不变 |
| 绝对 | `absolute` | 是 | ① 最近的已定位祖先 ② 浏览器可视区 | 行内块 |
| 固定 | `fixed` | 是 | 浏览器窗口 | 行内块 |

- 偏移属性只有 `top` / `right` / `bottom` / `left`，**没有 `up` / `down`**
- **子绝父相**：父级 `relative` 给子级当参照物，父级自己不该动
- `fixed` 用于固定导航、客服悬浮按钮、回到顶部
- **定位居中**三步：

```css
.center {
    position: absolute;
    left: 50%; top: 50%;
    transform: translate(-50%, -50%);
}
```

- **z-index**：控制定位元素的层级；数值大的在上；不设时后写的在上
- ▲ 父级漏 `position: relative`，子级会一路找到浏览器窗口，角标跑到页面右上角
- ▲ 绝对定位不占位，父级会塌陷，需要另给高度
- ▲ `z-index` 只对**已定位**元素生效
- ▲ 只写 `left/top: 50%` 不回移，盒子是"左上角在中心"，偏到右下

## 居中方案总表

| 要居中什么 | 方案 | 关键 |
| --- | --- | --- |
| 块级盒子水平 | `margin: 0 auto` | 必须有 `width` |
| 行内内容水平 | 父级 `text-align: center` | 文字、`img`、`inline-block` |
| 单行文字垂直 | `line-height` = 容器高 | 只能单行 |
| 任意盒子双轴 | flex 三行 | 首选 |
| 需悬浮的元素 | 定位 + `translate(-50%,-50%)` | 弹窗、loading |
| 行内元素垂直 | `vertical-align: middle` | 只对行内/行内块 |

```css
/* flex 双轴居中 */
.center { display: flex; justify-content: center; align-items: center; }
```
