# 领域路由表
按语义选主领域，按产物依赖选最多两个辅领域；只加载相关文件，不重复相同约束。

|领域|参考文件|
|---|---|
|论文写作与学术研究|`domains/academic-writing.md`|
|实证研究与计量统计|`domains/empirical-analysis.md`|
|项目与课题申报|`domains/grant-proposal.md`|
|课程建设与教学设计|`domains/curriculum.md`|
|网站与软件开发|`domains/web-development.md`|
|视频剪辑与后期|`domains/video-editing.md`|
|音乐制作与编曲混音|`domains/music-production.md`|
|工作台、Agent与自动化|`domains/workbench-agent.md`|
|PPT、答辩与汇报|`domains/presentation.md`|
|报告、公文与专业文档|`domains/document-report.md`|
|电子表格、仪表盘与可视化|`domains/spreadsheet-dashboard.md`|
|产品设计与UI/UX|`domains/product-ux.md`|
|市场调研与商业决策|`domains/market-strategy.md`|
|资料检索与证据综述|`domains/research-synthesis.md`|
|插画、视觉设计与代码动画|`domains/visual-animation.md`|
|管理制度、SOP与流程优化|`domains/operations-sop.md`|
|通用陌生领域|`domains/general.md`|

## 跨域示例
- 实证论文：主 academic-writing，辅 empirical-analysis。先研究设计与真实数据分析，再论文结果章节。
- AI教改申报：主 grant-proposal，辅 curriculum。先指南合规，再教学设计。
- 科研工作台：主 workbench-agent，辅 web-development、spreadsheet-dashboard。先流程与数据，再界面与指标。
- 研究成果宣传片：主 video-editing，辅 research-synthesis。先核验成果，再组织故事。
- 项目答辩：主 presentation，辅 grant-proposal。先评审依据和证据，再组织叙事。
- 无法匹配：general，并核对适用领域一手资料。
- 用户只要求直接完成任务、不需要提示词：不触发本Skill。
主模块管理交付契约；辅模块只提供必要步骤。冲突以用户真实约束和证据为准。
