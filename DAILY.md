# 具身研究日报 · 2026-12-25

新增 66 篇论文，其中 2 篇有关联机构，新增 1 条官方动态。

[按日检索](https://gyongz.github.io/awesome-embodied-research/?tab=daily&day=2026-12-25) · [返回首页](README.md)

按北京时间首次收录日统计，含补采。表中日期为论文首发、公告发布或仓库创建日期。

## 重点机构论文

### [NetScribe: Learning to Write Robot Policy Networks from Expert Networks](<https://arxiv.org/abs/2612.40615>)

2026-12-23 · [Alibaba](<https://openalex.org/W7254366574>) · 操作 / 灵巧手 · 机器摘译

大型语言模型(LLMs)使零射机器人控制无需特定任务的培训:如果提供语言教学，它们要么合成控制程序，要么直接预测终端效应。

**方法与创新线索** 我们引入了NetScribe，一种视觉语言模式，即语言教学和初步场景图像的条件，以便自动递增一系列紧凑的重物; 加上共享的基础网络，这些重量即刻执行闭路视觉策略，且没有演示、奖励或梯度更新。

### [From Parts to Sim: Bottom-Up Autoregressive Generation of Sim-Ready 3D Assets](<https://arxiv.org/abs/2612.39800>)

2026-12-23 · [Shanghai AI Lab](<https://openalex.org/W7254366835>) · 操作 / 灵巧手 · 机器摘译

我们提出了一个自下而上的自动递减框架，将精细的几何成份和僵硬的运动联系作为不同但相互联系的层次来模型，以便能够统一生成几何、交接和模拟相关物理特征，包括联合动态。

**方法与创新线索** 为解决充分说明的清晰数据短缺问题，我们开发了可扩展的数据管道，并利用大规模部分观测几何和模拟备有资产对模型进行共同培训。

## 新收录的厂商动态

| 发布日期 | 团队 | 类型 | 动态 |
| --- | --- | --- | --- |
| 2026-12-25 | Horizon Robotics | 模型仓库创建 | [HWM-0](<https://huggingface.co/HorizonRobotics/HWM-0>) |

## 全部新增论文

| 日期 | 论文 | 方向 | 机构证据 | 关联链接 |
| --- | --- | --- | --- | --- |
| 2026-12-24 | [WAM Beats VLA on Most Tasks in a Controlled Comparison](<https://arxiv.org/abs/2612.41454>) | 机器人基础模型 / VLA、世界模型 / 仿真、机器人学习 / 数据与评测 | — | [代码线索](<https://github.com/iPPLab/WAM-vs-VLA>) |
| 2026-12-24 | [Motion World Models for Robot Control](<https://arxiv.org/abs/2612.41448>) | 世界模型 / 仿真、机器人学习 / 数据与评测 | — | [关联链接](<https://lostxine.github.io/MWMs/>) |
| 2026-12-24 | [Seasoned Place: Benchmarking Spatial Understanding for Seasoned Robots](<https://arxiv.org/abs/2612.41439>) | 机器人学习 / 数据与评测 | — | [关联链接](<https://seasoned-place.github.io>) |
| 2026-12-24 | [RUA-R1: Scaling Reinforcement Learning across Heterogeneous Simulators for Robot-Use Agents](<https://arxiv.org/abs/2612.41437>) | 机器人学习 / 数据与评测、机器人基础模型 / VLA、操作 / 灵巧手 | — | [关联链接](<https://rua-r1.github.io>) · [代码线索](<https://github.com/RLinf/RLinf/tree/reproduce/rua-r1>) · [模型线索](<https://huggingface.co/RLinf/RUA-R1>) |
| 2026-12-24 | [ProDigi: Towards Generalized Dexterous Manipulation with Agentic Policies](<https://arxiv.org/abs/2612.41434>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [GroundedRUA: Local Physical Grounding for Long-Horizon Robot-Use Agents](<https://arxiv.org/abs/2612.41331>) | 机器人基础模型 / VLA、操作 / 灵巧手、世界模型 / 仿真 | — | — |
| 2026-12-24 | [A two-finger harvesting end-effector with belt-driven active surfaces for in-hand reorientation and continuous transfer of fruit: design analysis and laboratory proof of concept](<https://arxiv.org/abs/2612.41306>) | 操作 / 灵巧手 | — | — |
| 2026-12-24 | [Self-Evolving Agentic Verification of Driving VLAs via Action-Level Prior Corrections](<https://arxiv.org/abs/2612.41273>) | 自动驾驶（相邻方向） | — | — |
| 2026-12-24 | [PPATO: Whole-Body Trajectory Optimization with a Tracking-Policy Prior for Humanoid-Object Interaction](<https://arxiv.org/abs/2612.41247>) | 人形 / 全身控制、操作 / 灵巧手 | — | — |
| 2026-12-24 | [YanLing: Contact-Centric Humanoid Skill Learning from Language and Human Demonstrations](<https://arxiv.org/abs/2612.41243>) | 人形 / 全身控制、操作 / 灵巧手 | — | [关联链接](<https://forgeai-robotics.github.io/YanLing/>) · [代码线索](<https://github.com/ForgeAI-Robotics/YanLing>) |
| 2026-12-24 | [AWKN-Mark: A Stage-Level Benchmark for Whole-Body Humanoid Loco-Manipulation with Real-to-Sim Validation](<https://arxiv.org/abs/2612.41209>) | 操作 / 灵巧手、人形 / 全身控制、机器人学习 / 数据与评测 | — | [关联链接](<https://engineai-robotics.github.io/Awaken/>) |
| 2026-12-24 | [One-shot contact-rich manipulation via keypoint-anchored retargeting](<https://arxiv.org/abs/2612.41192>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [COLD: Correcting Open-Loop Dexterous Trajectories from Reinforcement Learning with LLMs and Human Feedback](<https://arxiv.org/abs/2612.41132>) | 操作 / 灵巧手、机器人学习 / 数据与评测、世界模型 / 仿真 | — | — |
| 2026-12-24 | [MF-OPD: On-Policy Distillation for Multi-Task Flow VLAs](<https://arxiv.org/abs/2612.41128>) | 机器人基础模型 / VLA、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [PhysBarrier-WM: Division-Free Polytope Control Barriers, Stateless Antithetic Dithering, and Structure-Preserving Online World Models](<https://arxiv.org/abs/2612.41052>) | 世界模型 / 仿真、操作 / 灵巧手 | — | — |
| 2026-12-24 | [WSP4VLA: Cross-Task Generalization in Weight Space Programming for Vision-Language-Action Models](<https://arxiv.org/abs/2612.41035>) | 机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [$η\_0$: On the Emergence of Robot Use Capabilities in Agentic Models](<https://arxiv.org/abs/2612.40976>) | 机器人基础模型 / VLA | — | [关联链接](<https://openmoss.ai/OpenETA/index.html>) · [代码线索](<https://github.com/OpenMOSS/OpenETA>) |
| 2026-12-24 | [MoRA-World: A World Robots Can Practice In](<https://arxiv.org/abs/2612.40964>) | 机器人基础模型 / VLA、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [From Policies to Systems: Characterizing and Optimizing Embodied AI Execution with EmbodiedPerf](<https://arxiv.org/abs/2612.40954>) | 操作 / 灵巧手、人形 / 全身控制、机器人学习 / 数据与评测 | — | [关联链接](<https://wan-research-group.github.io/EmbodiedPerf/>) |
| 2026-12-24 | [SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation](<https://arxiv.org/abs/2612.40948>) | 操作 / 灵巧手、世界模型 / 仿真、机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | [关联链接](<https://vpx-ecnu.github.io/SplatWorlds-web>) |
| 2026-12-24 | [WorldPACE: Physically Aligned Post-Training for Reliable World Modeling](<https://arxiv.org/abs/2612.40834>) | 世界模型 / 仿真、机器人学习 / 数据与评测、操作 / 灵巧手 | — | — |
| 2026-12-24 | [Adapting Strong Receding-Horizon Quadruped Stair Policies: Action Selection, Dynamics Identification, Tracking Compensation, and Capability Retention](<https://arxiv.org/abs/2612.40820>) | 人形 / 全身控制 | — | — |
| 2026-12-24 | [ORIGIN-0: Embracing Action-Centric Physical AI Pretraining](<https://arxiv.org/abs/2612.40796>) | 机器人基础模型 / VLA、操作 / 灵巧手、世界模型 / 仿真、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [DexTrust: Learning Dexterous Manipulation from Noisy Hand-Object Estimates in Monocular Videos](<https://arxiv.org/abs/2612.40788>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://haoxuanxu1024.github.io/DexTrust/>) |
| 2026-12-24 | [Obs2Act: Co-Evolving Reusable Tools and Task Experience from Structured Execution Feedback](<https://arxiv.org/abs/2612.40783>) | 操作 / 灵巧手、具身导航 / 空间推理 | — | — |
| 2026-12-24 | [Acceptance of Autonomous Mobile and Humanoid Service Robots in Application Contexts: The Role of Trust, Perceived Safety, and Intention to Use](<https://arxiv.org/abs/2612.40767>) | 人形 / 全身控制 | — | — |
| 2026-12-24 | [Hi-H2H: Human Motion Mid-Training for Data-Efficient Humanoid Learning](<https://arxiv.org/abs/2612.40758>) | 人形 / 全身控制、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [A 28nm Tactile-to-Control Processor Enabling 4.6-ms, 1.4-mJ/Loop Agile Reaction for Scalable Dexterous-Hand Sensing](<https://arxiv.org/abs/2612.40755>) | 操作 / 灵巧手 | — | — |
| 2026-12-24 | [R3M-WAM: Rethinking End-to-End Memory Supervision for History-Dependent Robotic Manipulation](<https://arxiv.org/abs/2612.40741>) | 操作 / 灵巧手、机器人基础模型 / VLA、世界模型 / 仿真、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [LitchiCore: A Task-Oriented Physics Engine for Real-to-Sim-to-Real Robot Learning](<https://arxiv.org/abs/2612.40699>) | 世界模型 / 仿真、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [SteerWBC: Precise and Steerable Whole-Body Control for Humanoids](<https://arxiv.org/abs/2612.40660>) | 人形 / 全身控制、操作 / 灵巧手 | — | — |
| 2026-12-24 | [Auriga-Atom: Hierarchical Composition of Deliberative Planners and Action Models for Bimanual Manipulation](<https://arxiv.org/abs/2612.40608>) | 操作 / 灵巧手、机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [GRAM: Geometric Relational Action Model for Robotic Manipulation](<https://arxiv.org/abs/2612.40603>) | 操作 / 灵巧手、机器人基础模型 / VLA、人形 / 全身控制、具身导航 / 空间推理、世界模型 / 仿真、机器人学习 / 数据与评测 | — | [关联链接](<https://xpeng-robotics.github.io/gram/>) |
| 2026-12-24 | [JASPER: Joint Action-State Prediction with Embedding Regularization](<https://arxiv.org/abs/2612.40588>) | 操作 / 灵巧手、世界模型 / 仿真 | — | [关联链接](<https://sentience.run/jasper>) |
| 2026-12-24 | [EquiKey: Object-Centric SE(3)-Equivariant Keypose Guidance for One-Shot VLA Adaptation](<https://arxiv.org/abs/2612.40587>) | 机器人基础模型 / VLA、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [LeanRetarget: Are We Overcomplicating Physics-Based Dexterous Retargeting?](<https://arxiv.org/abs/2612.40583>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://lean-retarget.github.io/>) |
| 2026-12-24 | [MAC-Nav: Multi-Agent Collaborative Navigation via Text-Based Reasoning Trace Sharing](<https://arxiv.org/abs/2612.40565>) | 具身导航 / 空间推理、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [SuTaR: Surrogate-Guided Tactile Residual Learning for Vision-Language-Action Models](<https://arxiv.org/abs/2612.40558>) | 机器人基础模型 / VLA、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [LoopRUA: A Self-Improving Robot-Use Agent: the Winning Solution to PhyRC 2027 Phase 1](<https://arxiv.org/abs/2612.40549>) | 操作 / 灵巧手 | — | — |
| 2026-12-24 | [WEDex: Can Frontier Models Control Two Dexterous Hands in the Real World?](<https://arxiv.org/abs/2612.40532>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://worldengine.ai/wedex/>) · [代码线索](<https://github.com/worldEngineDev/WEDex-Harness>) |
| 2026-12-24 | [Constrained Chunking: Online Policy Optimization for Contact-Rich Manipulation via Inference-Time Refinement](<https://arxiv.org/abs/2612.40531>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [A Differentiable Stabilization Layer for Blind Quadruped Stair Locomotion](<https://arxiv.org/abs/2612.40524>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [Semi-Supervised Inverse Dynamics Models: Labeling Human Videos with Robot Actions](<https://arxiv.org/abs/2612.40520>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://semi-supervised-idm.github.io/>) |
| 2026-12-24 | [Learning Snake Robot Locomotion over Challenging Terrain with Adversarial Motion Priors](<https://arxiv.org/abs/2612.40509>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [Duo-Branch Fuzzy System via DDPG with Shared Rewards for Batch and Neighbor Decisions in Motion Planning](<https://arxiv.org/abs/2612.40455>) | 操作 / 灵巧手 | — | [关联链接](<https://robotzld-lab.github.io/FLIT-DuoFuzzy/>) |
| 2026-12-24 | [Contact Force on Demand: A Factored Diffusion Policy with Closed-Loop Compliant Execution](<https://arxiv.org/abs/2612.40440>) | 操作 / 灵巧手 | — | — |
| 2026-12-24 | [DiffTau: Gradients Through Hard-Contact Events via Saltation Matrices for Both Actor and Critic](<https://arxiv.org/abs/2612.40433>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [History-Guided Cross-Sensor Attention for Fault-Tolerant Robot State Estimation](<https://arxiv.org/abs/2612.40398>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [PNEO: Pairwise Neural Energy Operators for Scalable Collision Dynamics of 3D Deformable Objects](<https://arxiv.org/abs/2612.40383>) | 操作 / 灵巧手、世界模型 / 仿真、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [MOSAIC: Multi-task Orchestration via Sparse Atomic Interpolated Control](<https://arxiv.org/abs/2612.40343>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [STARS\*: Staged Agentic Robotic Disassembly System with a Self-Improving Frontier Model](<https://arxiv.org/abs/2612.40330>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | — |
| 2026-12-24 | [The cost of repeated robot reconfiguration: an experimental comparison of imitation learning and conventional programming](<https://arxiv.org/abs/2612.40286>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-24 | [NeuROAM: A Dataset for Large-Scale, Heterogeneous, Multi-Robot SLAM with Real Communication Measurements](<https://arxiv.org/abs/2612.40204>) | 机器人学习 / 数据与评测 | — | [关联链接](<https://neufieldrobotics.github.io/NeuROAM/>) |
| 2026-12-24 | [VoxWAM: 4D Semantic Occupancy Fields for World-Action Manipulation from Multi-View RGB](<https://arxiv.org/abs/2612.40194>) | 操作 / 灵巧手、世界模型 / 仿真 | — | [关联链接](<https://yanty123.github.io/voxwam/>) |
| 2026-12-24 | [Rethinking Conversational Child-Agent Interaction Through the Lens of Conversational Agency](<https://arxiv.org/abs/2612.40137>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-23 | [NetScribe: Learning to Write Robot Policy Networks from Expert Networks](<https://arxiv.org/abs/2612.40615>) | 操作 / 灵巧手 | [Alibaba](<https://openalex.org/W7254366574>) | [关联链接](<https://primorlee.github.io/NetScribe/>) |
| 2026-12-23 | [Blink: Efficient Egocentric Video Labeling for Robot Foundation Models](<https://arxiv.org/abs/2612.40092>) | 机器人基础模型 / VLA、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-23 | [PiP-X revisited: Online global feedback motion planning in dynamic workspaces using forward reachable funnels](<https://arxiv.org/abs/2612.40079>) | 具身导航 / 空间推理 | — | [代码线索](<https://github.com/khalid2696/pipx-revisited>) |
| 2026-12-23 | [Virtual Hand: Test-Time Grasp Canonicalization for Sim-Trained VLAs in Precision Insertion](<https://arxiv.org/abs/2612.40013>) | 机器人基础模型 / VLA、世界模型 / 仿真 | — | — |
| 2026-12-23 | [What Should We Collect Next? Budget-Aware Data Mixture Allocation for Policy Hill Climbing](<https://arxiv.org/abs/2612.39999>) | 机器人基础模型 / VLA、人形 / 全身控制、机器人学习 / 数据与评测 | — | — |
| 2026-12-23 | [O2RFlow: Object-to-Robot Flow for Embodiment-Agnostic One-Shot Imitation from Human Video](<https://arxiv.org/abs/2612.39984>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://O2RFlow.github.io>) |
| 2026-12-23 | [PhysFauna: World-Grounded 3D Quadruped Motion Across Species](<https://arxiv.org/abs/2612.39975>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | [关联链接](<https://yuhan-wu.xyz/PhysFauna/>) |
| 2026-12-23 | [SwiftRTC: Accelerating Real-Time Chunking in World Action Models Without Retraining](<https://arxiv.org/abs/2612.39884>) | 世界模型 / 仿真 | — | — |
| 2026-12-23 | [Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space](<https://arxiv.org/abs/2612.39846>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-23 | [SSPARC: Stable Streaming Parallel Text-to-Motion Humanoid Robot Controller](<https://arxiv.org/abs/2612.39819>) | 人形 / 全身控制、世界模型 / 仿真 | — | [关联链接](<https://rcl-robotics.github.io/ssparc-project/>) |
| 2026-12-23 | [From Parts to Sim: Bottom-Up Autoregressive Generation of Sim-Ready 3D Assets](<https://arxiv.org/abs/2612.39800>) | 操作 / 灵巧手、世界模型 / 仿真、机器人学习 / 数据与评测 | [Shanghai AI Lab](<https://openalex.org/W7254366835>) | [关联链接](<https://yinoqifu00.github.io/parts-to-sim/>) |
