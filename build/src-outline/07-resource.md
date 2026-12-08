# 资源与工程

前面六章是"怎么写"，这一章是"怎么组织"。零件写错只影响一个元素，组织写错会影响项目后续每一次改动。

## 图片与精灵图

- 内容性图片用 `<img>`（可被搜索、可被朗读）；装饰性图片用**背景图**
- `<img>` 的 `alt` 必写：加载失败的替代文字 + 屏幕阅读器朗读
- 只写 `width` 一个值时，高度自动等比

**精灵图**：多张小图拼成一张大图，用负的 `background-position` 取景

```css
.icon {
    width: 16px;                              /* 必须与小图完全一致 */
    height: 16px;
    background: url(sprite.png) no-repeat -100px -50px;
}
```

- 三步：盒子尺寸 = 小图尺寸 → 设背景图 → `background-position` 取小图左上角坐标的**负值**
- ▲ 盒子尺寸必须与小图完全一致，否则会露出旁边的图标
- ▲ 必须写**两个**坐标值，只写一个时另一个默认为居中
- ▲ 必须配 `no-repeat`

## 字体图标

本质是字体，看着是图标。用 iconfont.cn 下载。

**下载**：登录 → 素材库 → 选图标加购物车 → 添加至项目 → 下载至本地

**使用三步**

```html
<link rel="stylesheet" href="./iconfont/iconfont.css">
<span class="iconfont icon-fanhui"></span>
```

- `iconfont.css` 内部就是 `@font-face`，声明 `font-family: "iconfont"`
- 两个类名缺一不可：`iconfont` 给字体族与基础样式，`icon-xxx` 给具体图标编码
- 优点：可改尺寸颜色、体积小、兼容性好
- 局限：只适合简单、单色的小图标，多色复杂图标仍用图片或 SVG
- 三种官方用法：Unicode（`&#xe61e;`）/ Font-class（项目常用）/ Symbol（支持多色）
- ▲ 只写 `icon-xxx` 显示空白，只写 `iconfont` 显示方块
- ▲ 别只拷 `.ttf`，整个 `iconfont` 目录一起拷

## 项目结构与命名

```text
project/
|-- images/     固定素材（logo、装饰图）
|-- uploads/    非固定素材（商品图、用户上传）
|-- iconfont/   字体图标
|-- css/
|   |-- base.css     重置 + 全局字体
|   |-- common.css   公共模块（头、尾）
|   `-- index.css    当前页面样式
`-- index.html
```

- `images` 与 `uploads` 的区分标准：**这张图会不会换**
- CSS 三层引入顺序：`base` → `common` → `index`，**后引入覆盖前面**
- 命名规范：全小写、多词用 `-`、见名知意（`news-hd` / `course-bd`）
- 模块常用缩写：`.hd` 模块头部 · `.bd` 模块内容 · `.more` 更多 · `.active` 选中态
- ▲ 目录名和文件名统一小写，Linux 服务器区分大小写，本地正常上线 404
- ▲ 兜不住的时候先查引入顺序，`index.css` 写在 `base.css` 前面会被覆盖

## SEO · favicon · Emmet

**SEO 三标签**（都写在 `head`）

```html
<title>学成在线 - 前端开发工程师培训</title>
<meta name="description" content="网页描述，显示在搜索结果摘要里">
<meta name="keywords" content="前端培训,HTML,CSS">
```

- `title` 权重最高，全站唯一且与内容相关
- 提升 SEO：静态 `.html` 后缀、**标签语义化**、合理标题层级
- ▲ 关键词堆砌会被判作弊降权

**favicon**

```html
<link rel="shortcut icon" href="favicon.ico" type="image/x-icon">
```

- 文件名固定 `favicon.ico`，放**网站根目录**
- 放根目录时浏览器会自动请求 `/favicon.ico`，不写 link 也能显示
- ▲ 页面在子目录时，`href="./favicon.ico"` 会 404，应写 `/favicon.ico`

**Emmet**（输入缩写按 Tab）

| 想生成 | 输入 |
| --- | --- |
| 标准骨架 | `!` |
| 带类 / id 的 div | `div.box` / `div#box` |
| 兄弟 / 父子 | `div+p` / `div>p` |
| 三个相同标签 | `span*3` |
| 带内容 | `div{内容}` |
| 宽度 / margin（CSS） | `w100` / `m0-auto` |
