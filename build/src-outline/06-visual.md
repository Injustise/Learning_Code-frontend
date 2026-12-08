# 视觉与交互

这一章管"看起来怎么样"和"动起来怎么样"。内容零碎，但每条都在项目里真实用到。

## 背景

| 属性 | 常用取值 | 要点 |
| --- | --- | --- |
| `background-color` | `#fff` / `rgba(0,0,0,.42)` | 半透明用 rgba |
| `background-image` | `url(路径)` | 路径相对 **CSS 文件** |
| `background-repeat` | `no-repeat` / `repeat-x` / `repeat-y` | 默认**会平铺** |
| `background-position` | `center` / `50px -100px` | 水平在前，数字可负 |
| `background-size` | `cover` / `contain` / `50%` / `200px 100px` | 缩写 `bgz` |
| `background-attachment` | `fixed` | 背景不随内容滚动 |

- `cover`：等比例**铺满**，可能被裁切；`contain`：等比例**装入**，可能留白
- 位置关键字可换顺序，也可只写一个（另一方向默认居中）；**数字必须写两个**
- 复合写法：`background: 色 图 平铺 位置/尺寸 固定`，位置与尺寸用 `/` 连接
- 文字前带小图标的经典写法：

```css
.link {
    padding-left: 20px;
    background: url(icon.png) no-repeat 0 center / 16px 16px;
}
```

- ▲ 背景图必须有盒子宽高才看得见，内容为空时更要显式写
- ▲ 默认平铺，做单个图标几乎总要 `no-repeat`
- ▲ 复合写法会重置没写出的子属性

## 过渡与透明度

**transition**：给两个状态之间加动画

```css
img {
    transition: all 1s;      /* 过渡的属性  花费时间 */
}
img:hover { width: 500px; }
```

- 四个子属性顺序：`property` → `duration` → `timing-function` → `delay`
- 时长必须带单位：`1s` 或 `300ms`
- 复合写法里**第一个时间是 duration，第二个才是 delay**
- ▲ `transition` 必须写在**元素本身**。写在 `:hover` 里，鼠标移开时过渡消失、元素瞬间跳回
- ▲ 时间漏单位则完全不生效

**opacity**：`0`（全透明）~ `1`（不透明）

- 控制**整个元素**，背景和内容一起透明
- ▲ 只想背景半透明、文字清晰，要用 `rgba` 背景色，不能用 `opacity`

## 光标与其他细节

| 属性 | 取值 | 说明 |
| --- | --- | --- |
| `cursor` | `default` / `pointer` / `text` / `move` | 鼠标指针样式 |
| `vertical-align` | `baseline` / `top` / `middle` / `bottom` | 行内元素垂直对齐 |
| `outline` | `none` | 去表单聚焦蓝框 |
| `border-radius` | `50%` / `8px` | 正圆需正方形 |
| `box-shadow` | `x y 模糊 扩散 颜色` | `inset` 内阴影 |

- 可点击元素一定要 `cursor: pointer`：用 `div` 做按钮、`a` 不带 `href` 时浏览器不会自动给小手
- ▲ 悬停变色、悬停显示箭头这类效果，靠的是 `.parent:hover .child` 这种**后代 + 状态**组合

```css
/* 悬停整块时，让里面的箭头出现 */
.banner:hover .prev { display: block; }
```

- 淡入淡出的轻量做法：`opacity: 0` + `transition: opacity .3s`，悬停时 `opacity: 1`
