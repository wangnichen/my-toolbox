#!/usr/bin/env python3
"""
万能工具箱 - 本地Web服务器
使用方法:
  1. 确保已安装 Python 3
  2. 双击运行此脚本，或在终端执行: python server.py
  3. 浏览器打开 http://localhost:8080 即可访问
  
  公网访问（手机等设备）:
  方案A - 使用 ngrok（推荐）:
    1. 下载 ngrok: https://ngrok.com/download
    2. 运行: ngrok http 8080
    3. ngrok 会给你一个公网URL，手机直接打开即可
    
  方案B - 使用 cloudflared:
    1. 下载: https://github.com/cloudflare/cloudflared/releases
    2. 运行: cloudflared tunnel --url http://localhost:8080
    
  方案C - 局域网访问（同一WiFi下）:
    在手机浏览器输入电脑的局域网IP:8080
    局域网IP可以通过 ipconfig (Windows) 或 ifconfig (Mac/Linux) 查看
"""

import http.server
import socketserver
import os
import signal
import sys
import socket

PORT = 8080
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    """自定义请求处理器，支持跨域和自定义目录"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)
    
    def end_headers(self):
        # 添加必要的响应头
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('X-Content-Type-Options', 'nosniff')
        super().end_headers()
    
    def log_message(self, format, *args):
        """静默日志，只打印关键信息"""
        pass  # 注释掉这行可以显示所有请求日志

def get_local_ip():
    """获取本机局域网IP"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def signal_handler(sig, frame):
    print("\n\n✋ 服务器已停止")
    sys.exit(0)

def main():
    os.chdir(DIRECTORY)
    
    signal.signal(signal.SIGINT, signal_handler)
    
    local_ip = get_local_ip()
    
    print("=" * 50)
    print("   ✦ 万能工具箱 - 本地服务器")
    print("=" * 50)
    print(f"\n   本机访问:  http://localhost:{PORT}")
    print(f"   局域网访问: http://{local_ip}:{PORT}")
    print(f"\n   📱 同一WiFi下，手机可直接访问局域网地址")
    print(f"\n   🌐 公网访问方法:")
    print(f"      1. 安装 ngrok: https://ngrok.com/download")
    print(f"      2. 运行: ngrok http {PORT}")
    print(f"      3. 使用 ngrok 提供的URL即可从外网访问")
    print(f"\n   按 Ctrl+C 停止服务器")
    print("=" * 50 + "\n")
    
    with socketserver.TCPServer(("", PORT), QuietHandler) as httpd:
        httpd.allow_reuse_address = True
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            httpd.server_close()
            print("\n✋ 服务器已停止")

if __name__ == "__main__":
    main()
