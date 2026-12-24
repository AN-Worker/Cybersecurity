# 第 7 周｜完整性与安全存储

如果只能优先改进留言板的三个地方，你会选哪三个？依据是什么？

**本周成果**　作品二 · Web 安全评审笔记

## 学习材料

- [Hash Identifier 概念篇](https://github.com/CarterPerez-dev/Cybersecurity-Projects/blob/main/PROJECTS/foundations/hash-identifier/learn/01-CONCEPTS.md)
- [Password Manager 概念篇 §12 威胁模型](https://github.com/CarterPerez-dev/Cybersecurity-Projects/blob/main/PROJECTS/foundations/password-manager/learn/01-CONCEPTS.md)
- [架构篇](https://github.com/CarterPerez-dev/Cybersecurity-Projects/blob/main/PROJECTS/foundations/password-manager/learn/02-ARCHITECTURE.md)
- [第 4 周设计评审](../week04/)
- [第 5 周响应头评审](../week05/)
- [第 6 周测试设计](../week06/)

## 每日任务

- [ ] **D1 · 概念辨析**　给文本编码、文件摘要、加密备份各写一个用途及恢复原文的条件。
  - **闭卷复盘**　哪种操作只改变表示形式？

- [ ] **D2 · 文件校验**　用 Python 的 `hashlib` 模块 计算自建文本的 SHA-256，修改一个字后重新比较。
  - **闭卷复盘**　预期摘要应该从哪里获得？

- [ ] **D3 · 完整性判断**　假设文件与校验值来自同一不可信来源，列出仍需验证的内容。
  - **闭卷复盘**　摘要一致能否证明发布者身份？

- [ ] **D4 · 密码管理器**　阅读项目威胁模型，列出保护的资产、依赖的假设和两项局限。
  - **闭卷复盘**　设备已受控制时有哪些风险？

- [ ] **D5 · 存储设计**　根据架构篇画出虚构记录从输入到落盘的流程，标出敏感数据出现的位置。
  - **闭卷复盘**　哪些信息绝不能写进调试日志？

- [ ] **D6 · 作品二**　合并第 4–7 周笔记，给留言板提出三项优先改进，附证据、验证方法和剩余风险。
  - **闭卷复盘**　哪些结论来自示例，哪些只是设计假设？

---

[← 第 6 周](../week06/) · [学习计划](../README.md) · [每日笔记模板](../README.md#每日笔记模板) · [第 8 周 →](../week08/)
