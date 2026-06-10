# 🔵 中国联通自动签到 - GitHub Actions 版

每天自动签到领积分、抽奖、做任务，**部署一次，永久自动运行**。

---

## 🎯 支持功能

| 功能 | 说明 |
|------|------|
| 🔄 每日签到 | 自动签到获取积分 |
| 💰 任务中心 | 自动完成每日任务 |
| 🎰 权益超市 | 浇花、分享、抽奖 |
| 🎁 联通祝福 | 星座配对、大转盘、盲盒 |
| 🛡️ 安全管家 | 自动做任务领积分 |
| 📍 地区活动 | 新疆、河南等专属福利 |

---

## 🚀 部署步骤（3 步）

### 第一步：获取 Token

1. 下载本仓库到本地
2. 编辑 `login.py`，填写手机号：
```python
Mobile = "13812345678"   # 改成你的手机号
SMS_code = ""            # 先留空，运行后会让你输入
```

3. 运行获取 token：
```bash
pip3 install pycryptodome requests
python3 login.py
```

4. **复制输出的 token**，备用。

---

### 第二步：上传到 GitHub

1. Fork 本仓库，或者手动上传到你的 GitHub
2. 进入仓库 → Settings → Secrets and variables → Actions
3. 点击 **New repository secret**
4. Name 填：`CHINA_UNICOM_COOKIE`
5. Secret 填：你复制的 token
6. 点击 **Add secret**

---

### 第三步：启动

在仓库的 Actions 页面，点击左侧 **"中国联通自动签到"**，然后点击 **Run workflow** 手动触发一次。

之后每天自动运行，无需任何操作！

---

## ⏰ 运行时间

- 每天 **北京时间 9:30** 自动执行
- 也可随时在 Actions 页面手动触发

---

## 📁 文件结构

```
unicom-signin/
├── .github/workflows/
│   └── signin.yml      # GitHub Actions 工作流
├── login.py            # Token 获取工具
├── README.md           # 说明文档
└── run.sh              # 本地运行脚本
```

---

## 🔧 多账号配置

多个账号用 `@` 分隔 token：

在 Secrets 中填：`token1@token2@token3`

---

## ⚠️ 注意

- Token **不要泄露**给他人，放在 GitHub Secrets 中是安全的
- 如果某天签到失败，可能是 token 过期，重新用 `login.py` 获取
- 脚本来源：[yule153604/zglt_script](https://github.com/yule153604/zglt_script)
