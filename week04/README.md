# 第 4 周｜Web 应用的数据边界

一条留言从提交到显示，在哪些环节需要检查权限、处理输入或编码输出？

**本周成果**　留言板设计评审

## 学习材料

- [OWASP SQL 注入防护](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [OWASP XSS 防护](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- [Python sqlite3](https://docs.python.org/zh-cn/3/library/sqlite3.html)

本周用一个虚构的留言板练习。

## 每日任务

- [ ] **D1 · 数据流**　画出留言从浏览器到服务器、数据库再到页面的过程，圈出信任边界。
  - **闭卷复盘**　哪些字段来自用户？

- [ ] **D2 · SQL 注入原理**　阅读参数化查询小节，用内存数据库和占位符保存两条普通留言。
  - **闭卷复盘**　参数绑定如何区分指令和数据？

- [ ] **D3 · 数据正确性**　用带撇号的姓名、中文和空字符串测试读写，比较预期结果。
  - **闭卷复盘**　格式校验与参数绑定各解决什么问题？

- [ ] **D4 · XSS 原理**　比较留言显示在正文与链接属性中的差异，写下各自的处理办法。
  - **闭卷复盘**　为什么需要知道输出位置？

- [ ] **D5 · 访问控制**　制作作者、访客、管理员对读写删操作的权限矩阵，标明假设。
  - **闭卷复盘**　隐藏按钮能否代替服务端检查？

- [ ] **D6 · 设计评审**　选三项风险，每项写出数据入口、防护措施和无害的验证用例。
  - **闭卷复盘**　哪种问题无法靠参数化查询解决？

---

[← 第 3 周](../week03/) · [学习计划](../README.md) · [每日笔记模板](../README.md#每日笔记模板) · [第 5 周 →](../week05/)
