# 易错点清单

这一章按「**看到的症状 → 真正的原因 → 怎么修**」组织，专门用于排错。遇到"明明写了却不生效"的情况，直接从这里按症状找。

## HTML 结构类

| 症状 | 原因 | 解决 |
| --- | --- | --- |
| 中文全是乱码 | `charset` 写在 `head` 后面，或编码与实际不符 | `<meta charset="UTF-8">` 放 `head` 最前 |
| 页面上看不到表格线 | 表格默认无边框 | `table { border: 1px solid; }` 或 `border-collapse` |
| 合并单元格后表格错位 | 只加了 `rowspan`，没删被合并的 `td` | 删掉多余单元格 |
| 两个单选框能同时选中 | 都漏写 `name`，或拼写不一致 | 同组 `radio` 用**完全相同**的 `name` |
| 删除按钮一点就刷新页面 | `<button>` 默认 `type="submit"` | 显式写 `type="button"` |
| 重置按钮没清空输入 | `reset` 恢复的是**初始值** | 初始值非空则写空 `value`，或改用 JS |
| 文本域里有多余空格 | `<textarea>` 内缩进会被当作内容 | 文字紧贴标签写 |
| 图片显示不出来 | 路径基准搞错 | `img` 相对 **HTML** 文件，`background` 相对 **CSS** 文件 |
| 多个空格只显示一个 | HTML 折叠连续空白 | 用 `&nbsp;` |
| `dd` 显示在 `dt` 右边 | `dt`/`dd` 是同级，浏览器默认不换行 | 给 `dd` 加 `margin-left` 或改结构 |

## 选择器与权重类

| 症状 | 原因 | 解决 |
| --- | --- | --- |
| 样式完全不生效 | `link` 漏了 `rel="stylesheet"`，或 `href` 路径错 | 检查两个属性 + 路径 |
| 改了样式没反应 | 优先级被更高的选择器覆盖 | 用 F12 看实际生效的规则 |
| 加 `!important` 才生效 | 说明有权重更高的声明 | 精确定位冲突规则，而不是滥用 `!important` |
| `:hover` 不生效 | 写成 `.box :hover`（多了空格）或 `::hover` | 写成 `.box:hover` |
| 访问过的链接不变悬停色 | LVHA 顺序写错 | `:link` → `:visited` → `:hover` → `:active` |
| `::before` 什么都没出现 | 漏写 `content` | 加 `content: "";` |
| `::before` 设宽高无效 | 伪元素默认行内 | 加 `display: block` / `inline-block` |
| 交集选择器选不中 | 标签名写在了类名后面 | 标签名必须在最前：`p.box` |
| `.box` 在 `div` 上生效但 `p` 上不生效 | 类名大小写不一致 | CSS 区分大小写 |

## 盒模型类

| 症状 | 原因 | 解决 |
| --- | --- | --- |
| 盒子实际尺寸比写的大 | `content-box` 下 padding/border 额外撑大 | `box-sizing: border-box` |
| 边框不显示 | `border` 漏了线条样式 | 三要素补上 `solid` / `dashed` |
| `margin: 0 auto` 不居中 | 盒子没有宽度 | 显式给 `width` |
| `margin: auto 0` 不垂直居中 | 上下 `auto` 一律按 0 处理 | 改用 flex 或定位 |
| 两个盒子间距比预期小 | 垂直 margin 合并，取较大值 | 只写一个方向，或改 flex |
| 子元素 `margin-top` 顶飞父级 | margin 塌陷 | 父级加 `padding` / `border-top` / `overflow: hidden` |
| `span` 设了宽高无效 | 行内元素不响应宽高 | `display: inline-block` |
| `span` 的 `margin-top` 无效 | 行内元素垂直 margin 不生效 | 转 `inline-block`，或改 `line-height` |
| `padding` 写负数无效 | `padding` 不允许负值 | 改用 `margin` |
| 圆角变椭圆 | 盒子不是正方形 | 保证宽高相等 |

## 布局类

| 症状 | 原因 | 解决 |
| --- | --- | --- |
| 父级高度为 0 | 子级浮动脱标 | 清除浮动（双伪元素 / `overflow: hidden`） |
| 浮动子级后面的元素重叠 | 同样因为脱标 | 清除浮动 |
| 清除浮动无效 | 额外标签是行内元素，或没放在最后 | 用块级标签 + 放内容最后 |
| Flex 不换行，子项被压扁 | 默认 `nowrap` | `flex-wrap: wrap` |
| `align-content` 没效果 | 单行状态 | 先 `flex-wrap: wrap` 产生多行 |
| `align-items: center` 没效果 | 子项没高度，被 `stretch` 拉满 | 给子项设高度 |
| 改成 `column` 后对齐全乱 | 主轴换了，两个属性方向互换 | 记住 `justify-content` 管主轴 |
| 固定宽度被压缩 | flex 子项默认可收缩 | `flex-shrink: 0` |
| 角标跑到页面右上角 | 父级没有定位 | 父级加 `position: relative` |
| 绝对定位后父级塌陷 | 脱标不占位 | 父级显式给高度 |
| `z-index` 不生效 | 元素未定位 | 补 `position` |
| `z-index` 很大仍被盖住 | 父级层叠上下文限制 | 调整父级 `z-index` |
| 定位居中偏了一大截 | 只写了 `left/top: 50%` | 补 `translate(-50%,-50%)` |

## 视觉与交互类

| 症状 | 原因 | 解决 |
| --- | --- | --- |
| hover 过渡移出时消失 | `transition` 写在 `:hover` 里 | 移到元素本身选择器 |
| 过渡完全没动 | 时间值漏单位 | `1s` 而非 `1` |
| 背景图不显示 | 盒子没有宽高 | 显式 `width` / `height` |
| 背景图重复很多次 | 默认 `repeat` | `background-repeat: no-repeat` |
| 背景图定位偏了 | 只写了一个值，另一方向默认居中 | 写两个值 |
| 图片底部有空白缝隙 | 行内块按基线对齐 | `display: block` 或 `vertical-align` |
| `vertical-align` 无效 | 元素是块级 | 只对行内/行内块/表格单元格生效 |
| 图片变形了 | 同时设了宽高且比例不符 | 只写宽度，高度自动 |
| 精灵图露出旁边的图标 | 盒子尺寸与小图不一致 | 盒子宽高 = 小图宽高 |
| 精灵图位置不对 | 只写一个坐标值 | 必须写 `x y` 两个值 |
| 字体图标显示成方块 | 漏了 `iconfont` 基础类，或缺 `iconfont.css` | 两个类名都要写 |
| 字体图标显示成空白 | 只写了 `iconfont`，缺 `icon-xxx` | 补具体图标类 |
| logo 文字露出来了 | 用背景图但没藏文字 | `font-size: 0` 或 `text-indent: -9999px` |
| 表单聚焦有蓝框 | 浏览器默认 `outline` | `outline: none` |

## 工程与路径类

| 症状 | 原因 | 解决 |
| --- | --- | --- |
| CSS 改了没生效 | 引入顺序错，被 `base.css` 覆盖 | `base` → `common` → `index` |
| 某些页面样式全丢 | 用相对路径且页面在子目录 | 统一用 `/css/...` 或核对层级 |
| 图片在本地正常、上线 404 | 文件名大小写不一致（Linux 敏感） | 全部小写 |
| 字体图标上线不显示 | 只拷了 `.ttf`，没拷 `woff2`/`woff` | 整个 `iconfont` 目录一起上传 |
| favicon 不显示 | 放在子目录但 `href` 写错 | 放根目录，或 `href="/favicon.ico"` |

## 快速自查流程

页面"不对"但不知道从哪查时，按这个顺序走：

1. **F12 看元素**：是结构错了，还是样式没生效？
2. **样式没生效** → 看 Computed（最终样式），找被划掉的声明和它的来源（权重问题）。
3. **样式生效了但位置不对** → 量尺寸：宽高、padding、border、margin 是否符合盒模型公式。
4. **尺寸对但排列不对** → 判断元素是"在标准流里"还是"脱标了"（浮动、绝对定位、固定定位）。
5. **都正常但有缝隙/错位** → 想到基线对齐、margin 合并、行内元素这三大隐形因素。
