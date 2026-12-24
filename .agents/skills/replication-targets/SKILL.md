---
name: replication-targets
description: 用户想复现已发表论文的主要结果或某张表某一列、预先锁定复现目标和容差、对照论文值检查偏差时使用。单纯文献摘要、原创政策评估、画分布图或普通代码重跑不适用。
---

# 论文主表复现

依据第 4 课复现路线。教材在本技能目录的 `../../../lesson04/lab4_starter/`。以练习项目为工作目录，将命令中的 `<lab4>` 替换为从项目到教材目录的相对路径。若只请求某个阶段，核实已有输入并在该阶段结束时停下。

## 读论文，确定要复现的结果

1. 定位用户指定的论文及版本，PDF 留在本地 `papers/`，不提交。缺少原文或目标列有歧义时请用户提供或选择。按 `paper_reading_template.md` 写 `reports/paper_notes.md`，涵盖研究问题、制度背景、样本及逐步筛选、识别变异、主要结果和可复现性。记录表号、列号、结果变量、系数、标准误或 t 值、聚类层级和样本量。查过原文仍缺失的写“论文未说明”，未读到的标为待核对。
2. 选定主表和列，按 `replication_targets_template.md` 写 `reports/replication_targets.md`。写明模型、控制变量、筛选条件、标准误、已知版本或定义差异，以及每个目标的容差依据。
3. 按 `targets_template.csv` 新建或核对 `reports/targets.csv`，列为 `target,source,paper_value,tolerance,tol_type,our_value,note`。去掉模板示例，逐项填实际出处、论文值和建议容差，首次锁定前 `our_value` 全部留空。系数及标准误可按报告精度建议绝对差 `abs`，样本量可用相对差 `rel`（0.01 表示 1%）。论文值为零时优先考虑绝对差。原文不显著等特殊标准单列说明。

## 回归前锁定

先让用户确认目标和容差。未确认、目标为空、已看到结果但没有事前锁定记录时，暂停并说明原因。已有 `reports/targets.lock` 时保留并检查原目标，禁止为消除差异直接覆盖锁。首次确认后在任何回归之前运行以下命令，并检查锁文件已生成。

```sh
python "<lab4>/compare_targets.py" lock reports/targets.csv
```

锁覆盖前五列及行序，不覆盖 `our_value` 和 `note`。若需修订，保留旧版和结果，写明原因及是否已看过结果，等用户确认后再另存并重新锁定。事后修订要在报告中披露。

## 复现和解释偏差

1. 用 `scripts/` 脚本逐项按原文执行，记录每一步样本量。样本量明显偏离时停下，列出各步筛选前后人数和最早出现差异的环节。不要暗改模型、删行或放宽容差。
2. 从脚本产出回填 `our_value`，不可得的留空。若已有带人工说明的报告，重跑前保留说明，脚本会重写报告。执行以下命令。

   ```sh
   python "<lab4>/compare_targets.py" compare reports/targets.csv
   ```

3. 缺锁或校验失败时报告问题并暂停。成功后核对 `reports/replication_comparison.md` 各项 PASS、FAIL、NOTE 和总体 PASS、PARTIAL 或 FAIL。命令正常退出也可能有偏差。
4. 在“偏差说明”逐项解释 FAIL 和 NOTE，给出论文页码、代码或筛选日志等依据。无法证实的原因写待查。脚本按数值、方向和容差判断，不检验显著性。另行报告事先约定的显著性判断，保留脚本原判。
5. 按 `lab4_verify_checklist.md` 核对复现和数据部分，报告目标、锁、脚本、对比报告的位置、未完成项和结论边界。
