# Did the quantized model improve?

[中文](#量化后准确率提高了吗) · [Input CSV](../examples/quantization.csv) · [Regression tests](../tests/test_quantization.py)

The quantized model answers **one more question correctly**. Its **average task accuracy falls**. Both results come from the same eight synthetic questions.

| Task | Questions | Reference | Quantized | Change in accuracy |
| --- | ---: | ---: | ---: | ---: |
| A | 6 | 3/6 | 5/6 | +33.33 pp |
| B | 2 | 2/2 | 1/2 | −50.00 pp |
| **Equal question weights** | **8** | **62.50%** | **75.00%** | **+12.50 pp** |
| **Equal task weights** | **2 tasks** | **75.00%** | **66.67%** | **−8.33 pp** |

### Reproduce both results

Run from the repository root with Python 3.10 or newer. No installation, GPU, or downloads are needed after cloning.

```bash
python -m paired_eval examples/quantization.csv --baseline reference --candidate quantized --seed 7 --format markdown
python -m paired_eval examples/quantization.csv --baseline reference --candidate quantized --seed 7 --format markdown --cluster
```

The CSV has one row per question and model. A correct answer scores 1. The two models share question IDs and task labels. The CLI reports differences on the 0–1 scale. Multiply by 100 to get percentage points (pp).

* **Question weighting** asks how often the model succeeds on this mix of questions. A contributes six of eight questions. The change is `(2 − 1) / 8 = 0.125`.
* **Task weighting** asks how the model performs on an equally weighted menu of tasks. The change is `(2/6 − 1/2) / 2 ≈ −0.08333`. With `--cluster`, the CLI averages scores within each task before comparing the two task means.

### Before evaluating a real model

Choose the target mix before looking at scores. Keep prompts, question IDs, scoring, and decoding settings aligned. Report the task breakdown alongside the aggregate. Include missing or failed generations in a predefined scoring policy. The CLI rejects incomplete pairs.

This fixture demonstrates arithmetic only. Two task clusters cannot support a reliable estimate of uncertainty across tasks. Treating related questions as independent also changes the assumptions of the interval and test. For crossed tasks and repeated seeds, see [methods and limitations](METHODS.md) before deciding how to resample.

---

## 量化后准确率提高了吗

同一批八道合成题，量化模型多答对了一道。若各任务等权，平均准确率却下降了 **8.33 个百分点**。

| 任务 | 题数 | 参考模型 | 量化模型 | 准确率变化 |
| --- | ---: | ---: | ---: | ---: |
| A | 6 | 3/6 | 5/6 | +33.33 个百分点 |
| B | 2 | 2/2 | 1/2 | −50.00 个百分点 |
| 每题等权 | 8 | 62.50% | 75.00% | +12.50 个百分点 |
| 每个任务等权 | 2 个任务 | 75.00% | 66.67% | −8.33 个百分点 |

在仓库根目录运行上方两条命令即可复算。每道题有两行，分别记录两个模型的得分。答对记 1 分，答错记 0 分。命令行输出的差值乘以 100 就是百分点。

- 如果关心这批题整体多答对了多少，按题平均。任务 A 多答对两题，任务 B 少答对一题，合计多答对一题，占八题的 12.5%。
- 如果希望两个任务同等重要，使用 `--cluster`。先分别计算两个任务的准确率变化，再取平均。任务 B 的降幅超过任务 A 的增幅。

做真实评测时，提前定好权重、缺失输出和失败样本的处理方式。两边要用相同的题目 ID、提示词、解码设置和评分规则，同时报告各任务的分数。只有两个任务，无法可靠估计跨任务的不确定性。题目相关或同一批题重复跑多个种子时，也不能简单地把每行当成独立样本。本例只演示计算方法，所有数据均为虚构。
