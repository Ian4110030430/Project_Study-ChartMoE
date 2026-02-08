## Original Source
- paper: [ChartMoE: Mixture of Diversely Aligned Expert Connector for Chart Understanding](https://arxiv.org/abs/2409.03277)
- github: [DataArcTech/ChartMoE](https://github.com/DataArcTech/ChartMoE)
- model: [IDEA-FinAI/chartmoe🤗](https://huggingface.co/IDEA-FinAI/chartmoe)
- datasets: [Coobiw/ChartMoE-Data🤗](https://huggingface.co/datasets/Coobiw/ChartMoE-Data)
- ChartQA: [HuggingFaceM4/ChartQA🤗](https://huggingface.co/datasets/HuggingFaceM4/ChartQA)

## Project Progress
#### Baseline: [internlm/internlm-xcomposer2-vl-1_8b](https://huggingface.co/internlm/internlm-xcomposer2-vl-1_8b)
```
+-----------+--------+--------+--------+ 
|    @AP    |  0.05  |  0.1   |  0.2   |
+-----------+--------+--------+--------+
|   Human   | 0.528  | 0.5656 |  0.62  |
| Augmented | 0.6792 | 0.7296 | 0.7712 |
|  Averaged | 0.6036 | 0.6476 | 0.6956 |
+-----------+--------+--------+--------+
```
