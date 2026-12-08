# 易错点清单

按「症状 → 原因 → 解法」组织。页面不对时从这一章按现象找。

## 结构与表单

| 症状 | 原因 | 解法 |
| --- | --- | --- |
| 中文全是乱码 | `charset` 没放 head 最前 | 移到 `<head>` 第一行 |
| 表格看不见线 | 表格默认无边框 | `border="1"` 或 CSS 边框 |
| 合并单元格后表格错位 | 没删被合并的 `td` | 删掉多余单元格 |
| 两个单选框能同时选 | 漏 `name` 或拼写不一致 | 同组 `name` 完全一致 |
| 点删除按钮整页刷新 | `button` 默认 `submit` | 显式写 `type="button"` |
| 重置按钮没清空 | `reset` 恢复**初始值** | 初始值写成空，或改用 JS |
| 文本域里有多余空格 | 标签内缩进被当内容 | 文字紧贴标签写 |
| 多个空格只显示一个 | HTML 折叠连续空白 | 用 `&nbsp;` |
| 图片显示不出来 | 路径基准搞错 | `img` 相对 HTML 文件 |

## 选择器与权重

| 症状 | 原因 | 解法 |
| --- | --- | --- |
| 样式完全不生效 | `link` 漏 `rel` 或路径错 | 检查两个属性 + 路径 |
| 改了样式没反应 | 权重被更高规则覆盖 | F12 看 Computed |
| 只能靠 `!important` 才生效 | 有权重更高的声明 | 精确定位冲突，别滥用 |
| `:hover` 不生效 | 写成 `.box :hover` 或 `::hover` | 写成 `.box:hover` |
| 访问过的链接不变悬停色 | LVHA 顺序写反 | `link`→`visited`→`hover`→`active` |
| `::before` 什么都不出现 | 漏写 `content` | 加 `content: ""` |
| `::before` 设宽高无效 | 伪元素默认行内 | 加 `display: block` |
| 交集选择器选不中 | 标签名写在了类名后 | 标签名必须在最前 |

## 盒模型

| 症状 | 原因 | 解法 |
| --- | --- | --- |
| 盒子比写的大 | padding / border 额外撑大 | `box-sizing: border-box` |
| 边框不显示 | 漏了线条样式 | 补 `solid` / `dashed` |
| `margin: 0 auto` 不居中 | 盒子没有宽度 | 显式给 `width` |
| `margin: auto 0` 不能上下居中 | 上下 auto 一律按 0 | 用 flex 或定位 |
| 两个盒子间距比预期小 | 垂直 margin 合并取大值 | 只写一个方向 |
| 子元素 `margin-top` 顶飞父级 | 父子 margin 塌陷 | 父级 `overflow:hidden` / `padding-top` |
| `span` 设了宽高无效 | 行内元素不响应宽高 | `display: inline-block` |
| `span` 上下 margin 无效 | 行内不吃垂直 margin | 转 inline-block 或改 `line-height` |
| `padding` 写负数无效 | padding 不允许负值 | 改用 `margin` |
| 圆角变椭圆 | 盒子不是正方形 | 保证宽高相等 |

## 布局

| 症状 | 原因 | 解法 |
| --- | --- | --- |
| 父级高度为 0 | 子级浮动脱标 | 清浮动 |
| 后面的内容压住浮动 | 同上，脱标 | 清浮动 |
| 清除浮动无效 | 额外标签是行内或位置不对 | 块级标签 + 放最后 |
| Flex 不换行、子项被压扁 | 默认 `nowrap` | `flex-wrap: wrap` |
| `align-content` 没效果 | 单行状态 | 先 `flex-wrap: wrap` |
| `align-items: center` 没效果 | 子项没高度被 stretch 拉满 | 给子项设高度 |
| 改成 `column` 后对齐全乱 | 主轴换了，两轴方向互换 | 记住 `justify-content` 管主轴 |
| 固定宽度被压缩 | flex 子项默认可收缩 | `flex-shrink: 0` |
| 角标跑到页面右上角 | 父级没有定位 | 父级 `position: relative` |
| 绝对定位后父级塌了 | 脱标不占位 | 父级显式给高度 |
| `z-index` 不生效 | 元素未定位 | 补 `position` |
| `z-index` 很大仍被盖住 | 父级层叠上下文限制 | 调整父级 `z-index` |
| 定位居中偏到右下 | 只写了 `left/top: 50%` | 补 `translate(-50%,-50%)` |

## 视觉与资源

| 症状 | 原因 | 解法 |
| --- | --- | --- |
| hover 过渡移出时消失 | `transition` 写在 `:hover` 里 | 移到元素本身 |
| 过渡完全没动 | 时间值漏单位 | 写 `1s` 而不是 `1` |
| 背景图不显示 | 盒子没有宽高 | 显式 `width` / `height` |
| 背景图重复一大片 | 默认 `repeat` | `no-repeat` |
| 背景图位置偏了 | 只写一个值 | 写两个值 |
| 图片底部有缝隙 | 行内块按基线对齐 | `display: block` |
| 图片变形 | 同时写死宽高且比例不符 | 只写 `width` |
| `vertical-align` 无效 | 元素是块级 | 只对行内/行内块生效 |
| 精灵图露出旁边图标 | 盒子尺寸与小图不一致 | 盒子 = 小图尺寸 |
| 字体图标显示成方块 | 漏 `iconfont` 基类或没引 css | 两个类名都写 |
| logo 文字露出来了 | 用背景图但没藏文字 | `font-size: 0` |
| 表单聚焦有蓝框 | 浏览器默认 outline | `outline: none` |

## 工程

| 症状 | 原因 | 解法 |
| --- | --- | --- |
| CSS 改了没生效 | 引入顺序错被覆盖 | `base`→`common`→`index` |
| 某些页面样式全丢 | 相对路径且页面在子目录 | 统一用 `/css/...` |
| 图片本地正常上线 404 | 文件名大小写不一致 | 全部小写 |
| 字体图标上线不显示 | 只拷了 `.ttf` | 整个 iconfont 目录上传 |
| favicon 不显示 | 放子目录但 href 写错 | 放根目录或 `/favicon.ico` |

**排查顺序**：F12 看元素 → 看 Computed 被划掉的声明 → 量盒子尺寸 → 判断是否脱标 → 查 margin 合并 / 基线对齐 / 行内元素这三个隐形因素。
