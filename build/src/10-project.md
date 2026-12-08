# 工程化与页面规范

前面九章是"零件"，这一章讲"怎么组织"。区别在于：零件写错只影响一个元素，组织写错会影响整个项目后续每一次改动。

## 标准项目目录

一个静态站点按"素材 / 图标 / 样式 / 入口页"四层分目录：

```text
xtx-pc/
|-- images/        存放固定使用的图片素材（logo、样式修饰图等）
|-- uploads/       存放非固定使用的图片素材（商品图、宣传图等需要上传的）
|-- iconfont/      字体图标素材
|-- css/           存放 CSS 文件（link 标签引入）
|   |-- base.css     基础公共样式
|   |-- common.css   各页面相同模块的重复样式（头部、底部）
|   `-- index.css    首页 CSS 样式
`-- index.html     首页 HTML 文件
```

| 目录 | 放什么 | 判断标准 |
| --- | --- | --- |
| `images` | logo、背景、装饰小图 | **固定不变**的素材 |
| `uploads` | 商品图、用户头像、运营图 | **需要上传 / 会变**的素材 |
| `iconfont` | 字体图标文件 | — |
| `css` | 全部样式文件 | — |

> [!TIP] images 与 uploads 的区别
> 唯一标准是"**这张图会不会换**"。logo 十年不变 → `images`；商品图每天上新 → `uploads`。这样分开，做备份、做 CDN、做清理时才有依据。

## CSS 三层拆分

| 文件 | 职责 | 引入顺序 |
| --- | --- | --- |
| `base.css` | 基础公共样式：重置默认、统一字体、去列表符号、去链接下划线 | **第 1** |
| `common.css` | 各页面相同的模块样式：头部、底部、按钮 | **第 2** |
| `index.css` | 当前页面独有的样式 | **第 3** |

```html
<head>
    <!-- 先清除（base）再设置（index） -->
    <link rel="stylesheet" href="./css/base.css">
    <link rel="stylesheet" href="./css/index.css">
</head>
```

> [!WARN] 顺序不能反
> 后引入的样式会覆盖先引入的（同权重时）。如果 `index.css` 写在 `base.css` 前面，页面级样式会被基础样式覆盖，表现为"改了没反应"。

### base.css 的标准内容

```css
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

li {
    list-style: none;
}

body {
    font: 14px/1.5 "Microsoft Yahei", "Hiragino Sans GB", "Heiti SC",
          "WenQuanYi Micro Hei", sans-serif;
    color: #333;
}

a {
    color: #333;
    text-decoration: none;
}
```

这二十行是所有页面的起点。注意 `body` 用 `font` 复合属性一次设定字号、行高、字体族，靠**继承**让全页生效。

## 命名规范

| 规范 | 说明 | 示例 |
| --- | --- | --- |
| 语义化 | 见名知意，不用 `a`、`b`、`div1` | `news-hd` 而不是 `hd1` |
| 小写 | 全部小写，避免 Linux 服务器大小写敏感 | `CourseList` ✗ |
| 连字符 | 多个单词用 `-` 连接 | `news-list` |
| 不用中文 / 纯数字 | 类名以字母开头 | `1box` ✗ |
| 结构化命名 | 按"模块-元素-状态"分层 | `course-hd`、`course-bd`、`course-hd-more` |

项目里用到的模块命名：

```text
.header / .navigate / .search / .user      头部及内部模块
.banner / .banner-left / .banner-right     横幅及左右分区
.recommend / .course / .footer             大区块
.hd / .bd                                  模块的头部 / 主体（head / body 缩写）
.more / .modify / .download                功能链接
.active                                    当前选中状态
```

> [!TIP] hd / bd 是什么
> 电商项目里普遍用 `.hd`（head）表示模块的标题栏（左标题 + 右"查看更多"），`.bd`（body）表示模块的内容区。这样不同模块的标题栏可以共用一套样式。

## 版面宽度与版心

PC 页面通常固定内容宽度，居中显示，两侧留白：

```css
.wrapper {
    width: 1200px;
    margin: 0 auto;
}
```

```html
<!-- 用法：内容区套一层 wrapper -->
<div class="header">
    <div class="wrapper"> … </div>
</div>
```

**为什么要包一层**：外层负责背景色铺满整屏，内层负责内容居中。如果直接给外层设 `width: 1200px`，背景色就只有 1200 宽，两侧露出白色。

```css
.header {
    height: 100px;
    background-color: #fff;   /* 铺满整屏 */
}
.header .wrapper {
    display: flex;            /* 内容限定在 1200 */
    padding-top: 30px;
}
```

这是"全屏背景 + 居中内容"的标准双层结构，项目里每一个区块都是这个模式。

## SEO 三大标签

SEO（搜索引擎优化）决定网站在搜索结果里的排名与展示效果。

**头部三个标签**

| 标签 | 作用 |
| --- | --- |
| `title` | 网页标题，权重最高 |
| `description` | 网页描述，显示在搜索结果的摘要里 |
| `keywords` | 网页关键词 |

```html
<head>
    <title>学成在线 - 前端开发工程师培训</title>
    <meta name="description" content="学成在线，专注前端开发工程师培养……">
    <meta name="keywords" content="前端培训,HTML,CSS,JavaScript">
</head>
```

**提升 SEO 的常见做法**

1. 竞价排名（付费）。
2. 将网页制作成 `.html` 后缀的静态页。
3. **标签语义化**——在合适的地方使用合适的标签。
4. 合理的标题层级与内部链接。

> [!WARN] 关键词不要堆砌
> `title` 唯一且与内容相关。把几十个关键词塞进 `title` 或 `description`，会被搜索引擎判定为作弊而降权。

## favicon 图标

浏览器标题栏 / 标签页上显示的小图标。

```html
<link rel="shortcut icon" href="favicon.ico" type="image/x-icon">
```

| 要点 | 说明 |
| --- | --- |
| 文件名 | `favicon.ico` |
| 位置 | 一般放在网站**根目录** |
| 引入 | `link` 标签，写在 `head` 里 |

放在根目录时，浏览器会自动请求 `/favicon.ico`，即使不写 `link` 也能显示。放在子目录则 `href` 必须写对路径。

> [!WARN] 页面在子目录时的路径
> 如果 `index.html` 在子目录、`favicon.ico` 在根目录，写 `href="./favicon.ico"` 会 404。应写 `href="/favicon.ico"`（以 `/` 开头表示站点根目录）。

## 一个页面的制作流程

实际开发一个静态页面的顺序，是这套知识真正"串起来"的方式：

1. **分析布局**：把设计稿切成若干横条（头部 / 横幅 / 推荐 / 内容 / 页脚），每条再切左右或上下。
2. **搭结构**：按区块写 HTML，用 `div` + 语义 class，标题用 `h1~h6`，列表用 `ul>li`。
3. **写 reset**：`base.css` 三件套 + 字体 + 去下划线。
4. **写版心**：`.wrapper { width: 1200px; margin: 0 auto; }`。
5. **逐块还原**：从外到内，先定尺寸（宽高），再调位置（flex / margin），最后调细节（字号、颜色、圆角、阴影）。
6. **统一状态**：`:hover`、`.active` 的样式统一写在模块末尾。
7. **自检**：对照第 13 章易错清单逐项检查。

> [!TIP] 第 5 步的顺序为什么重要
> 先定尺寸再调位置，是因为**尺寸决定了布局可行性**。一个 228px 宽的卡片放 5 个正好 1140 + 间隙，放 6 个就要溢出。先算清楚尺寸，后面才不用反复推翻。

## 本章速查

| 要做的事 | 做法 |
| --- | --- |
| 建目录 | `images` / `uploads` / `iconfont` / `css` + `index.html` |
| CSS 分层 | `base.css` → `common.css` → `index.css`（顺序固定） |
| 版心居中 | `.wrapper { width: 1200px; margin: 0 auto; }` |
| 全屏背景 + 居中内容 | 外层给背景，内层套 `.wrapper` |
| 清零默认样式 | `* { margin:0; padding:0; box-sizing:border-box; }` |
| SEO | `title` + `meta description` + `meta keywords` |
| 网页图标 | `favicon.ico` 放根目录 + `link rel="shortcut icon"` |
