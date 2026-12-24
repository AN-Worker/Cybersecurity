# 第 5 周｜读懂 HTTP 安全响应头

从一份响应头检查结果中，能确认哪些风险？哪些还需要验证？

**本周成果**　响应头评审初稿

## 学习材料

- [项目 README 的 Sample Output](https://github.com/CarterPerez-dev/Cybersecurity-Projects/tree/main/PROJECTS/foundations/http-headers-scanner#sample-output)
- [概念篇 §3–7](https://github.com/CarterPerez-dev/Cybersecurity-Projects/blob/main/PROJECTS/foundations/http-headers-scanner/learn/01-CONCEPTS.md)
- [架构篇](https://github.com/CarterPerez-dev/Cybersecurity-Projects/blob/main/PROJECTS/foundations/http-headers-scanner/learn/02-ARCHITECTURE.md)

全周只读示例输出和代码。

## 每日任务

- [ ] **D1 · 读表**　逐行翻译示例的 header、status、severity、note，圈出缺失项。
  - **闭卷复盘**　状态和严重度表达的是同一件事吗？

- [ ] **D2 · HSTS 与 CSP**　分别写下浏览器如何处理传输和资源加载限制，配一个留言板例子。
  - **闭卷复盘**　哪项措施与强制 HTTPS 有关？

- [ ] **D3 · 页面嵌入与类型**　比较 X-Frame-Options、CSP frame-ancestors、X-Content-Type-Options 的作用。
  - **闭卷复盘**　哪两项涉及页面嵌入？

- [ ] **D4 · 隐私与功能**　用外链和摄像头两个场景解释 Referrer-Policy 与 Permissions-Policy。
  - **闭卷复盘**　某项缺失时还要了解什么业务背景？

- [ ] **D5 · 评分局限**　对照概念篇 §4–5 和架构图，找出两项工具未验证的内容。
  - **闭卷复盘**　高分能否证明留言板权限正确？

- [ ] **D6 · 评审初稿**　从示例中选三项，写明观察、潜在影响、证据不足之处和复核办法。
  - **闭卷复盘**　哪一项最值得先复核，为什么？

---

[← 第 4 周](../week04/) · [学习计划](../README.md) · [每日笔记模板](../README.md#每日笔记模板) · [第 6 周 →](../week06/)
