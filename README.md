# CI/CD Debugger Test Demo

用于端到端测试 `cicd-debugger` skill 的 demo 仓库。包含 5 种可控的 CI 失败场景，每种对应一个独立的 GitHub Actions workflow，通过 `workflow_dispatch` 手动触发。

## 快速开始

```bash
# 1. 在 GitHub 上创建一个新 repo（比如 cicd-debugger-demo）
# 2. 把这个目录推上去
git init && git add -A && git commit -m "init: cicd debugger test demo"
git remote add origin git@github.com:<你的用户名>/cicd-debugger-demo.git
git branch -M main && git push -u origin main

# 3. 去 GitHub Actions 页面，手动触发你想测试的 workflow
# 4. 等它失败后，把 Actions URL 喂给 cicd-debugger skill 诊断
```

## 5 个测试场景

每个 workflow 都通过 `workflow_dispatch` 触发，可以在 GitHub Actions 页面点 "Run workflow" 按钮执行。

| # | Workflow 文件 | 触发的失败类别 | 失败机制 |
|---|---|---|---|
| 1 | `test-code-bug.yml` | **Code Bug** | Python 代码有 TypeError，pytest 断言失败 |
| 2 | `test-environment.yml` | **Environment** | 尝试连接不存在的服务 + 安装不存在的包 |
| 3 | `test-flaky.yml` | **Flaky Test** | 测试依赖随机数和时间，概率性失败 |
| 4 | `test-config.yml` | **Config / Workflow** | workflow YAML 引用不存在的 secret 和错误的 action |
| 5 | `test-dependency.yml` | **Dependency** | requirements.txt 中有互相冲突的版本约束 |

## 目录结构

```
.github/workflows/       # 5 个独立的 workflow 文件
src/
  app.py                 # 主应用代码（故意留有 bug）
  utils.py               # 工具函数
tests/
  test_code_bug.py       # 场景1: 确定性失败的测试
  test_flaky.py          # 场景3: 概率性失败的测试
  test_normal.py         # 正常通过的测试（对照组）
scripts/
  check_service.py       # 场景2: 检查外部服务连接
requirements.txt         # 正常依赖
requirements-conflict.txt # 场景5: 冲突依赖
```

## 如何验证 cicd-debugger skill

每个 workflow 失败后，用以下方式喂给 skill：

1. **给 URL：** "帮我看下这个 CI 为什么挂了：https://github.com/xxx/cicd-debugger-demo/actions/runs/12345"
2. **给 repo：** "cicd-debugger-demo 这个 repo 的 CI 挂了，帮我查一下"
3. **贴日志：** 直接复制 Actions 的失败日志贴到对话里

验证 skill 输出的分类是否和预期匹配，修复建议是否靠谱。
