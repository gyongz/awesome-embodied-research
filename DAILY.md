# 具身研究日报 · 2026-12-16

新增 218 篇论文，其中 10 篇有关联机构，新增 51 条官方动态。

[按日检索](https://gyongz.github.io/awesome-embodied-research/?tab=daily&day=2026-12-16) · [返回首页](README.md)

按北京时间首次收录日统计，含补采。表中日期为论文首发、公告发布或仓库创建日期。

## 重点机构论文

### [Hierarchical Policy Learning for Dexterous Manipulation: Status and Future](<https://arxiv.org/abs/2612.24999>)

2026-12-15 · [Shanghai AI Lab](<https://arxiv.org/html/2612.24999v1>) · 操作 / 灵巧手 · 中文校订

这篇综述从分层策略的角度梳理多指灵巧手如何操作工具，比较仿真强化学习、示范学习和基础模型承担的不同角色。

**方法与创新线索** 作者按系统层级对照不同路线，讨论视觉语言动作模型和世界动作模型如何与底层控制配合。

### [HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling](<https://arxiv.org/abs/2612.24933>)

2026-12-15 · [Horizon Robotics](<https://arxiv.org/html/2612.24933v1>) · 世界模型 / 仿真 · 中文校订

地平线的 HWM-0 将具身理解、未来场景预测和动作预测放进同一个世界模型，让机器人从人类活动、机器人操作和仿真中共同学习。

**方法与创新线索** 联合建模任务语义、视觉变化与共享任务空间中的动作，使模型能利用超过 10 万小时的多来源经验。

### [Knowing How Far Is Not Knowing Which Way: Robotics Progress Ranking Model for Test-Time Steering](<https://arxiv.org/abs/2612.23627>)

2026-12-15 · [Google DeepMind](<https://openalex.org/W7252495877>) · 操作 / 灵巧手 · 中文校订

Google DeepMind 的 RoboPRM 研究如何在推理时从多种候选动作中选出更有利于完成操作的一步。

**方法与创新线索** 将全局任务进度估计和局部候选排序结合，区分任务已完成多少与下一步应向哪里移动。

### [SceneFields: Fast Scene Representation for Robotic Manipulation](<https://arxiv.org/abs/2612.23382>)

2026-12-14 · [NVIDIA](<https://research.nvidia.com/labs/lpr/scenefields/>) · 操作 / 灵巧手 · 中文校订

SceneFields 面向需要快速感知的机器人操作，同时提供细致的物体几何信息和运动规划所需的碰撞场。

**方法与创新线索** 感知网络与共享几何地图配合，让精细接触和避障规划共用场景表示。

### [Collective Robot Learning through Shared Motor Experience](<https://arxiv.org/abs/2612.22644>)

2026-12-14 · [NVIDIA](<https://openalex.org/W7252490762>) · 机器人学习 / 数据与评测 · 中文校订

这项研究探索不同场景中的机器人如何在保留本地相机图像的情况下，共享操作经验来训练通用策略。

**方法与创新线索** 共享编码后的指令、状态和动作，在同伴数据上仅更新动作模块，并按轨迹一致性为不同来源分配权重。

### [Beyond Observed Surfaces: Grounding Complete Object Geometry in 4D Scene Reconstruction](<https://arxiv.org/abs/2612.22443>)

2026-12-14 · [Xiaomi Robotics](<https://openalex.org/W7252414807>) · 操作 / 灵巧手 · 中文校订

COG4D 利用部分可见的物体表面恢复完整几何，并在四维场景中跟踪物体随时间变化的姿态。

**方法与创新线索** 每个物体保留统一的几何模型和场景尺度，借助渲染匹配建立三维对应，在整条轨迹上联合估计尺度与位姿。

### [SuperDexGen: Generating Dexterous Manipulation Demonstrations from Egocentric Human Videos via Hand-Object Tracking and Contact-Guided Curriculum Learning](<https://arxiv.org/abs/2612.22349>)

2026-12-14 · [AgiBot](<https://arxiv.org/html/2612.22349v1>) · 操作 / 灵巧手 · 中文校订

智元的 SuperDexGen 从第一视角人类视频生成灵巧操作示范，重点解决遮挡导致的手物跟踪漂移。

**方法与创新线索** 将几何对齐和考虑遮挡的时序补全结合，再用接触信息指导动力学优化，保持手与物体轨迹连贯。

### [AuxGeoWAM: Auxiliary Geometry Denoising for World Action Models](<https://arxiv.org/abs/2612.21728>)

2026-12-14 · [Microsoft Research](<https://arxiv.org/html/2612.21728v1>) · 世界模型 / 仿真 · 中文校订

AuxGeoWAM 在训练世界动作模型时增加几何去噪任务，利用视觉特征恢复当前和未来的三维点图，帮助策略理解夹爪、物体与放置目标的相对位置。

**方法与创新线索** 用单向注意力让几何分支读取视觉特征，策略无需读取几何词元。训练时通过梯度获得几何监督，推理时可以移除辅助分支。

### [Reshaping Action Flow: Behavior Correction for Flow-Matching Vision-Language-Action Policies](<https://arxiv.org/abs/2612.19798>)

2026-12-12 · [NVIDIA](<https://openalex.org/W7252307671>) · 机器人基础模型 / VLA · 中文校订

研究希望用少量纠错示范修正流匹配视觉语言动作策略的局部行为，同时保留原有能力。

**方法与创新线索** 通过引导速度目标学习修正方向，并将梯度投影到保留子空间以限制对原行为的影响。

### [EASE: Guiding Vision-Language-Action Model Quantization with Execution-Aware Sensitivity](<https://arxiv.org/abs/2612.19715>)

2026-12-12 · [Alibaba](<https://openalex.org/W7252307145>) · 机器人基础模型 / VLA · 中文校订

EASE 研究如何降低视觉语言动作模型的部署成本，重点关注模型量化后动作能否正确执行。

**方法与创新线索** 以动作执行对量化误差的敏感性，指导动作生成模块分配不同的计算精度。

## 新收录的厂商动态

| 发布日期 | 团队 | 类型 | 动态 |
| --- | --- | --- | --- |
| 2026-12-16 | Horizon Robotics | 模型仓库创建 | [HWM-0-HandsOn](<https://huggingface.co/HorizonRobotics/HWM-0-HandsOn>) |
| 2026-12-16 | Horizon Robotics | 模型仓库创建 | [HWM-0-DexJoCo](<https://huggingface.co/HorizonRobotics/HWM-0-DexJoCo>) |
| 2026-12-16 | Horizon Robotics | 模型仓库创建 | [HWM-0-Bench2Dex](<https://huggingface.co/HorizonRobotics/HWM-0-Bench2Dex>) |
| 2026-12-16 | AgiBot | GitHub 仓库创建 | [mc-rl](<https://github.com/AgibotTech/mc-rl>) |
| 2026-12-15 | Hugging Face | 官方动态 | [Ash drives a real robot arm from an 8 GB Jetson, with skills learned in simulation](<https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm>) |
| 2026-12-15 | Horizon Robotics | 模型仓库创建 | [HWM-0-RoboLab](<https://huggingface.co/HorizonRobotics/HWM-0-RoboLab>) |
| 2026-12-15 | AgiBot | GitHub 仓库创建 | [Dynamimic](<https://github.com/AgibotTech/Dynamimic>) |
| 2026-12-11 | X Square Robot | GitHub 仓库创建 | [wall-wm-2.0](<https://github.com/X-Square-Robot/wall-wm-2.0>) |
| 2026-12-10 | Unitree | GitHub 仓库创建 | [unifolm-decoupled-wbt](<https://github.com/unitreerobotics/unifolm-decoupled-wbt>) |
| 2026-12-10 | NVIDIA | GitHub 仓库创建 | [DexScale](<https://github.com/NVlabs/DexScale>) |
| 2026-12-10 | NVIDIA | GitHub 仓库创建 | [DexRL](<https://github.com/NVlabs/DexRL>) |
| 2026-12-10 | Galbot | GitHub 仓库创建 | [Any2Act](<https://github.com/GalaxyGeneralRobotics/Any2Act>) |
| 2026-12-09 | Horizon Robotics | 模型仓库创建 | [HWM-0-RoboTwin](<https://huggingface.co/HorizonRobotics/HWM-0-RoboTwin>) |
| 2026-12-09 | Galbot | GitHub 仓库创建 | [kitt](<https://github.com/GalaxyGeneralRobotics/kitt>) |
| 2026-12-08 | Horizon Robotics | 模型仓库创建 | [HWM-0-Robocasa365](<https://huggingface.co/HorizonRobotics/HWM-0-Robocasa365>) |
| 2026-12-08 | Horizon Robotics | 模型仓库创建 | [HWM-0-RoboDojo](<https://huggingface.co/HorizonRobotics/HWM-0-RoboDojo>) |
| 2026-12-04 | Horizon Robotics | 模型仓库创建 | [HWM-0-Mind2Act](<https://huggingface.co/HorizonRobotics/HWM-0-Mind2Act>) |
| 2026-12-04 | Horizon Robotics | GitHub 仓库创建 | [HWM](<https://github.com/HorizonRobotics/HWM>) |
| 2026-12-03 | Horizon Robotics | 模型仓库创建 | [HoloBrain-v0.5-Discrete](<https://huggingface.co/HorizonRobotics/HoloBrain-v0.5-Discrete>) |
| 2026-12-01 | Xiaomi Robotics | 模型仓库创建 | [Xiaomi-Robotics-U1-ScanAR](<https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-U1-ScanAR>) |
| 2026-12-01 | Xiaomi Robotics | 模型仓库创建 | [Xiaomi-Robotics-U1](<https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-U1>) |
| 2026-12-01 | Xiaomi Robotics | GitHub 仓库创建 | [Xiaomi-Robotics-U1](<https://github.com/XiaomiRobotics/Xiaomi-Robotics-U1>) |
| 2026-11-30 | X Square Robot | GitHub 仓库创建 | [XRZero-G1](<https://github.com/X-Square-Robot/XRZero-G1>) |
| 2026-11-30 | AgiBot | GitHub 仓库创建 | [PhysiOmniDuplex-Bench](<https://github.com/AgibotTech/PhysiOmniDuplex-Bench>) |
| 2026-11-24 | Horizon Robotics | GitHub 仓库创建 | [scale-vla-rl](<https://github.com/HorizonRobotics/scale-vla-rl>) |
| 2026-11-22 | Horizon Robotics | GitHub 仓库创建 | [HoloBrain](<https://github.com/HorizonRobotics/HoloBrain>) |
| 2026-11-17 | Unitree | GitHub 仓库创建 | [uni\_calib](<https://github.com/unitreerobotics/uni_calib>) |
| 2026-11-17 | X Square Robot | GitHub 仓库创建 | [xr-robot-console](<https://github.com/X-Square-Robot/xr-robot-console>) |
| 2026-11-10 | X Square Robot | GitHub 仓库创建 | [xinfer](<https://github.com/X-Square-Robot/xinfer>) |
| 2026-11-06 | Unitree | GitHub 仓库创建 | [R1-7A](<https://github.com/unitreerobotics/R1-7A>) |
| 2026-11-05 | NVIDIA | GitHub 仓库创建 | [cuarms](<https://github.com/NVlabs/cuarms>) |
| 2026-11-04 | AgiBot | GitHub 仓库创建 | [LIFE](<https://github.com/AgibotTech/LIFE>) |
| 2026-11-03 | NVIDIA | GitHub 仓库创建 | [GR00T-DataHardwarePrototypes](<https://github.com/NVlabs/GR00T-DataHardwarePrototypes>) |
| 2026-10-29 | Unitree | GitHub 仓库创建 | [D2-Arm](<https://github.com/unitreerobotics/D2-Arm>) |
| 2026-10-28 | Unitree | GitHub 仓库创建 | [unitree\_robotskills](<https://github.com/unitreerobotics/unitree_robotskills>) |
| 2026-10-21 | Horizon Robotics | 模型仓库创建 | [HWM-0-Preview-RoboDojo](<https://huggingface.co/HorizonRobotics/HWM-0-Preview-RoboDojo>) |
| 2026-10-21 | NVIDIA | GitHub 仓库创建 | [Flora](<https://github.com/NVlabs/Flora>) |
| 2026-10-20 | NVIDIA | GitHub 仓库创建 | [G1-Factory](<https://github.com/NVlabs/G1-Factory>) |
| 2026-10-15 | Horizon Robotics | 模型仓库创建 | [HoloBrain\_v0.5\_sim](<https://huggingface.co/HorizonRobotics/HoloBrain_v0.5_sim>) |
| 2026-10-09 | Horizon Robotics | 模型仓库创建 | [HoloBrain\_v0.5](<https://huggingface.co/HorizonRobotics/HoloBrain_v0.5>) |
| 2026-09-28 | Unitree | 模型仓库创建 | [UnifoLM-WLA-1.0-Base](<https://huggingface.co/unitreerobotics/UnifoLM-WLA-1.0-Base>) |
| 2026-09-24 | AgiBot | GitHub 仓库创建 | [sonic\_for\_a3](<https://github.com/AgibotTech/sonic_for_a3>) |
| 2026-09-22 | AgiBot | GitHub 仓库创建 | [genie\_sim\_robot\_model](<https://github.com/AgibotTech/genie_sim_robot_model>) |
| 2026-09-18 | X Square Robot | GitHub 仓库创建 | [policy-space](<https://github.com/X-Square-Robot/policy-space>) |
| 2026-09-11 | Unitree | 模型仓库创建 | [UnifoLM-ER-Flow](<https://huggingface.co/unitreerobotics/UnifoLM-ER-Flow>) |
| 2026-09-11 | Unitree | 模型仓库创建 | [UnifoLM-ER-1](<https://huggingface.co/unitreerobotics/UnifoLM-ER-1>) |
| 2026-09-08 | Xiaomi Robotics | 模型仓库创建 | [Xiaomi-Robotics-U0-Sequence](<https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-U0-Sequence>) |
| 2026-09-08 | Xiaomi Robotics | 模型仓库创建 | [Xiaomi-Robotics-U0-4B-Sequence](<https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-U0-4B-Sequence>) |
| 2026-09-08 | Xiaomi Robotics | 模型仓库创建 | [Xiaomi-Robotics-U0-4B](<https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-U0-4B>) |
| 2026-09-05 | Galbot | GitHub 仓库创建 | [RoboGesture](<https://github.com/GalaxyGeneralRobotics/RoboGesture>) |
| 2026-09-01 | X Square Robot | GitHub 仓库创建 | [Xplanner](<https://github.com/X-Square-Robot/Xplanner>) |

## 全部新增论文

| 日期 | 论文 | 方向 | 机构证据 | 关联链接 |
| --- | --- | --- | --- | --- |
| 2026-12-15 | [PokeBot: Physics-Ready Digital Twins from a Phone and a Poke](<https://arxiv.org/abs/2612.25144>) | 操作 / 灵巧手 | — | [关联链接](<https://poke-it-bot.github.io/>) · [代码线索](<https://github.com/curryabalone/PokeBot-Code>) |
| 2026-12-15 | [RoboRSIBench: Benchmarking Recursive Self-Improvement in Embodied Agents](<https://arxiv.org/abs/2612.25122>) | 具身导航 / 空间推理、操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://scalelab-evolve.github.io/roborsibench.github.io>) |
| 2026-12-15 | [NavMoments: Benchmarking Open-World Navigation Reasoning in Vision-Language Models](<https://arxiv.org/abs/2612.25045>) | 具身导航 / 空间推理、机器人学习 / 数据与评测 | — | [关联链接](<https://navmoments.github.io>) |
| 2026-12-15 | [Hierarchical Policy Learning for Dexterous Manipulation: Status and Future](<https://arxiv.org/abs/2612.24999>) | 操作 / 灵巧手、机器人基础模型 / VLA、人形 / 全身控制、世界模型 / 仿真、机器人学习 / 数据与评测 | [Shanghai AI Lab](<https://arxiv.org/html/2612.24999v1>) | [关联链接](<https://sage-physicalai.github.io/dexmanip_survey.github.io/>) |
| 2026-12-15 | [Grounding Dexterous World Action Models in Physical Representations](<https://arxiv.org/abs/2612.24998>) | 操作 / 灵巧手、世界模型 / 仿真、机器人基础模型 / VLA | — | — |
| 2026-12-15 | [RehearseBot: Specification-Grounded Rehearsal in Physical Sandboxes for Agentic Manipulation](<https://arxiv.org/abs/2612.24939>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling](<https://arxiv.org/abs/2612.24933>) | 世界模型 / 仿真、机器人学习 / 数据与评测、机器人基础模型 / VLA、操作 / 灵巧手 | [Horizon Robotics](<https://arxiv.org/html/2612.24933v1>) | — |
| 2026-12-15 | [Camera is All You Need: Teaching VLA Contact-rich Manipulation without Force Sensors](<https://arxiv.org/abs/2612.24864>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | — |
| 2026-12-15 | [Toward Accessible Surgical Robotics Research: Wrist-Mapped Teleoperation of a 7-DoF Industrial Manipulator](<https://arxiv.org/abs/2612.24847>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [Mind the Cache: Agentic KV Memory Control for World Action Models](<https://arxiv.org/abs/2612.24836>) | 世界模型 / 仿真、操作 / 灵巧手 | — | [关联链接](<https://artificer-ai-lab.github.io/AMiND/>) |
| 2026-12-15 | [Anneal: Hand Pose, Camera Trajectory, and Action Language from a Single World Model for Egocentric Video](<https://arxiv.org/abs/2612.24835>) | 世界模型 / 仿真、操作 / 灵巧手 | — | [关联链接](<https://anneal.dex-gem.com>) |
| 2026-12-15 | [Plann3r: Predicting Planning Costs Grounded in 3D](<https://arxiv.org/abs/2612.24826>) | 具身导航 / 空间推理、世界模型 / 仿真、机器人学习 / 数据与评测 | — | [关联链接](<https://plann3r.github.io/>) |
| 2026-12-15 | [Smoke Before Fire: Sequential VLA Failure Detection for Timely Robot-Use Agent Intervention](<https://arxiv.org/abs/2612.24820>) | 机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [Identifying Embodiment Gaps as Context for Cross-Embodiment Robotic Policy Learning](<https://arxiv.org/abs/2612.24804>) | 机器人基础模型 / VLA、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [Predicting Semantic Latents for Robust and Efficient World-Action Models](<https://arxiv.org/abs/2612.24777>) | 世界模型 / 仿真、机器人基础模型 / VLA、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [How Do Large Language and Vision-Language Models Pack a Box? Evaluating AI Models for Grocery Packing Sequences](<https://arxiv.org/abs/2612.24717>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [Think, SteerACT, and Verify: Orchestrating Intent-Driven Robot Systems in Real Time](<https://arxiv.org/abs/2612.24688>) | 机器人基础模型 / VLA、操作 / 灵巧手、世界模型 / 仿真、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [WeaveVLA: Should Long-Horizon Robot Policies Keep Their Weights Fixed?](<https://arxiv.org/abs/2612.24678>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | — |
| 2026-12-15 | [Learning Motion Priors for Robust Human-Like Path-Conditioned Humanoid Whole-Body Control](<https://arxiv.org/abs/2612.24638>) | 人形 / 全身控制、世界模型 / 仿真 | — | — |
| 2026-12-15 | [CHIMERA: Compact Hybrid Intelligence for Precise Long-Horizon Robotic Assembly](<https://arxiv.org/abs/2612.24612>) | 机器人基础模型 / VLA、操作 / 灵巧手、人形 / 全身控制 | — | — |
| 2026-12-15 | [Under Pressure: Characterizing the Reliability of Learned Rewards in Real-World Robot Reinforcement Learning](<https://arxiv.org/abs/2612.24602>) | 机器人学习 / 数据与评测、操作 / 灵巧手 | — | — |
| 2026-12-15 | [PHASE: History-Aware Perception for Memory-Dependent Robot Manipulation](<https://arxiv.org/abs/2612.24579>) | 操作 / 灵巧手、机器人基础模型 / VLA | — | [关联链接](<https://phase-policy.github.io/>) |
| 2026-12-15 | [RoboTouch: Benchmarking the Robustness of Visuo-Tactile Manipulation under Tactile Observation Failures](<https://arxiv.org/abs/2612.24575>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://yanglei18.github.io/RoboTouch-Project/>) · [代码线索](<https://github.com/yanglei18/RoboTouch>) |
| 2026-12-15 | [RSSS: Real-to-Sim-to-Swarm for Scalable Vision-Only Elastic Formation Navigation](<https://arxiv.org/abs/2612.24555>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [SynREACH: A Synthetic Dataset and Benchmark for Embodiment-Conditioned Motion-Inducing Contactability](<https://arxiv.org/abs/2612.24500>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [Knowing Where to Go: Generalizing Mobile Manipulation to Unseen Environments from a Single Video](<https://arxiv.org/abs/2612.24470>) | 操作 / 灵巧手、机器人基础模型 / VLA | — | [关联链接](<https://pairlab.github.io/know-where-to-go>) |
| 2026-12-15 | [QR Code Relocalization of Mobile Robots in 2D LiDAR Maps Using Depth-Based SVD Plane Normal Estimation](<https://arxiv.org/abs/2612.24430>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [Embodied-AD: Industrial Anomaly Detection through Robotic View Acquisition](<https://arxiv.org/abs/2612.24290>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [Orderbench: A Unified Benchmark for Temporal and Causal Reasoning Across Multimodal, World-Model, and Embodied AI Systems](<https://arxiv.org/abs/2612.24283>) | 世界模型 / 仿真、机器人学习 / 数据与评测、机器人基础模型 / VLA | — | — |
| 2026-12-15 | [Agent-Guided Ensemble Planning: nuReasoning Challenge 2026 1st Place Solution](<https://arxiv.org/abs/2612.24279>) | 机器人基础模型 / VLA | — | [代码线索](<https://github.com/Tsinghua-MARS-Lab/AgenticDrive>) |
| 2026-12-15 | [From States to Transitions: Revisiting Representation Alignment in World-Action Models](<https://arxiv.org/abs/2612.24271>) | 世界模型 / 仿真、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [When to Observe Again: Adaptive Execution Horizons for World Action Models](<https://arxiv.org/abs/2612.24268>) | 世界模型 / 仿真、操作 / 灵巧手 | — | — |
| 2026-12-15 | [Internalizing Sensorimotor Foresight Without Goal Images: Brain-Inspired Goal-Free Predictive JEPA Approaches Calibrated Visual Subgoal Ceilings](<https://arxiv.org/abs/2612.24257>) | 机器人基础模型 / VLA、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [ARISE: Rehearsing Robot Actions with a Self-Evolving Stage-Structured Skill Tree](<https://arxiv.org/abs/2612.24235>) | 操作 / 灵巧手 | — | — |
| 2026-12-15 | [Towards Continually Adaptable and Physically Grounded Motion Agents for Extended Reality](<https://arxiv.org/abs/2612.24210>) | 人形 / 全身控制、具身导航 / 空间推理、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [Learning What Not to See: Saliency-Guided Counterfactual Recomposition for Robust Vision-Language-Action Policies](<https://arxiv.org/abs/2612.24176>) | 机器人基础模型 / VLA | — | — |
| 2026-12-15 | [Realtime-VLA TURBO: Unlocking Faster-than-Demonstration Execution Without Retraining](<https://arxiv.org/abs/2612.24127>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | [关联链接](<https://dexmal.github.io/realtime-vla-turbo/>) |
| 2026-12-15 | [From Visual Priors to Actions: Vision-First Language-Conditioned Manipulation](<https://arxiv.org/abs/2612.24082>) | 操作 / 灵巧手、机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [NavDATA: Dynamic-Aware Trajectory Augmentation from Action-Free RGB Videos for Navigation Learning](<https://arxiv.org/abs/2612.24029>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | [关联链接](<https://navdata.pages.dev/>) |
| 2026-12-15 | [Object-Centric Tactile Sensing for Human-to-Robot Grasp Interaction](<https://arxiv.org/abs/2612.24003>) | 操作 / 灵巧手、机器人基础模型 / VLA | — | — |
| 2026-12-15 | [STAR: Stratified Invariance and Action Refinement Empower Tiny Policies to Rival Billion-Parameter VLAs](<https://arxiv.org/abs/2612.23995>) | 机器人基础模型 / VLA | — | [关联链接](<https://hnu-zlab.github.io/STAR/>) |
| 2026-12-15 | [UViP: Learning Action-Aligned Sensor Utility for Adaptive Visuotactile Manipulation](<https://arxiv.org/abs/2612.23979>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://ggkiller-air.github.io/UViP-Page/>) |
| 2026-12-15 | [CROSS 2: Multi-Session Mapping with Change-Robust Relocalization](<https://arxiv.org/abs/2612.23926>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | [关联链接](<https://jiaming.im/CROSS/>) |
| 2026-12-15 | [Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space](<https://arxiv.org/abs/2612.23913>) | 世界模型 / 仿真、机器人学习 / 数据与评测 | — | [关联链接](<https://zyshan0929.github.io/Cosmos-Latent-Policy/>) |
| 2026-12-15 | [SIFT-VLA: Attention-Map-Free Relevance-Diversity Pruning for FlashAttention-Compatible Vision-Language-Action Inference](<https://arxiv.org/abs/2612.23894>) | 机器人基础模型 / VLA、操作 / 灵巧手、机器人学习 / 数据与评测 | — | [代码线索](<https://github.com/KU-AIVS/SIFT-VLA>) |
| 2026-12-15 | [INVAR: Randomization-Invariant Visual Representations for Zero-Shot Sim-to-Real](<https://arxiv.org/abs/2612.23888>) | 世界模型 / 仿真、操作 / 灵巧手 | — | [关联链接](<https://xinyunsunshine.github.io/INVAR/>) |
| 2026-12-15 | [Control First, Robustness Next: Decoupled Representation Learning for Visual RL Generalization](<https://arxiv.org/abs/2612.23883>) | 操作 / 灵巧手、人形 / 全身控制、机器人学习 / 数据与评测 | — | [关联链接](<https://mark-98.github.io/star-project-page/>) |
| 2026-12-15 | [CR-Grasp: Dexterous Grasp Optimization via Differentiable Contact Refinement](<https://arxiv.org/abs/2612.23841>) | 操作 / 灵巧手 | — | — |
| 2026-12-15 | [Worlds Teach, Actions Execute: Decoupled World-to-Action Distillation for Robot Manipulation](<https://arxiv.org/abs/2612.23828>) | 操作 / 灵巧手、世界模型 / 仿真、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [XRetarget: Cross-Robot Humanoid Motion Retargeting via Transfer of Link Orientations and Foot-Contact Timing](<https://arxiv.org/abs/2612.23821>) | 人形 / 全身控制 | — | — |
| 2026-12-15 | [Learning to Walk from CAD: PPO-Based Locomotion Control for the PaiByTwo Biped](<https://arxiv.org/abs/2612.23809>) | 人形 / 全身控制 | — | — |
| 2026-12-15 | [Multimodal tactile dataset of 1,854 garments under motion-controlled robotic sliding](<https://arxiv.org/abs/2612.23763>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [SurgForge: A Multi-Physics Simulation and Synthetic Data Platform for Surgical Robot Learning](<https://arxiv.org/abs/2612.23756>) | 世界模型 / 仿真、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [TrustLoco: Robust Quadrupedal Parkour via Trust-Aware Vision-Proprioception Fusion](<https://arxiv.org/abs/2612.23745>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [Lumo-2-PT: Post-Training Lumo-2 for Fine-Grained Language Control](<https://arxiv.org/abs/2612.23741>) | 机器人学习 / 数据与评测、机器人基础模型 / VLA、操作 / 灵巧手 | — | — |
| 2026-12-15 | [R2DL: Feedforward Motion Compensation for Tendon-Driven Continuum Manipulators under Load Using RL-Guided Calibration](<https://arxiv.org/abs/2612.23736>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [Physics Dogma: Fast and High-Fidelity Multiphysics Simulation for Robotic Applications](<https://arxiv.org/abs/2612.23728>) | 机器人学习 / 数据与评测 | — | [关联链接](<https://physics-dogma.github.io>) |
| 2026-12-15 | [EnvDex: Learning Dexterous Manipulation with Environmental Contacts from One Object Trajectory and Scene Geometry](<https://arxiv.org/abs/2612.23722>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://envdex.github.io>) |
| 2026-12-15 | [PRED: Proprioception-Aware Event-Stream Decomposition for Independently Moving Objects Segmentation and Forecasting on Humanoids](<https://arxiv.org/abs/2612.23708>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [$Σ\_0$: From Human Interaction and Motion to Humanoid Loco-Manipulation](<https://arxiv.org/abs/2612.23701>) | 操作 / 灵巧手、人形 / 全身控制、机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [SCALPEL: a SCoped Action-Level Patching and Evaluation Loop for Robot Code Policies](<https://arxiv.org/abs/2612.23648>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [Knowing How Far Is Not Knowing Which Way: Robotics Progress Ranking Model for Test-Time Steering](<https://arxiv.org/abs/2612.23627>) | 操作 / 灵巧手、世界模型 / 仿真 | [Google DeepMind](<https://openalex.org/W7252495877>) | — |
| 2026-12-15 | [Super Visual Mimic: Learning Perceptive Humanoid Control in Hours](<https://arxiv.org/abs/2612.23596>) | 人形 / 全身控制、世界模型 / 仿真 | — | [关联链接](<https://supervisualmimic.github.io/>) |
| 2026-12-15 | [See2Push: Distilling Privileged Policies into Point-Cloud Policies for Non-Prehensile Loco-Manipulation](<https://arxiv.org/abs/2612.23528>) | 操作 / 灵巧手、人形 / 全身控制、机器人学习 / 数据与评测 | — | [关联链接](<https://rpm-lab-umn.github.io/see2push/>) |
| 2026-12-15 | [A Few Minutes of Robot Motion Make Location Words Usable for a VLA](<https://arxiv.org/abs/2612.23524>) | 机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | — |
| 2026-12-15 | [GazeSafe: A Multi-Arm Simulation Benchmark for Gaze-Guided Heavy-Load Assistance](<https://arxiv.org/abs/2612.23479>) | 机器人学习 / 数据与评测、机器人基础模型 / VLA | — | — |
| 2026-12-14 | [Semi-Privileged Critics for Real-World RL](<https://arxiv.org/abs/2612.23433>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://spc-rl.github.io>) |
| 2026-12-14 | [Decomposing Bimanual Manipulation Tasks via Temporal Action Cohesion](<https://arxiv.org/abs/2612.23404>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [SceneFields: Fast Scene Representation for Robotic Manipulation](<https://arxiv.org/abs/2612.23382>) | 操作 / 灵巧手 | [NVIDIA](<https://research.nvidia.com/labs/lpr/scenefields/>) | [关联链接](<https://research.nvidia.com/labs/lpr/scenefields/>) |
| 2026-12-14 | [Resonating with Machinelike Bodies: The Human-Robot Experience (HRX) Theatre Methodology for Embodied, More-than-Human Prototyping](<https://arxiv.org/abs/2612.23233>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [RoboWorld4D: A Coherent 4D World Model Toward Real-Time Scene Forecasting for Robotic Manipulation](<https://arxiv.org/abs/2612.23210>) | 操作 / 灵巧手、世界模型 / 仿真、机器人学习 / 数据与评测 | — | [关联链接](<https://cnlintum.github.io/RoboWorld4D/>) |
| 2026-12-14 | [CapabilityBench: A Persistent-Life Benchmark for Embodied Agent Capabilities](<https://arxiv.org/abs/2612.23203>) | 具身导航 / 空间推理、机器人学习 / 数据与评测、操作 / 灵巧手 | — | [代码线索](<https://github.com/CognitiveAISystems/CapabilityBench>) |
| 2026-12-14 | [Human, Meta-Human, Humanoid: One Small Step Toward Scaling Whole-Body Dexterous Humanoid Data from Third-Person Videos](<https://arxiv.org/abs/2612.23185>) | 操作 / 灵巧手、人形 / 全身控制、世界模型 / 仿真 | — | [关联链接](<https://swjthedad.github.io/hmh/>) |
| 2026-12-14 | [AGCCD: Agentic Gripper and Controller Co-Design with Causal Failure Tracing](<https://arxiv.org/abs/2612.23116>) | 操作 / 灵巧手 | — | [关联链接](<http://agentic-design.github.io/>) |
| 2026-12-14 | [What Should a Planner Tell an Action Model? An Empirical Study of Context Conditioning in Vision-Language-Action Models](<https://arxiv.org/abs/2612.23105>) | 机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | [关联链接](<https://choiszt.github.io/context-for-vla>) |
| 2026-12-14 | [BitVLA on an Edge FPGA: Ternary Vision-Language-Action Inference End to End](<https://arxiv.org/abs/2612.23092>) | 机器人基础模型 / VLA | — | — |
| 2026-12-14 | [SuperSafe: Safe Humanoid Whole-Body Control via Constrained Reinforcement Learning](<https://arxiv.org/abs/2612.22962>) | 人形 / 全身控制、机器人学习 / 数据与评测、世界模型 / 仿真 | — | [关联链接](<https://supersafe-humanoid.github.io/>) |
| 2026-12-14 | [AtomHarness: Atomic-Level Harnessing for Efficient Agentic Robots](<https://arxiv.org/abs/2612.22959>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | — |
| 2026-12-14 | [Don't Retrain, Re-Frame: Kinematic Re-Anchoring as a Geometric Interface for Spatial Generalization of Frozen VLAs](<https://arxiv.org/abs/2612.22954>) | 机器人基础模型 / VLA | — | — |
| 2026-12-14 | [Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment](<https://arxiv.org/abs/2612.22941>) | 机器人学习 / 数据与评测 | — | [代码线索](<https://github.com/manyuan97/spar>) |
| 2026-12-14 | [PRIORA: Integrating Multimodal Reasoning and Learned Action Priors for Generalist Robot Manipulation](<https://arxiv.org/abs/2612.22936>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | — |
| 2026-12-14 | [ImPress: Imitation Learning from VR Human Demonstrations via Contact Pressure-Guided Retargeting](<https://arxiv.org/abs/2612.22931>) | 机器人学习 / 数据与评测、操作 / 灵巧手 | — | [关联链接](<https://vr-impress.github.io/>) |
| 2026-12-14 | [Spotlight-WAM: Interaction Grounding for Few-Shot Robot Manipulation](<https://arxiv.org/abs/2612.22905>) | 操作 / 灵巧手、世界模型 / 仿真、机器人学习 / 数据与评测 | — | [关联链接](<https://gtk-lab-sw.github.io/SpotlightWAM/>) |
| 2026-12-14 | [Playing to Their Strengths: Matching Task Objectives to Humanoid Motion-Tracker Capabilities](<https://arxiv.org/abs/2612.22832>) | 人形 / 全身控制、操作 / 灵巧手 | — | [关联链接](<https://matcha-humanoid.github.io/>) |
| 2026-12-14 | [Runtime Monitoring of Robot Behavior with Model-Checked Differentiable Ternary Logic Networks](<https://arxiv.org/abs/2612.22822>) | 人形 / 全身控制 | — | — |
| 2026-12-14 | [Bayesian-RUA: Posterior-Guided Epistemic Control Across Robot-Use Agents](<https://arxiv.org/abs/2612.22791>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [代码线索](<https://github.com/DataArcTech/Bayesian-RUA>) |
| 2026-12-14 | [Direct Text-Driven Humanoid Control as Motion Diffusion](<https://arxiv.org/abs/2612.22772>) | 人形 / 全身控制、世界模型 / 仿真、机器人学习 / 数据与评测 | — | [关联链接](<https://neu-3dvi.github.io/DIRECT/>) |
| 2026-12-14 | [LinkAgent 1.0: Bridging Continuous Human-Robot Interaction and Long-Horizon Embodied Task Execution](<https://arxiv.org/abs/2612.22771>) | 人形 / 全身控制 | — | — |
| 2026-12-14 | [Learning the Low-Dimensional Structure of Locomotion for Biomechanics-in-the-Loop Exoskeleton Control](<https://arxiv.org/abs/2612.22762>) | 人形 / 全身控制 | — | — |
| 2026-12-14 | [TTRG-Planner: A Robust Multi-Story Global Path Planner](<https://arxiv.org/abs/2612.22667>) | 机器人学习 / 数据与评测 | — | [关联链接](<https://eth-pbl.github.io/TTRG-Planner/>) |
| 2026-12-14 | [ScaleMore: Scaling Object Motion Representations for Robotic Manipulation](<https://arxiv.org/abs/2612.22658>) | 操作 / 灵巧手、机器人基础模型 / VLA、世界模型 / 仿真、机器人学习 / 数据与评测 | — | [关联链接](<https://vlar-group.github.io/ScaleMore.html>) |
| 2026-12-14 | [FRAME: Fact-Grounded Reasoning and Arbitration for Multiple Embodied Agents on Edge Devices](<https://arxiv.org/abs/2612.22655>) | 具身导航 / 空间推理、机器人学习 / 数据与评测 | — | [关联链接](<https://anonymous.4open.science/r/tdw-mat-04E5>) |
| 2026-12-14 | [WindowWorld0: The Interface Between Video Prediction and Robot Control](<https://arxiv.org/abs/2612.22650>) | 机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [Collective Robot Learning through Shared Motor Experience](<https://arxiv.org/abs/2612.22644>) | 机器人学习 / 数据与评测、机器人基础模型 / VLA | [NVIDIA](<https://openalex.org/W7252490762>) | — |
| 2026-12-14 | [EgoWrist: Reconstructing World-Space Hand Interaction from Head and Wrist Videos](<https://arxiv.org/abs/2612.22525>) | 机器人学习 / 数据与评测 | — | [关联链接](<https://narusuzuki.github.io/projects/egowrist/>) |
| 2026-12-14 | [PIVOT: Local Adaptation with Global Intent for Human-Aware Vision-Language Navigation](<https://arxiv.org/abs/2612.22486>) | 具身导航 / 空间推理 | — | — |
| 2026-12-14 | [Uni-MapX: Metric Point Clouds as Shared State for Robot-Use Agents](<https://arxiv.org/abs/2612.22483>) | 操作 / 灵巧手 | — | — |
| 2026-12-14 | [Beyond Observed Surfaces: Grounding Complete Object Geometry in 4D Scene Reconstruction](<https://arxiv.org/abs/2612.22443>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | [Xiaomi Robotics](<https://openalex.org/W7252414807>) | [关联链接](<https://yanglei18.github.io/COG4D-project/>) · [代码线索](<https://github.com/yanglei18/COG4D>) |
| 2026-12-14 | [CP-VLA: Coding Prior-Guided Visual Token Pruning for Efficient Vision-Language-Action Models](<https://arxiv.org/abs/2612.22363>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | — |
| 2026-12-14 | [Development of a Low-Cost 3D-Printed Four-Degree-of-Freedom Delta Robot as a Multidisciplinary Engineering Education Platform](<https://arxiv.org/abs/2612.22352>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [SuperDexGen: Generating Dexterous Manipulation Demonstrations from Egocentric Human Videos via Hand-Object Tracking and Contact-Guided Curriculum Learning](<https://arxiv.org/abs/2612.22349>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | [AgiBot](<https://arxiv.org/html/2612.22349v1>) | [关联链接](<https://superdexgen-project.pages.dev/>) |
| 2026-12-14 | [More Tasks, Less Signal: Generalizing Interaction Feedback for Success Tracking in Adaptive Curricula](<https://arxiv.org/abs/2612.22333>) | 操作 / 灵巧手、人形 / 全身控制、机器人学习 / 数据与评测 | — | [关联链接](<https://gist-rl.github.io/>) · [代码线索](<https://github.com/chao142857/GIST>) |
| 2026-12-14 | [Drift-JEPA: Drift-Aware Joint-Embedding Predictive World Models for Long-Horizon Visual Planning](<https://arxiv.org/abs/2612.22331>) | 世界模型 / 仿真、操作 / 灵巧手 | — | — |
| 2026-12-14 | [SemBridge: Shared Semantic Mapping for Navigation across Heterogeneous Robots](<https://arxiv.org/abs/2612.22314>) | 人形 / 全身控制 | — | [关联链接](<https://anonymous.4open.science/r/Crist>) |
| 2026-12-14 | [Trajectory and Variable Stiffness Generalization via Passivity-Preserving Dynamic Movement Primitives for Human-Robot Co-manipulation](<https://arxiv.org/abs/2612.22309>) | 操作 / 灵巧手 | — | — |
| 2026-12-14 | [DynaFlow+: Unifying Humanoid Motion Tracking and Generation via Dynamics-Embedded Flow Matching](<https://arxiv.org/abs/2612.22298>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [CoMaR: Collecting Contact Map Representation for Cross-Embodiment Dexterous Manipulation](<https://arxiv.org/abs/2612.22294>) | 机器人基础模型 / VLA、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [Progress-aware Visual Token Pruning for Efficient Vision-Language-Action Manipulation](<https://arxiv.org/abs/2612.22290>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | — |
| 2026-12-14 | [Bridging the Reachability-Completion Gap in Active UAV Vision-Language Navigation: A Benchmark and Framework](<https://arxiv.org/abs/2612.22279>) | 具身导航 / 空间推理、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [KA-VLA: A Kinematics-Aware Vision-Language-Action Model for Cross-Embodiment Transfer](<https://arxiv.org/abs/2612.22208>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | — |
| 2026-12-14 | [Emerge-ICL: A Unified Interaction Context for Robot Use Agent System](<https://arxiv.org/abs/2612.22199>) | 机器人基础模型 / VLA | — | — |
| 2026-12-14 | [Emerge-Harness: Harnessing Skill-Specialized VLA for Robot Use Agent System](<https://arxiv.org/abs/2612.22178>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | — |
| 2026-12-14 | [Auto-Insert: A Code-as-Policies Framework for Contact-Rich Manipulation](<https://arxiv.org/abs/2612.22108>) | 操作 / 灵巧手 | — | [代码线索](<https://github.com/dexmal/Auto-Insert>) |
| 2026-12-14 | [Can an Optimizer Agent Replace a Learning-Rate Sweep? A Diagnostic Study of Agent-in-the-Loop Optimization for VLA Post-Training](<https://arxiv.org/abs/2612.22083>) | 机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | [代码线索](<https://github.com/lzrbit/opal-vla-study>) · [数据线索](<https://huggingface.co/datasets/lzrbit/opal-vla-study>) |
| 2026-12-14 | [SumDiff: Sum-of-Costs Guided Diffusion for Collision-Free Motion Planning](<https://arxiv.org/abs/2612.22048>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [代码线索](<https://github.com/aysukaplan/SumDiff>) |
| 2026-12-14 | [Hierarchical Sim-GraphRAG for LLM-Assisted Conceptual Design of a Dual-Arm Space Robot Capturing Tumbling Targets](<https://arxiv.org/abs/2612.22023>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [FunFrame: Function-Centric Role Frames for Embodied Interaction](<https://arxiv.org/abs/2612.21997>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [SoloXR: Streamlined XR Teleoperation for Humanoid Data Collection](<https://arxiv.org/abs/2612.21978>) | 人形 / 全身控制、机器人学习 / 数据与评测、操作 / 灵巧手 | — | — |
| 2026-12-14 | [Revisiting Exo2Ego in Robotics: Single-Step vs. Multi-Step Spatial Perspective Synthesis](<https://arxiv.org/abs/2612.21962>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [Embodied-SafeWorld: A Comprehensive Benchmark for Human-Centric Safety in Embodied AI](<https://arxiv.org/abs/2612.21936>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [InSpatio-R2S2R: An Open-Source Real-to-Sim-to-Real System for Learning Robot Manipulation from Simulation](<https://arxiv.org/abs/2612.21930>) | 操作 / 灵巧手、世界模型 / 仿真、机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [Antaedon - React Like a Human, Act One Step at a Time - From Next-Token Prediction to Closed-Loop Robot Manipulation](<https://arxiv.org/abs/2612.21894>) | 操作 / 灵巧手 | — | — |
| 2026-12-14 | [Think Faster, Act Better: Scaling Down Tool-Free Robot-Use Agents](<https://arxiv.org/abs/2612.21840>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [Built for the Long Run: Sustained Mobile Manipulation under Incomplete Knowledge and Execution Uncertainty](<https://arxiv.org/abs/2612.21816>) | 操作 / 灵巧手、具身导航 / 空间推理 | — | — |
| 2026-12-14 | [Policy-Conditioned Agentic Teaching: LLMs as Teachers that Improve VLA Performance at the Competence Frontier](<https://arxiv.org/abs/2612.21809>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | — |
| 2026-12-14 | [PATH: Probabilistic Assistance for Teleoperated Humanoids via Hierarchical Intent Beliefs](<https://arxiv.org/abs/2612.21807>) | 人形 / 全身控制、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [SpeechForcing: Streaming Co-Speech Motion Generation for Humanoid Robots](<https://arxiv.org/abs/2612.21790>) | 人形 / 全身控制 | — | — |
| 2026-12-14 | [Vision-Grounded Metric Primitives for Precise and Compositional Robotic Manipulation](<https://arxiv.org/abs/2612.21781>) | 操作 / 灵巧手、机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [Real-Time Underwater Object Detection: A Rigorous Benchmark of Onboard vs. Offboard Deployment for Autonomous Robots](<https://arxiv.org/abs/2612.21759>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [GET-VLA: Grounded Execution Tokens for Compact Vision-Language-Action Policies](<https://arxiv.org/abs/2612.21757>) | 机器人基础模型 / VLA | — | — |
| 2026-12-14 | [STREAM-Nav: Two-Stage Route-Guided Generation of Whole-Body Motion for Humanoid Navigation in Dynamic Crowds](<https://arxiv.org/abs/2612.21739>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | [关联链接](<https://tianyuzhang503.github.io/STREAM-Nav/>) |
| 2026-12-14 | [AuxGeoWAM: Auxiliary Geometry Denoising for World Action Models](<https://arxiv.org/abs/2612.21728>) | 世界模型 / 仿真、操作 / 灵巧手 | [Microsoft Research](<https://arxiv.org/html/2612.21728v1>) | — |
| 2026-12-14 | [SHARK: Shape- and History-Aware Reduced-Order Kinematics with Residual Transport for a Spiral Continuum Robot](<https://arxiv.org/abs/2612.21715>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [ActAlign: Action-Aware Representation Alignment for Generalizable Vision-Language-Action Models](<https://arxiv.org/abs/2612.21677>) | 机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [CAPE-VLA: Correntropy-Based Progressive Robust Learning for Continuous-Action VLA Models](<https://arxiv.org/abs/2612.21666>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | — |
| 2026-12-14 | [WAMU: Understanding How World Action Models Use Video Representations to Generalize](<https://arxiv.org/abs/2612.21654>) | 世界模型 / 仿真 | — | — |
| 2026-12-14 | [Turning Actions Against Policies: Adversarial 3D Objects for Vision-Language-Action Models](<https://arxiv.org/abs/2612.21649>) | 机器人基础模型 / VLA、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [VTL-GraphNet: A Graph-based Visual-Tactile-Language Fusion Framework with Derived High-level Semantic Priors](<https://arxiv.org/abs/2612.21599>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [A Controlled Evaluation of Memory Architectures for Embodied Long-Horizon Planning](<https://arxiv.org/abs/2612.21549>) | 机器人学习 / 数据与评测、具身导航 / 空间推理 | — | — |
| 2026-12-14 | [DexMem: Powering Dexterity with Visual and Tactile Memory](<https://arxiv.org/abs/2612.21537>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [SG-Drift: Training-Time Action Refinement for One-Step Visuomotor Policies](<https://arxiv.org/abs/2612.21461>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [Reasoning, Planning, Action: Physical-structured reasoning and dynamic planning for Articulated Object Manipulation Policy Learning](<https://arxiv.org/abs/2612.21448>) | 操作 / 灵巧手、机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [Cross-Terrain VLA: Vision-Language-Action Learning for Coordinated Quadrupedal Mobile Manipulation across Terrains](<https://arxiv.org/abs/2612.21441>) | 机器人基础模型 / VLA、操作 / 灵巧手、人形 / 全身控制、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [WorldEdit: Agents Edit the Weights, a Differentiable World Model Checks and Refines Them](<https://arxiv.org/abs/2612.21440>) | 世界模型 / 仿真、操作 / 灵巧手、人形 / 全身控制 | — | — |
| 2026-12-14 | [Beyond Force History: Coupled Force-Displacement Encoding and Active Probing for Contact-Rich VLAs](<https://arxiv.org/abs/2612.21396>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | [代码线索](<https://github.com/fanxuyu02/CoFD>) |
| 2026-12-14 | [Contact-Aware Neural Reduced Dynamics for Robot Policy Learning](<https://arxiv.org/abs/2612.21354>) | 操作 / 灵巧手、人形 / 全身控制 | — | — |
| 2026-12-14 | [TATE: Teleoperation-Anchored Transformation of Egocentric Data for Robot Learning](<https://arxiv.org/abs/2612.21340>) | 机器人学习 / 数据与评测、操作 / 灵巧手 | — | [代码线索](<https://github.com/Agentic-Intelligence-Lab/TATE>) |
| 2026-12-14 | [Moisture-State-Dependent Manipulation of Textile Materials through Imitation Learning with Contact Heat-Flow Sensing](<https://arxiv.org/abs/2612.21338>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [Modeling Direction-Conditioned Human Reaching Prediction for Object Handover](<https://arxiv.org/abs/2612.21302>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-14 | [Mix and Match: Amplifying Human Demonstrations with Mixed-Embodiment Data](<https://arxiv.org/abs/2612.21253>) | 机器人基础模型 / VLA、操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://mixed-embodiment.github.io>) |
| 2026-12-13 | [Certifying Real Inverse Kinematics for 6R Manipulators -- Joint selection and solution recovery in UFCA-IK](<https://arxiv.org/abs/2612.21225>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-13 | [Which VLAs Learn a Grasp That Transfers to New Object Positions?](<https://arxiv.org/abs/2612.21161>) | 机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | — |
| 2026-12-13 | [Task-State Energy Fields for Safe Reactive Control under Contact Constraints: Theory and Application to Bimanual Robotic Manipulation](<https://arxiv.org/abs/2612.21149>) | 操作 / 灵巧手 | — | — |
| 2026-12-13 | [StereoHOI: Metric 3D Hand-Object Interaction Recovery from Egocentric Stereo Videos](<https://arxiv.org/abs/2612.21135>) | 操作 / 灵巧手 | — | [关联链接](<https://eacsai.github.io/StereoHOI-page/>) |
| 2026-12-13 | [SemAct-VLA: Causal Mask-to-Action Tuning for Online Target Rebinding](<https://arxiv.org/abs/2612.21044>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | — |
| 2026-12-13 | [One Set, Every Step: Horizon-Resolved Token Pruning for Vision-Language-Action Models](<https://arxiv.org/abs/2612.21026>) | 机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | — |
| 2026-12-13 | [Agentic Real-to-Sim Mapping for Robot Localisation](<https://arxiv.org/abs/2612.21012>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-13 | [I-WAM: Data-Efficient In-Context Learning from Human Videos with Supervised Interaction Tokens](<https://arxiv.org/abs/2612.21000>) | 机器人基础模型 / VLA、操作 / 灵巧手、世界模型 / 仿真、机器人学习 / 数据与评测 | — | — |
| 2026-12-13 | [When Fine-Tuning Drifts: Mitigating Policy Drift with Base Action-Field Regularization](<https://arxiv.org/abs/2612.20995>) | 机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | [关联链接](<https://bafr-robot.github.io/>) |
| 2026-12-13 | [When at First You Don't Succeed: Detecting Error, Stage, and Recovery in Successive Robot Failure](<https://arxiv.org/abs/2612.20980>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-13 | [AGenCode: Agents Synthesize Generalizable Low-Level Code Policies for Dexterous Manipulation and Humanoid Control](<https://arxiv.org/abs/2612.20951>) | 操作 / 灵巧手、人形 / 全身控制 | — | — |
| 2026-12-13 | [Beyond Task Success: Benchmarking and Improving Manipulation Safety in Cluttered Scenes](<https://arxiv.org/abs/2612.20880>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [代码线索](<https://github.com/Linzeyin/RoboClutter>) |
| 2026-12-13 | [EgoHOIR: A Benchmark for Hand-Object Interaction Recovery from Egocentric Video](<https://arxiv.org/abs/2612.20864>) | 机器人学习 / 数据与评测、操作 / 灵巧手 | — | — |
| 2026-12-13 | [AVATAR: Accelerating Flow-Based Action Policies via Adaptive Velocity Allocation across Trajectory and Refinement](<https://arxiv.org/abs/2612.20857>) | 机器人基础模型 / VLA、操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://xxkkxxx.github.io/AVATAR-Project/>) |
| 2026-12-13 | [Depth-Aware Visual Manipulation Relationship Reasoning with Gated Decoder-Layer Aggregation](<https://arxiv.org/abs/2612.20850>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-13 | [Quad-Explorer: A Voxel-Centric Autonomous 3D Exploration System for Quadrupedal Search and Rescue in Complex Environments](<https://arxiv.org/abs/2612.20830>) | 人形 / 全身控制 | — | [关联链接](<https://zhechen003.github.io/Quad-Explorer/>) |
| 2026-12-13 | [DuplexWAM: Memory Deserves Its Own Expert in World Action Models](<https://arxiv.org/abs/2612.20826>) | 世界模型 / 仿真、操作 / 灵巧手 | — | — |
| 2026-12-13 | [APXInf-RACE: An Efficient Robot-Use Agent System via Cloud-Edge Collaboration from Routing Policy Search to Execution](<https://arxiv.org/abs/2612.20788>) | 机器人基础模型 / VLA | — | [代码线索](<https://github.com/RLinf/APXinf-robo>) |
| 2026-12-13 | [Learning Contact-Guided Blind Navigation for Humanoid Robots](<https://arxiv.org/abs/2612.20769>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | — |
| 2026-12-13 | [Embodied Task Topology: Discovering Task Relationships from Embodied Motion](<https://arxiv.org/abs/2612.20749>) | 操作 / 灵巧手 | — | — |
| 2026-12-13 | ["Subtask Is All You Need" (and some more): A Subtask-Conditioned Control DiT for Robot Manipulation on VLABench](<https://arxiv.org/abs/2612.20742>) | 操作 / 灵巧手 | — | — |
| 2026-12-13 | [Nav2Manip: Bridging Long-Horizon Navigation and Physical Manipulation with a Unified Model](<https://arxiv.org/abs/2612.20732>) | 操作 / 灵巧手、具身导航 / 空间推理、世界模型 / 仿真、机器人学习 / 数据与评测 | — | — |
| 2026-12-13 | [LiteScenePhys: Fine-Grained Material Recognition from a Real Indoor Image with a Lightweight Vision-Language Model](<https://arxiv.org/abs/2612.20656>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-13 | [SeeBFM: Behavior Foundation Model That Sees](<https://arxiv.org/abs/2612.20633>) | 人形 / 全身控制 | — | — |
| 2026-12-13 | [PolicyKF: Learning to Control a Kalman Filter](<https://arxiv.org/abs/2612.20605>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | [代码线索](<https://github.com/yangtaihong59/policykf>) |
| 2026-12-13 | [Stage-Wise Deterministic Inference for Vision-Language-Action Models](<https://arxiv.org/abs/2612.20552>) | 机器人基础模型 / VLA、机器人学习 / 数据与评测 | — | — |
| 2026-12-13 | [Nav-RUA: A Robot-Use Agent for Generalized Navigation Tasks](<https://arxiv.org/abs/2612.20497>) | 具身导航 / 空间推理、机器人学习 / 数据与评测 | — | — |
| 2026-12-13 | [VLAlign: Bridging Navigation and Manipulation through a Learned Alignment Model](<https://arxiv.org/abs/2612.20474>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-13 | [Actively Detachable Surgical Tool Modules for the Surgenoid: Toward Skin-Surgery Tasks with General-Purpose Robots](<https://arxiv.org/abs/2612.20467>) | 操作 / 灵巧手 | — | — |
| 2026-12-13 | [MemoryDP: Memory-Augmented Causal Diffusion Policy for State-Ambiguous Manipulation](<https://arxiv.org/abs/2612.20459>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://memorydp.github.io/>) |
| 2026-12-13 | [REACH: Trust-Weighted Sensor Fusion through Reachability Estimation for Robust Robot Policy Learning](<https://arxiv.org/abs/2612.20363>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-12 | [Deletion Tuning for JEPA World Models: Subtractive Adaptation for Robot Control](<https://arxiv.org/abs/2612.20225>) | 世界模型 / 仿真 | — | — |
| 2026-12-12 | [PHABS: A Handheld Haptic Device for Force-Annotated Bimanual Teleoperation Data](<https://arxiv.org/abs/2612.20216>) | 操作 / 灵巧手、机器人学习 / 数据与评测、机器人基础模型 / VLA | — | — |
| 2026-12-12 | [AlignTac: Learning Precise Contact Geometry and Pose from Sparse Labels](<https://arxiv.org/abs/2612.20198>) | 操作 / 灵巧手 | — | — |
| 2026-12-12 | [Intent-Driven Shared Autonomy Enables In-Hand Manipulation in Dexterous Teleoperation](<https://arxiv.org/abs/2612.20185>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://hanyangclarence.github.io/said/>) |
| 2026-12-12 | [Planning Far by Imagining Near: Long-Horizon Control with Short-Horizon World Models](<https://arxiv.org/abs/2612.20149>) | 世界模型 / 仿真、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-12 | [ORTHOBASE: Learning Base-Pose Sequences for Multi-Object Mobile Manipulation from Top-Down Orthographic Scene Projections](<https://arxiv.org/abs/2612.20144>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-12 | [IndoorUAV-v2: Benchmarking Indoor Vision-Language UAV Navigation at Larger Scale and Higher Fidelity](<https://arxiv.org/abs/2612.20084>) | 机器人基础模型 / VLA、具身导航 / 空间推理、机器人学习 / 数据与评测 | — | [关联链接](<https://valyentinee.github.io/IndoorUAV-v2/>) |
| 2026-12-12 | [Understanding Active Perception in MLLM-Based Robot Policies](<https://arxiv.org/abs/2612.20083>) | 操作 / 灵巧手 | — | — |
| 2026-12-12 | [Knowing When to Stop: Risk-Controlled Internal Stopping for Vision-Language-Action Policies](<https://arxiv.org/abs/2612.19947>) | 机器人基础模型 / VLA、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-12 | [Vec-DESPOT: Vectorized Belief-Tree Search on CPUs for Online POMDP Planning](<https://arxiv.org/abs/2612.19910>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-12 | [Ego-MINT: Learning Generalist Manipulation Policies from Ego-Centric Human and Robot Data](<https://arxiv.org/abs/2612.19892>) | 操作 / 灵巧手、机器人学习 / 数据与评测、机器人基础模型 / VLA | — | [关联链接](<https://renming-huang.github.io/EgoMINT/>) |
| 2026-12-12 | [Sys0.5: Decoupling Action Generation from Physical Execution for Dexterous Manipulation](<https://arxiv.org/abs/2612.19876>) | 操作 / 灵巧手 | — | — |
| 2026-12-12 | [Reshaping Action Flow: Behavior Correction for Flow-Matching Vision-Language-Action Policies](<https://arxiv.org/abs/2612.19798>) | 机器人基础模型 / VLA、操作 / 灵巧手 | [NVIDIA](<https://openalex.org/W7252307671>) | — |
| 2026-12-12 | [Future-Action-Aware Grasp Intent Reasoning for Multi-Step Service Robot Manipulation](<https://arxiv.org/abs/2612.19756>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-12 | [Tactile sensors on Fin-Ray fingers for high-speed, high-accuracy robotic assembly](<https://arxiv.org/abs/2612.19742>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://youtube.com/shorts/Vry2bCzNbG0>) · [代码线索](<https://github.com/mariabuschmann/Master-s-thesis-Buschmann>) |
| 2026-12-12 | [KeyTree: Efficient RL Post-Training for Interactive Robot World Models with Adaptive Prefix Trees](<https://arxiv.org/abs/2612.19717>) | 世界模型 / 仿真、机器人学习 / 数据与评测 | — | — |
| 2026-12-12 | [EASE: Guiding Vision-Language-Action Model Quantization with Execution-Aware Sensitivity](<https://arxiv.org/abs/2612.19715>) | 机器人基础模型 / VLA、机器人学习 / 数据与评测 | [Alibaba](<https://openalex.org/W7252307145>) | — |
| 2026-12-12 | [Beyond Temporal Compression: Accelerating Visuomotor Policy Execution through Multi-Timescale Coordination](<https://arxiv.org/abs/2612.19693>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-12 | [BENI Parkour: Depth-Based Obstacle Crossing for a Wheel-Legged Robot](<https://arxiv.org/abs/2612.19655>) | 人形 / 全身控制 | — | [代码线索](<https://github.com/Xuerui-Wang-oss/BENI_PARKOUR>) · [关联链接](<https://huggingface.co/spaces/XueruiWang/beni-parkour>) |
| 2026-12-12 | [LapDiGS: Real-Time Anatomy-Consistent Laparoscopic Simulation via Video Diffusion and Relightable Gaussian Splatting](<https://arxiv.org/abs/2612.19636>) | 世界模型 / 仿真 | — | — |
| 2026-12-12 | [Learning Where to Look: Privileged Observation-Goal Distillation for Active VLA Manipulation](<https://arxiv.org/abs/2612.19612>) | 机器人基础模型 / VLA、操作 / 灵巧手 | — | — |
| 2026-12-12 | [Multi-agent Quadruped Cooperation: How Contact Choice and Team Size Affect Delivery](<https://arxiv.org/abs/2612.19599>) | 人形 / 全身控制、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-12 | [DemoEvo: Agentic Evolution beyond a Single Human Demonstration toward Deployable Robot Skills](<https://arxiv.org/abs/2612.19550>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-12 | [Tabletop Benchmarks Hide the Gap: Evaluating Frontier LLMs on Real Humanoids and Dexterous Hands](<https://arxiv.org/abs/2612.19531>) | 操作 / 灵巧手、人形 / 全身控制、机器人学习 / 数据与评测 | — | [关联链接](<https://current-robotics.com/currentdojo>) |
| 2026-12-11 | [Bri4Dge: Bridging Agent Reasoning with World Model Prediction through 4D Point Steering](<https://arxiv.org/abs/2612.19475>) | 世界模型 / 仿真 | — | [关联链接](<https://lol-png.github.io/bri4dge/>) |
| 2026-12-11 | [Navigate By Abstraction: Learning Accurate Quadruped Navigation on Rough Terrain](<https://arxiv.org/abs/2612.19473>) | 人形 / 全身控制 | — | — |
| 2026-12-11 | [Phoenix: Cooperative CPU-GPU Scheduling with Automatic Deadline Discovery for Reliable Physical AI Pipelines](<https://arxiv.org/abs/2612.19468>) | 机器人基础模型 / VLA | — | — |
| 2026-12-11 | [Floating-Base Distillation: Accelerating RL Skill Training over Humanoid Whole-Body Controllers](<https://arxiv.org/abs/2612.19425>) | 人形 / 全身控制、操作 / 灵巧手、机器人学习 / 数据与评测 | — | — |
| 2026-12-11 | [CoEgoGuide: Learning Handler-Aware Navigation for Robot Guide Dogs from Paired Robot and Human Egocentric Views](<https://arxiv.org/abs/2612.19403>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | — |
| 2026-12-11 | [MTC 2.0: An Immersive Data Collection System for Humanoid Tasks in Cluttered Spaces](<https://arxiv.org/abs/2612.19352>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | — |
| 2026-12-11 | [3D Value Maps from Human Demonstrations for Learning Scene-Aware Humanoid Locomotion](<https://arxiv.org/abs/2612.19342>) | 人形 / 全身控制 | — | — |
| 2026-12-11 | [Toward Observability in Physical AI: Offline Diagnostics for Imitation-Learning Policies in Robotics](<https://arxiv.org/abs/2612.19325>) | 机器人学习 / 数据与评测 | — | — |
| 2026-12-11 | [Action-Free Spatial Supervision Boosts Hand-Eye Generalization](<https://arxiv.org/abs/2612.19323>) | 操作 / 灵巧手 | — | — |
| 2026-12-11 | [Robotic Reward-R1: RL-Based Reward Model Training for World-Model-Driven VLA Policy](<https://arxiv.org/abs/2612.19314>) | 机器人基础模型 / VLA、世界模型 / 仿真、机器人学习 / 数据与评测 | — | [模型线索](<https://huggingface.co/pkulium/RoboReward-R1>) |
| 2026-12-11 | [Online RL Must Earn Control of the Robot](<https://arxiv.org/abs/2612.19296>) | 人形 / 全身控制、机器人学习 / 数据与评测 | — | [代码线索](<https://github.com/ShayManor/EARN>) |
| 2026-12-10 | [Human-Robot Collaboration Performance and Failure Taxonomy in Generative Visuomotor Models](<https://arxiv.org/abs/2612.19197>) | 操作 / 灵巧手、机器人学习 / 数据与评测 | — | [关联链接](<https://robot-learning-failure-analysis.therarelab.com/>) |
| 2026-12-08 | [JEPAGeneralist: Generalizing Action-Conditioned Latent World Models with Video Model Rewards](<https://arxiv.org/abs/2612.19163>) | 世界模型 / 仿真、机器人学习 / 数据与评测 | — | — |
