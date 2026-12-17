# UI 组件库（v19，吸收自 gzh-design-v2 摸鱼绿主题，适配周配色日历）

> 来源：gzh-design-v2（公众号排版引擎）组件库精华，全部改为**颜色变量式**写法，跟随周配色日历当日主色，不硬编码绿色。
> 配色变量对照：`{{主色}}`、`{{主色浅变体}}`、`{{主色极浅变体}}`、`{{主色深一档}}`、`{{深字色}}`、`{{深一档字色}}`、`{{辅助字色}}`、`{{辅助灰}}`、`{{浅边}}`（主色浅变体或中性 #E5E7EB）。

## 题材配色矩阵（v19.7：全系莫兰迪低饱和配色）

> v19.7 变更（2026-12-17，用户指令）：整体配色从高饱和色板切换为**莫兰迪低饱和灰调**——所有色板降低饱和度、提高灰度，保留七题材路由与疲劳闸机制不变。周配色日历基准统一为「莫兰迪扁平」，题材命中矩阵时用对应莫兰迪色板覆盖。

| 题材 | 色板名 | {{主色}} | {{主色浅变体}} | {{主色极浅变体}} | {{深字色}} | {{下划线色}} |
|---|---|---|---|---|---|---|
| 安全/隐私/漏洞 | 莫兰迪雾蓝 | `#5f7a99` | `#c3cedb` | `#eef2f5` | `#262c33` | `#9db0c2` |
| 开源/工具/效率 | 莫兰迪灰豆绿 | `#7d9585` | `#cddad1` | `#f0f4f1` | `#222a25` | `#aec4b5` |
| 实测/评测/上手清单 | 莫兰迪陶土 | `#a97e64` | `#ded0c5` | `#f7f2ed` | `#2c2620` | `#c9ab97` |
| 行业格局/深度分析 | 莫兰迪暖石灰 | `#8b8885` | `#d8d6d3` | `#f6f5f3` | `#262524` | `#bab6b2` |
| 观点/文创/叙事 | 莫兰迪灰青 | `#6e9291` | `#ccdcdc` | `#eff4f4` | `#1f2b2b` | `#a5bfbe` |
| 商业/增长/变现 | 莫兰迪驼金 | `#9d8c6b` | `#dbd3c1` | `#f5f2ea` | `#28241c` | `#c2b497` |
| 生活/健康/教育 | 莫兰迪干玫瑰 | `#b07f8e` | `#e2cdd3` | `#f9f1f3` | `#2c2126` | `#cfa7b2` |

{{辅助灰}} 一律取 {{主色浅变体}} 与中性灰 `#a1a1aa` 之间的低饱和值（如雾蓝日用 `#99a3af`、陶土日用 `#a49a90`）；{{主色深一档}} = {{主色极浅变体}} 与 {{主色浅变体}} 之间再深一档（如雾蓝 `#d5dde6`）。莫兰迪色板饱和度低，下划线/强调色与正文的对比靠**字重 600 + 2px 实线**保证，不靠色差；金句框、数据卡数字等主色大字因灰调偏轻，字重一律 800 不减。

## 微信兼容铁律（必须遵守，违反即打回）

- ❌ 禁 `<style>/<script>`、class/id、`position:absolute/fixed`、`float`、`@media`、`display:grid`
- ✅ 允许内联 `display:flex`（有限）、`linear-gradient`、`border-radius`、`box-shadow`（gzh-design-v2 实测微信可用）
- **装饰性空元素**（圆点、渐变线、竖线、时间线）内部必须放 `<span leaf=""><br></span>` 占位，否则微信剥样式
- **不要把 `font-size`/`border-bottom` 打在 `<strong>` 上**；同一个 `<p>` 里不混多个字号，需要就拆成多个 `<p>`
- 高亮样式统一挂外层 `<span>`；正文关键词条用 `border-bottom` 下划线（不用 text-decoration），样式统一为 `border-bottom:2px solid {{下划线色}};font-weight:600;`
- 所有正文 `<span leaf="">` 包裹文字——**包括没有加任何样式的正文段落**（校验脚本会逐文字节点检查，漏包 = WARNING）
- **中文引号用「」或全角""，禁半角 `"..."`；中文后禁半角 `,;!?`**（校验脚本会查）

## 使用配方（按稿型选，点缀组件 ≤3 种）

| 稿型 | 必用 | 点缀 |
|---|---|---|
| 事件复盘/深度分析 | 封面 + 目录 + 章节四件套 + 关键句卡 | 数据卡、金句框、三连区 |
| 有硬数字的实测/调查 | 封面 + 目录 + 章节四件套 + **数据卡** | 流程卡、警告框、三连区 |
| 上手清单/行动指南 | 封面 + 目录 + 章节四件套 + **编号清单** | 提示块、金句框、三连区 |

**三连区（组件 11）每篇必放**，放参考资料之前、收尾金句之后。

---

## 组件 1 全局容器

```html
<section style="max-width:677px;margin:0 auto;background:#ffffff;font-family:-apple-system-font,BlinkMacSystemFont,'Helvetica Neue','PingFang SC','Hiragino Sans GB','Microsoft YaHei',Arial,sans-serif;color:#3f3f46;line-height:1.75;letter-spacing:0.5px;overflow-x:hidden;">
  <!-- 所有组件放这里 -->
</section>
```

## 组件 2 杂志封面卡（升级版首屏导语卡）

六元素沿用 v18（系列标签+期数 / 大标题两行 / 钩子 / 概况 / 信息条 / 标签 chips），新增：**划线旧认知行 + 渐变装饰条 + 渐变品牌底条**。

```html
<section style="margin:0 0 28px;background:#ffffff;border:1.5px solid {{主色浅变体}};border-radius:20px;overflow:hidden;box-shadow:0 4px 20px rgba(0,0,0,0.06);">
  <section style="padding:28px 24px 24px;">
    <section style="display:flex;align-items:center;gap:8px;margin-bottom:22px;">
      <span style="width:6px;height:6px;background:{{主色}};border-radius:50%;"><span leaf=""><br></span></span>
      <span style="font-size:11px;font-weight:700;letter-spacing:3px;color:{{主色}};"><span leaf="">AI 资讯日报</span></span>
      <section style="flex:1;height:1px;overflow:hidden;background:linear-gradient(to right,{{主色浅变体}},transparent);"><span leaf=""><br></span></section>
      <span style="font-size:10px;font-weight:700;color:{{辅助灰}};"><span leaf="">{{日期}}</span></span>
    </section>
    <p style="font-size:14px;color:{{辅助灰}};margin:0 0 8px;text-decoration:line-through;letter-spacing:0.5px;"><span leaf="">{{划线旧认知，如：勾了零保留就安全？}}</span></p>
    <p style="font-size:24px;font-weight:800;color:{{深字色}};margin:0;line-height:1.4;"><span leaf="">{{标题第一行}}</span></p>
    <p style="font-size:24px;font-weight:800;color:{{主色}};margin:0 0 14px;line-height:1.4;"><span leaf="">{{标题第二行（可含最想让人记住的短语，整行主色）}}</span></p>
    <section style="width:48px;height:3px;background:linear-gradient(to right,{{主色}},{{主色浅变体}});border-radius:2px;margin-bottom:12px;"><span leaf=""><br></span></section>
    <p style="font-size:13px;color:{{辅助字色}};margin:0;line-height:1.7;"><span leaf="">{{一句话钩子 ≤30 字}}</span></p>
    <p style="font-size:12px;color:{{辅助灰}};margin:8px 0 0;line-height:1.7;"><span leaf="">全文 {{N}} 部分：{{部分名、部分名、部分名}}。</span></p>
  </section>
  <section style="background:linear-gradient(135deg,{{主色}},{{主色浅变体}});padding:12px 24px;display:flex;align-items:center;justify-content:space-between;">
    <p style="font-size:12px;color:rgba(255,255,255,0.95);margin:0;font-weight:700;letter-spacing:0.5px;"><span leaf="">第 {{NNN}} 期&nbsp;｜&nbsp;约 {{X}} 分钟&nbsp;｜&nbsp;{{N}} 字</span></p>
    <section style="display:flex;gap:4px;">
      <span style="background:rgba(255,255,255,0.22);padding:2px 8px;border-radius:3px;font-size:10px;color:#fff;font-weight:700;"><span leaf="">{{标签一}}</span></span>
      <span style="background:rgba(255,255,255,0.22);padding:2px 8px;border-radius:3px;font-size:10px;color:#fff;font-weight:700;"><span leaf="">{{标签二}}</span></span>
    </section>
  </section>
</section>
```

## 组件 3 横滑目录 toc-scroll（2+ 章节必放，紧跟封面之下）

第一个卡用主色渐变高亮，最后一个固定「写在最后 / PART ///」。

```html
<section style="margin:0 0 28px;">
  <section style="display:flex;align-items:center;justify-content:space-between;margin-bottom:10px;">
    <p style="font-size:10px;color:{{辅助灰}};margin:0;letter-spacing:2px;font-weight:700;"><span leaf="">📦 {{N}} PARTS + CONCLUSION</span></p>
    <p style="font-size:10px;color:{{辅助灰}};margin:0;"><span leaf="">👉 滑动查看</span></p>
  </section>
  <section style="overflow-x:auto;-webkit-overflow-scrolling:touch;white-space:nowrap;padding-bottom:8px;">
    <section style="display:inline-block;white-space:normal;vertical-align:top;width:110px;background:linear-gradient(135deg,{{主色}},{{主色浅变体}});border-radius:12px;padding:12px;margin-right:8px;">
      <p style="font-size:9px;font-weight:700;color:rgba(255,255,255,0.8);letter-spacing:1px;margin:0 0 5px;"><span leaf="">PART 01</span></p>
      <p style="font-size:13px;font-weight:800;color:#fff;margin:0 0 3px;"><span leaf="">{{章节名}}</span></p>
      <p style="font-size:10px;color:rgba(255,255,255,0.85);margin:0;"><span leaf="">{{英文副题}}</span></p>
    </section>
    <section style="display:inline-block;white-space:normal;vertical-align:top;width:110px;background:#fff;border:1px solid {{浅边}};border-radius:12px;padding:12px;margin-right:8px;box-shadow:0 2px 6px rgba(0,0,0,0.04);">
      <p style="font-size:9px;font-weight:700;color:{{辅助灰}};letter-spacing:1px;margin:0 0 5px;"><span leaf="">PART 02</span></p>
      <p style="font-size:13px;font-weight:800;color:{{深字色}};margin:0 0 3px;"><span leaf="">{{章节名}}</span></p>
      <p style="font-size:10px;color:{{辅助灰}};margin:0;"><span leaf="">{{英文副题}}</span></p>
    </section>
    <!-- 后续章节同上白卡；最后一张：PART ///  写在最后 -->
  </section>
</section>
```

## 组件 4 章节标题（v17 四件套的卡片化升级）

第一个章节 `margin-top:8px`，后续 `margin-top:40px`。

```html
<section style="display:flex;align-items:center;gap:14px;margin:40px 0 20px;">
  <section style="text-align:center;flex-shrink:0;">
    <p style="margin:0;font-size:30px;font-weight:800;color:{{主色}};line-height:1;letter-spacing:-2px;"><span leaf="">01</span></p>
    <p style="margin:0;font-size:8px;font-weight:700;color:{{辅助灰}};letter-spacing:2px;"><span leaf="">PART</span></p>
  </section>
  <span style="width:1px;height:38px;background:{{浅边}};flex-shrink:0;"><span leaf=""><br></span></span>
  <section>
    <p style="margin:0 0 2px;font-size:18px;font-weight:800;color:{{深字色}};letter-spacing:0.3px;"><span leaf="">{{中文标题}}</span></p>
    <p style="margin:0;font-size:10px;font-weight:700;color:{{辅助灰}};letter-spacing:2.5px;"><span leaf="">{{ENGLISH SUBTITLE}}</span></p>
  </section>
</section>
```

末章变体：大数字 `∞`、PART 行文字 `LAST`。

## 组件 5 数据卡（KEY NUMBERS，硬数字必用，替代旧「一行文字拼数据卡」）

3 个数字用横排一行；4 个数字用 2×2（每个卡 `width:48%` + 外层 `flex-wrap:wrap`）。

```html
<section style="margin:0 0 24px;background:#fafafa;border:1px solid {{浅边}};border-radius:14px;padding:16px 14px;">
  <p style="margin:0 0 12px;font-size:11px;font-weight:700;letter-spacing:2px;color:{{主色}};"><span leaf="">📊 KEY NUMBERS</span></p>
  <section style="display:flex;flex-wrap:wrap;gap:8px;">
    <section style="flex:1;min-width:45%;background:#ffffff;border:1px solid {{浅边}};border-radius:10px;padding:14px 10px;text-align:center;">
      <p style="margin:0 0 4px;font-size:20px;font-weight:800;color:{{主色}};letter-spacing:-1px;"><span leaf="">{{数字，如 200万+}}</span></p>
      <p style="margin:0;font-size:11px;color:{{辅助灰}};line-height:1.5;"><span leaf="">{{数字含义，一行}}</span></p>
    </section>
    <section style="flex:1;min-width:45%;background:#ffffff;border:1px solid {{浅边}};border-radius:10px;padding:14px 10px;text-align:center;">
      <p style="margin:0 0 4px;font-size:20px;font-weight:800;color:{{主色}};letter-spacing:-1px;"><span leaf="">{{数字2}}</span></p>
      <p style="margin:0;font-size:11px;color:{{辅助灰}};line-height:1.5;"><span leaf="">{{含义2}}</span></p>
    </section>
  </section>
</section>
```

## 组件 6 金句框（一级记忆点，居中卡片版）

内容规则不变（=收尾金句本体、10-20 字）。放在「写在最后」末尾或独立位置。

```html
<section style="background:#ffffff;border:1px dashed {{主色浅变体}};border-radius:10px;padding:16px 16px;margin:0 0 24px;text-align:center;">
  <p style="margin:0;line-height:1.6;">
    <span style="font-size:16px;color:{{主色}};font-weight:700;border-bottom:3px solid {{主色浅变体}};padding-bottom:2px;"><span leaf="">{{收尾金句本体}}</span></span>
  </p>
</section>
```

## 组件 7 关键句卡（章节内一句话影响，替代旧左竖条纯文本）

```html
<section style="margin:0 0 24px;background:{{主色极浅变体}};border-left:4px solid {{主色}};border-radius:0 10px 10px 0;padding:14px 18px;">
  <p style="font-size:15px;font-weight:700;color:{{深一档字色}};margin:0;line-height:1.8;"><span leaf="">{{一句话说清对读者的影响}}</span></p>
</section>
```

## 组件 8 编号清单（行动清单专用）

```html
<section style="margin:0 0 24px;">
  <section style="display:flex;align-items:flex-start;gap:10px;margin-bottom:14px;">
    <span style="display:inline-flex;align-items:center;justify-content:center;width:24px;height:24px;background:{{主色}};color:#fff;font-size:12px;font-weight:700;border-radius:50%;flex-shrink:0;margin-top:2px;"><span leaf="">1</span></span>
    <p style="font-size:15px;color:#3f3f46;margin:0;line-height:1.9;flex:1;text-align:justify;"><span leaf="">{{建议：动词开头 + 为什么，可嵌下划线 span}}</span></p>
  </section>
  <!-- 2、3 同构 -->
</section>
```

## 组件 9 提示块

**踩坑/警告**（黄）：

```html
<section style="background:#fffbf2;border:1px solid #fde68a;border-radius:12px;padding:12px 16px;margin-bottom:20px;">
  <p style="font-size:13px;color:#92400e;margin:0;font-weight:700;line-height:1.7;"><span leaf="">⚠ {{警告内容}}</span></p>
</section>
```

**补充信息**（主色浅底）：

```html
<section style="background:{{主色极浅变体}};border:1px solid {{主色浅变体}};border-radius:12px;padding:12px 16px;margin-bottom:20px;">
  <p style="font-size:13px;color:{{深一档字色}};margin:0;line-height:1.7;text-align:justify;"><span leaf="">✦ {{补充信息}}</span></p>
</section>
```

## 组件 10 流程卡（三步横排，适合机制/路径类）

```html
<section style="background:#fafafa;padding:16px;border-radius:12px;border:1px solid {{浅边}};margin-bottom:24px;">
  <section style="display:flex;align-items:stretch;justify-content:center;gap:6px;">
    <section style="flex:1;text-align:center;padding:10px 8px;background:linear-gradient(135deg,{{主色}},{{主色浅变体}});border-radius:8px;">
      <p style="font-size:13px;font-weight:800;color:#fff;margin:0 0 3px;"><span leaf="">{{步骤1}}</span></p>
      <p style="font-size:10px;color:rgba(255,255,255,0.85);margin:0;line-height:1.5;"><span leaf="">{{描述}}</span></p>
    </section>
    <section style="display:flex;align-items:center;color:{{辅助灰}};font-size:14px;padding:0 4px;"><span leaf="">→</span></section>
    <section style="flex:1;text-align:center;padding:10px 8px;background:#fff;border:1px solid {{浅边}};border-radius:8px;">
      <p style="font-size:13px;font-weight:800;color:{{深字色}};margin:0 0 3px;"><span leaf="">{{步骤2}}</span></p>
      <p style="font-size:10px;color:{{辅助灰}};margin:0;line-height:1.5;"><span leaf="">{{描述}}</span></p>
    </section>
    <section style="display:flex;align-items:center;color:{{辅助灰}};font-size:14px;padding:0 4px;"><span leaf="">→</span></section>
    <section style="flex:1;text-align:center;padding:10px 8px;background:#fff;border:1px solid {{主色浅变体}};border-radius:8px;">
      <p style="font-size:13px;font-weight:800;color:{{主色}};margin:0 0 3px;"><span leaf="">{{步骤3}}</span></p>
      <p style="font-size:10px;color:{{辅助灰}};margin:0;line-height:1.5;"><span leaf="">{{描述}}</span></p>
    </section>
  </section>
</section>
```

## 组件 11 三连互动区（每篇必放，参考资料之前）

图标一律 emoji 纯文本（公众号网页版粘贴会剥 <svg> 标签，v19.4 起禁用 SVG 图标）。

```html
<section style="background:#fafafa;border:1px solid {{浅边}};border-radius:16px;padding:28px 20px;text-align:center;margin:32px 0 24px;">
  <p style="font-size:13px;font-weight:700;color:{{深字色}};margin:0 0 18px;line-height:1.6;"><span leaf="">既然看到这里了，如果觉得有用，随手点个赞、在看、转发三连吧。</span></p>
  <section style="display:flex;justify-content:center;gap:24px;margin-bottom:14px;">
    <section style="text-align:center;">
      <section style="width:40px;height:40px;display:flex;align-items:center;justify-content:center;margin:0 auto 6px;background:#fff;border-radius:12px;box-shadow:0 2px 4px rgba(0,0,0,0.05);border:1px solid {{浅边}};"><span leaf="" style="font-size:20px;line-height:1;">👍</span></section>
      <span style="font-size:10px;font-weight:600;color:#3f3f46;"><span leaf="">点赞</span></span>
    </section>
    <section style="text-align:center;">
      <section style="width:40px;height:40px;display:flex;align-items:center;justify-content:center;margin:0 auto 6px;background:#fff;border-radius:12px;box-shadow:0 2px 4px rgba(0,0,0,0.05);border:1px solid {{浅边}};"><span leaf="" style="font-size:20px;line-height:1;">👀</span></section>
      <span style="font-size:10px;font-weight:600;color:#3f3f46;"><span leaf="">在看</span></span>
    </section>
    <section style="text-align:center;">
      <section style="width:40px;height:40px;display:flex;align-items:center;justify-content:center;margin:0 auto 6px;background:{{主色极浅变体}};border-radius:12px;box-shadow:0 2px 4px rgba(0,0,0,0.05);border:1px solid {{主色浅变体}};"><span leaf="" style="font-size:20px;line-height:1;">✈️</span></section>
      <span style="font-size:10px;font-weight:600;color:{{主色}};"><span leaf="">转发</span></span>
    </section>
  </section>
  <p style="font-size:10px;color:{{辅助灰}};letter-spacing:1px;margin:0;"><span leaf="">THANKS FOR READING</span></p>
</section>
```

## 组件 12 参考资料（浅卡版）

```html
<section style="background:#fafafa;border:1px solid {{浅边}};border-radius:12px;padding:14px 16px;margin:0 0 24px;">
  <p style="margin:0 0 8px;font-size:12px;font-weight:700;letter-spacing:1px;color:{{辅助字色}};"><span leaf="">REFERENCES ｜ 参考资料（网址为纯文本，可复制到浏览器打开）</span></p>
  <p style="margin:0 0 4px;font-size:12px;line-height:1.7;color:{{辅助灰}};word-break:break-all;"><span leaf="">[1] {{来源名}}：{{URL}}</span></p>
</section>
```

## 组件 13 图标点缀（v19.4：emoji 方案，可选）

⚠️ v19.4 变更（2026-12-10 实测）：公众号网页版「浏览器打开 HTML → 复制 → 粘贴」会**剥掉全部 <svg> 标签**，v19.3 的内联 SVG 图标方案（Lucide/Phosphor）全部丢失，**禁用**。图标一律用 emoji 纯文本字符（文本节点粘贴 100% 保留）。

- 占位符语法不变：`[[LICON:名:尺寸]]`，产出后跑 `python scripts/inline_icon.py <article.html>`，脚本（v3）会把占位符展开为对应 emoji（映射表见脚本内 EMOJI_MAP， newspaper→📰、chart-column→📊、thumbs-up→👍、eye→👀、share-2→✈️ 等）
- emoji 本身彩色，`color` 属性对 emoji 无效，颜色参数被忽略（不再依赖 currentColor 联动）
- `assets/icons-lucide/`、`assets/icons-duotone/` SVG 源文件保留仅作参考，不得再内联进正文

**每篇 2-4 处，宁少勿多**，只用在：KEY NUMBERS 数据卡标题（📊）、警告框/信息块引导符（⚠️ 💡）、封面品牌底条期数旁（📰）、三连区（引导语旁 ✨ + 点赞 👍 / 在看 👀 / 转发 ✈️ 三枚 20px）；章节标题、正文、金句框禁止加图标。

内联效果示例：

```html
<p style="margin:0 0 12px;font-size:11px;font-weight:700;letter-spacing:2px;color:{{主色}};">
  <span leaf="" style="font-size:15px;line-height:1;">📊</span>
  <span leaf="">KEY NUMBERS</span>
</p>
```

## 骨架顺序（铁律）

封面（组件2）→ 横滑目录（组件3）→ 导语钩子段 → PART 章节们（组件4 + 正文 + 组件5-10 按需）→ 写在最后（组件4 末章变体 + 观点段）→ 收尾金句框（组件6）→ 三连区（组件11）→ 参考资料（组件12）。目录必须紧跟封面，三连区必须在参考资料之前。
