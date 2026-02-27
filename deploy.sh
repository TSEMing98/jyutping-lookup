#!/bin/bash

echo "🚀 粤拼查询工具 - 一键部署脚本"
echo "================================"

cd ~/Documents/python-learning

# 1. 初始化 Git
echo "📦 初始化 Git 仓库..."
git init
git add .
git commit -m "Initial commit: Jyutping lookup web app"

# 2. 创建 GitHub 仓库并推送
echo ""
echo "📤 准备推送到 GitHub..."
echo ""
echo "请选择操作方式："
echo "1) 我已有 GitHub 账号，帮我创建仓库"
echo "2) 我没有 GitHub 账号"
read -p "请输入选项 (1 或 2): " choice

if [ "$choice" = "1" ]; then
    # 检查 gh CLI
    if ! command -v gh &> /dev/null; then
        echo ""
        echo "⚠️  需要安装 GitHub CLI，正在安装..."
        curl -sL https://github.com/cli/cli/releases/download/v2.40.0/gh_2.40.0_macOS_arm64.tar.gz | tar xz
        sudo mv gh_2.40.0_macOS_arm64/bin/gh /usr/local/bin/
        rm -rf gh_2.40.0_macOS_arm64
    fi
    
    echo ""
    echo "🔐 请登录 GitHub（如果尚未登录）..."
    gh auth login
    
    echo ""
    echo "📁 创建 GitHub 仓库..."
    gh repo create jyutping-lookup --public --source=. --remote=origin --push
    
    echo ""
    echo "✅ 代码已推送到 GitHub！"
    echo ""
    echo "🌐 现在去 Render 部署："
    echo "1. 打开 https://render.com"
    echo "2. 用 GitHub 账号登录"
    echo "3. 点击 'New' -> 'Web Service'"
    echo "4. 选择 'jyutping-lookup' 仓库"
    echo "5. 点击 'Create Web Service'"
    echo ""
    echo "等待几分钟，你的网站就上线了！"
    
else
    echo ""
    echo "📝 请先注册 GitHub 账号："
    echo "   https://github.com/signup"
    echo ""
    echo "注册完成后，重新运行此脚本。"
fi

echo ""
echo "================================"
echo "🎉 完成！"
