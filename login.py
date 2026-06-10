# -*- coding: utf-8 -*-
"""
中国联通 Token 获取脚本
运行此脚本获取 token_online，用于后续自动签到
"""

import base64
import random
import string
import time
import requests
from Crypto.Cipher import PKCS1_v1_5
from Crypto.PublicKey import RSA

# ========== 在这里填写你的信息 ==========
Mobile = "你的手机号"      # 例如: "13812345678"
SMS_code = "验证码"        # 短信收到的验证码
# ======================================

PUBLIC_KEY_PEM = """-----BEGIN PUBLIC KEY-----
MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQDc+CZK9bBA9IU+gZUOc6FUGu7y
O9WpTNB0PzmgFBh96Mg1WrovD1oqZ+eIF4LjvxKXGOdI79JRdve9NPhQo07+uqGQ
gE4imwNnRx7PFtCRryiIEcUoavuNtuRVoBAm6qdB0SrctgaqGfLgKvZHOnwTjyNq
jBUxzMeQlEC2czEMSwIDAQAB
-----END PUBLIC KEY-----"""

APP_ID = "44fd964cef7a8ced082d577f9b8d6b2e3daf2d185b29d748dd8791c26c546acaca04979638b8d4176617563d84612af8af76e84f1178a8b314fa281074bae2e90cdec16ddbfb5067d088cfbf97d9e18f48f109fc30feb6fb2399bc25aef9b644"


def rsa_encrypt(content):
    """RSA 加密"""
    try:
        text = str(content) + "".join(random.choices(string.ascii_letters + string.digits, k=6))
        encrypted = PKCS1_v1_5.new(RSA.importKey(PUBLIC_KEY_PEM)).encrypt(text.encode("utf-8"))
        return base64.b64encode(encrypted).decode("utf-8")
    except Exception:
        return None


def login_unicom(mobile, sms_code):
    """
    登录中国联通，获取 token_online
    返回: token_online 字符串
    """
    enc_mobile = rsa_encrypt(mobile)
    enc_pwd = rsa_encrypt(sms_code)

    if not enc_mobile or not enc_pwd:
        print("❌ 加密失败，请重试")
        return None

    headers = {
        "Host": "loginxhm.10010.com",
        "Accept": "*/*",
        "Content-Type": "application/x-www-form-urlencoded",
        "Connection": "keep-alive",
        "User-Agent": "ChinaUnicom4.x/12.8.1 (com.chinaunicom.mobilebusiness; build:11; iOS 16.6.0) Alamofire/4.7.3 unicom{version:iphone_c@12.0801}",
        "Accept-Language": "zh-Hans-US;q=1.0, en-US;q=0.9",
        "Accept-Encoding": "gzip;q=1.0, compress;q=0.5",
    }

    data = {
        "mobile": enc_mobile,
        "password": enc_pwd,
        "keyVersion": "2",
        "reqtime": time.strftime("%Y-%m-%d %H:%M:%S"),
        "loginStyle": "0",
        "isFirstInstall": "0",
        "appId": APP_ID,
        "deviceOS": "16.6",
        "deviceCode": "F2D25EE0-DEAD-483F-ADF6-E6434DF72F5F",
        "pip": "192.168.1.101",
        "version": "iphone_c@12.0801",
        "netWay": "wifi",
        "deviceModel": "iPhone14,6",
        "deviceBrand": "iPhone",
        "simCount": "1",
    }

    try:
        resp = requests.post(
            "https://loginxhm.10010.com/mobileService/radomLogin.htm",
            data=data,
            headers=headers,
            timeout=10,
        )
        result = resp.json()

        if result.get("code") == "0":
            token = result.get("token_online")
            if token:
                print("=" * 60)
                print("✅ 登录成功！")
                print("=" * 60)
                print()
                print("📋 你的 token_online (复制下面这行):")
                print()
                print(token)
                print()
                print("=" * 60)
                print("请保存好这个 token，用于后续自动签到脚本")
                print("=" * 60)
                return token

        print(f"❌ 登录失败: {result}")
        return None

    except Exception as e:
        print(f"❌ 网络异常: {e}")
        return None


if __name__ == "__main__":
    print("=" * 60)
    print("  中国联通 Token 获取工具")
    print("=" * 60)
    print()
    print(f"当前手机号: {Mobile}")
    print(f"当前验证码: {SMS_code}")
    print()
    print("请确认上面信息正确后，程序将自动执行")
    print()

    token = login_unicom(Mobile, SMS_code)

    if token:
        print(f"\n✅ Token 获取成功！长度: {len(token)} 字符")
    else:
        print("\n❌ Token 获取失败，请检查手机号和验证码是否正确")
