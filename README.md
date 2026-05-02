# multi_modal_agent
基于多模态大模型的电商商品详情智能生成Agent，面向中小商家实现商品图文内容自动化制作。

## 核心痛点
传统电商商品详情制作存在以下问题：
- 单SKU图文制作耗时久（平均2.5小时/款），运营与美工协作成本高
- 文案同质化严重，图文语义匹配度低（仅68%）
- 专业设计外包成本高，中小商家难以承担

## 系统架构
采用多Agent流水线协作模式，实现端到端自动化：
1.  **商品解析Agent**：解析商品图片与参数，拆解核心卖点与目标客群
2.  **文案生成Agent**：结合类目词库与平台规则生成合规详情文案
3.  **图文匹配Agent**：校验文案与图片的语义一致性，输出排版建议
4.  **合规质检Agent**：排查违规表述，确保内容符合平台规范

## 快速开始
```bash
# 克隆仓库
git clone https://github.com/QL2007na-hue/multi_modal_agent.git
cd multi_modal_agent

# 安装依赖
pip install -r requirements.txt

# 运行服务
python main.py
