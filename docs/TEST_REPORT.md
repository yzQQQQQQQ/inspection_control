# 测试报告

## 1. 测试环境

| 项目 | 实际值 |
|---|---|
| 操作系统 | 待填写，例如Ubuntu 22.04 |
| ROS发行版 | 待填写，例如Humble |
| Gazebo版本 | 待填写，例如Fortress |
| Git提交 | 测试完成后填写`git rev-parse --short HEAD`输出 |

## 2. 核心功能测试

| 编号 | 测试项 | 预期结果 | 实际结果 | 状态 |
|---|---|---|---|---|
| TC-701 | 构建inspection_control | 构建成功，无Failed | 待填写 | 待测 |
| TC-702 | Launch启动 | 三个节点存在 | 待填写 | 待测 |
| TC-703 | 原始速度 | 0.8与1.2 | 待填写 | 待测 |
| TC-704 | 限幅输出 | 0.6与1.0 | 待填写 | 待测 |
| TC-705 | 动态Parameter | 线速度变为0.3 | 待填写 | 待测 |
| TC-706 | 紧急停车 | 线速度和角速度均为0 | 待填写 | 待测 |
| TC-707 | 解除停车 | 恢复受限速度 | 待填写 | 待测 |
| TC-708 | pytest | clamp测试全部通过 | 待填写 | 待测 |
| TC-709 | colcon test | 无失败测试 | 待填写 | 待测 |

## 3. Gazebo回归测试

| 编号 | 测试项 | 预期结果 | 实际结果 | 状态 |
|---|---|---|---|---|
| TC-710 | 官方Demo启动 | Gazebo和RViz正常出现 | 待填写 | 待测 |
| TC-711 | Limiter重映射 | Publisher为Limiter，无额外CLI控制源 | 待填写 | 待测 |
| TC-712 | 车辆运动 | 蓝车执行限幅后速度 | 待填写 | 待测 |
| TC-713 | Gazebo紧急停车 | Service true后车辆停止 | 待填写 | 待测 |
| TC-714 | Gazebo解除停车 | Service false后恢复运动 | 待填写 | 待测 |

## 4. 缺陷记录BUG-001

| 字段 | 内容 |
|---|---|
| 标题 | 多个Publisher导致紧急停车不能独占Gazebo控制 |
| 现象 | 调用`/emergency_stop`后，蓝色车辆仍运动 |
| 触发条件 | CLI持续直接发布到`/model/vehicle_blue/cmd_vel`，同时Limiter也向该Topic发布 |
| 根因 | CLI Publisher绕过Limiter，Limiter只能把自己的输出置零，无法阻止其他Publisher发送非零速度 |
| 修复方法 | 停止直连车辆Topic的CLI Publisher，确保速度统一经过Limiter |
| 回归步骤 | 清理旧进程→仅启动Gazebo Demo和三个项目节点→检查Publisher→调用Service true |
| 回归结果 | 待填写 |
| 状态 | 待回归 |

## 5. 测试结论

请根据真实结果填写：

- 已通过：待填写
- 未通过：待填写
- 阻塞问题：待填写
- 下一步：待填写

## 6. 证据

将截图、终端输出或日志放入：

```text
docs/evidence/
```

文件名建议：

```text
TC-701-build.txt
TC-704-limited-velocity.txt
TC-713-emergency-stop.png
```
