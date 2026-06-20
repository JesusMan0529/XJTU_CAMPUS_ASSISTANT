<div align="center">
  <img src="./resources/xjtu.png" alt="CAMPUS ASSISTANT Logo" width="120">

# 🤖 CAMPUS ASSISTANT · 交晓智

**一个基于 Streamlit 与大语言模型构建的校园 AI 智能助手**

让校园问答更自然，让学习与生活中的信息获取更简单。

</div>

---

## 🔥 项目介绍

在校园学习与生活中，我们经常会遇到课程学习、办事流程、校园生活等各类问题，而相关信息往往分散在不同的平台和页面中。**CAMPUS ASSISTANT（交晓智）** 是一个面向校园场景开发的 AI 对话应用，希望通过自然语言交互，为用户提供清晰、耐心且具有可执行性的回答。

本项目采用 Python 开发，使用 Streamlit 构建 Web 界面，并通过 OpenAI 兼容接口接入大语言模型。项目适合作为 AI 应用开发、Streamlit 入门及大模型 API 调用的学习实践。

> [!NOTE]
> 本项目为个人学习作品，并非学校官方信息平台。涉及重要通知、规章制度及办事流程时，请以学校官方发布的信息为准。

### 🎯 功能亮点

| 功能 | 说明 |
| --- | --- |
| 💬 AI 流式对话 | 模型回答逐字输出，带来更加自然的聊天体验 |
| 🏫 校园助手身份 | 默认以西安交通大学校园智能助手的身份进行回答 |
| 🎨 个性化定制 | 可自由设置助手的校园身份与交互风格 |
| 🧠 深度思考模式 | 可根据需要开启或关闭模型的深度思考能力 |
| 📚 会话历史 | 对话自动保存至本地，支持加载和删除历史会话 |
| 🔌 模型灵活配置 | 支持 OpenAI 兼容接口，推荐使用 GLM 系列模型 |

---

## 🚀 部署方法

### 1. 准备开发环境

开始前，请确保电脑中已安装以下工具：

- [Git](https://git-scm.com/)
- [Python](https://www.python.org/)（推荐 Python 3.10 及以上版本）
- [PyCharm](https://www.jetbrains.com/pycharm/)

### 2. 将项目拉取到本地

打开 PowerShell、Windows Terminal 或 Git Bash，执行：

```bash
git clone https://github.com/JesusMan0529/CAMPUS_ASSISTANT.git
cd CAMPUS_ASSISTANT
```

如果还没有安装 Git，也可以在 GitHub 项目页面点击 **Code → Download ZIP**，下载并解压项目。

### 3. 使用 PyCharm 打开项目

1. 启动 PyCharm，点击 **Open**。
2. 选择刚刚下载的 `CAMPUS_ASSISTANT` 文件夹。
3. 等待 PyCharm 完成项目索引。
4. 在 **Settings → Project → Python Interpreter** 中选择已有解释器，或新建虚拟环境。

### 4. 安装项目依赖

在 PyCharm 底部打开 **Terminal**，执行：

```powershell
python -m pip install --upgrade pip
pip install streamlit openai
```

### 5. 配置 API Key

项目通过环境变量读取 API Key。推荐选用支持 OpenAI 兼容接口的服务，并使用其中可用的 **GLM 系列模型**。

请按照下面的步骤在 Windows 中添加环境变量：

1. 在桌面找到 **此电脑**，单击鼠标右键并选择 **属性**。
2. 在打开的 **系统 → 关于** 页面中，点击 **高级系统设置**。
3. 在 **系统属性** 窗口中选择 **高级** 选项卡，然后点击 **环境变量**。
4. 在上方的 **用户变量** 区域点击 **新建**。
5. 按照以下内容填写环境变量：

   ```text
   变量名：CAMPUS_ASSISTANT_API_KEY
   变量值：你申请到的 API Key
   ```

6. 填写完成后，依次点击 **确定** 保存并关闭窗口。
7. 如果 PyCharm 已经打开，请完全关闭并重新启动 PyCharm，使新配置的环境变量生效。

> [!TIP]
> 建议将 `CAMPUS_ASSISTANT_API_KEY` 添加到当前账户的 **用户变量** 中，无须修改下方的系统变量。

> [!IMPORTANT]
> 请妥善保管 API Key，不要截图公开完整密钥，也不要将真实密钥直接写入代码、README 或提交到 GitHub。如果密钥已经泄露，请立即前往对应的模型服务平台将其删除，并重新创建一个新的 API Key。

#### 可选：指定模型与接口地址

如果需要修改默认模型或接口地址，可以使用相同的方法，在 **用户变量** 中继续添加：

| 变量名 | 示例值 |
| --- | --- |
| `CAMPUS_ASSISTANT_MODEL` | `glm-5.1` |
| `CAMPUS_ASSISTANT_BASE_URL` | `https://dashscope.aliyuncs.com/compatible-mode/v1` |

请根据所使用服务商实际开放的模型名称和 OpenAI 兼容接口地址填写，并确保 API Key、模型与接口地址属于同一服务。如果使用项目默认配置，则只添加 `CAMPUS_ASSISTANT_API_KEY` 即可。

项目当前的默认配置为：

```text
默认模型：glm-5.1
默认接口地址：https://dashscope.aliyuncs.com/compatible-mode/v1
```

因此，如果不额外配置模型和接口地址，请填写能够调用上述默认接口及模型的 API Key；如果使用其他模型服务商，则需要同时修改 `CAMPUS_ASSISTANT_MODEL` 和 `CAMPUS_ASSISTANT_BASE_URL`。

### 6. 启动项目

确认 PyCharm Terminal 当前位于项目根目录，也就是能够看到 `app.py` 的位置，然后执行：

```powershell
streamlit run .\app.py
```

启动成功后，浏览器通常会自动打开：

```text
http://localhost:8501
```

如果终端提示找不到 `streamlit` 命令，可以改用：

```powershell
python -m streamlit run .\app.py
```

---

## 📁 项目结构

```text
CAMPUS_ASSISTANT/
├── app.py                         # Streamlit 项目启动入口
├── campus_assistant/
│   ├── __init__.py                # Python 包初始化及版本信息
│   ├── app.py                     # 应用装配与主函数
│   ├── ai_service.py              # 大模型客户端及流式对话服务
│   ├── config.py                  # 页面、模型与环境变量配置
│   ├── session_service.py         # 本地会话的保存、读取与删除
│   └── ui.py                      # Streamlit 页面与交互逻辑
├── resources/
│   └── xjtu.png                   # 项目页面 Logo
├── sessions/                      # 自动生成的本地会话记录
└── README.md                      # 项目说明文档
```

---

## 💌 说在最后

如果你已经成功部署并运行了项目，可以点击项目页面右上角的菜单，选择 **Get Help** 跳转到我的 [GitHub 主页](https://github.com/JesusMan0529)。

如果这个小项目恰好对你有所帮助，也欢迎回到项目仓库，点上一颗宝贵的 **Star ⭐**。你的支持会成为我继续学习和完善项目的动力。

我目前还是一名初学者，项目在代码设计、功能实现和文档细节上难免会有粗糙或不足之处，还请大家多多包涵。也非常欢迎提出建议，一起交流、一起进步！

<div align="center">

**感谢你的阅读与支持！**

</div>
