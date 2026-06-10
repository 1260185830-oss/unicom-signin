#!/bin/bash
# =============================================
#  中国联通自动签到 - 一键运行脚本
#  使用方法: bash run.sh 你的token
# =============================================

if [ -z "$1" ]; then
    echo "============================================"
    echo "  中国联通自动签到脚本"
    echo "============================================"
    echo ""
    echo "使用方法："
    echo "  bash run.sh 你的token"
    echo ""
    echo "第一次使用？先获取 token："
    echo "  python3 login.py"
    echo ""
    exit 1
fi

TOKEN="$1"
SCRIPT="中国联通.py"

echo "🚀 开始运行联通签到..."
echo ""

# 设置环境变量
export chinaUnicomCookie="$TOKEN"

# 检查脚本文件是否存在
if [ ! -f "$SCRIPT" ]; then
    echo "📥 首次运行，正在下载签到脚本..."
    curl -sL -o "$SCRIPT" "https://raw.githubusercontent.com/yule153604/zglt_script/main/中国联通.py"
    if [ $? -ne 0 ]; then
        echo "❌ 下载失败，请检查网络连接"
        exit 1
    fi
    echo "✅ 脚本下载完成"
fi

# 运行签到脚本
python3 "$SCRIPT"

echo ""
echo "✅ 签到完成！"
