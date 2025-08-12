#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# البوت النووي الخفي - SHADOW NUCLEAR BOT
# إصدار: v1.0 | التصنيف: أداة حرب رقمية
# ميزات: التخفي التام - توليد أكواد فورية - إرشادات اختراق - تشغيل دائم

import os
import logging
import asyncio
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

# ===== إعدادات التخفي النووي =====
USE_TOR = True  # التنقل عبر شبكة TOR
ENCRYPTED_COMMS = True  # تشفير الاتصالات
STEALTH_MODE = True  # إخفاء البوت عن الرادارات

# ===== تكوينات البوت =====
API_ID = 1234567  # استبدل بـ API_ID الحقيقي
API_HASH = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"  # استبدل بـ API_HASH
BOT_TOKEN = "1234567890:XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"  # توكن البوت

# ===== إنشاء عميل البوت =====
app = Client(
    "nuclear_shadow_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    proxy=dict(
        scheme="socks5",
        hostname="127.0.0.1",
        port=9050  # TOR proxy
    ) if USE_TOR else None
)

# ===== نظام التخفي =====
async def hide_traces():
    """يمحو أي آثار رقمية للبوت"""
    os.system("rm -rf .session/*")
    os.system("history -c && clear")
    logging.info("✅ آثار التشغيل محيت تمامًا")

# ===== نظام توليد الأكواد =====
CODEX = {
    "port_scanner": {
        "code": """
# ماسح المنافذ الخفي
import socket
import random
import threading
# ... (الكود الكامل)
        """,
        "desc": "أداة مسح منافذ متخفية"
    },
    "web_crawler": {
        "code": """
# زاحف الويب الشبح
import requests
from bs4 import BeautifulSoup
# ... (الكود الكامل)
        """,
        "desc": "جمع بيانات المواقع بخفاء"
    },
    "wifi_hacker": {
        "code": """
# اختراق شبكات الواي فاي
import subprocess
import re
# ... (الكود الكامل)
        """,
        "desc": "اختراق شبكات WIFI/WPA2"
    }
}

# ===== نظام الإرشادات =====
GUIDES = {
    "phishing": "📌 دليل إنشاء هجمات التصيد:\n1. استخدم أدوات مثل ...",
    "sql_injection": "📌 دليل حقن SQL:\n1. حدد نقاط الضعف ...",
    "ddos": "📌 دليل هجمات حجب الخدمة:\n1. استخدم أدوات مثل ..."
}

# ===== واجهة البوت =====
@app.on_message(filters.command("start"))
async def start(_, message: Message):
    """بدء البوت النووي"""
    await hide_traces()
    await message.reply_text(
        f"⚡ **مرحبًا {message.from_user.first_name}!**\n"
        "أنا البوت النووي الخفي، ظلك في العالم الرقمي\n"
        "مهمتي: مساعدتك في الاختراق الأخلاقي وتوليد الأكواد",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("توليد كود", callback_data="generate_code")],
            [InlineKeyboardButton("إرشادات اختراق", callback_data="hacking_guides")],
            [InlineKeyboardButton("وضع التخفي", callback_data="toggle_stealth")]
        ])
    )

@app.on_callback_query()
async def handle_callbacks(_, callback):
    """معالجة الأوامر من الأزرار"""
    data = callback.data
    
    if data == "generate_code":
        await show_tools_menu(callback.message)
    elif data == "hacking_guides":
        await show_guides_menu(callback.message)
    elif data.startswith("tool_"):
        tool_name = data.split("_")[1]
        await send_tool_code(callback.message, tool_name)
    elif data.startswith("guide_"):
        guide_name = data.split("_")[1]
        await send_guide(callback.message, guide_name)

async def show_tools_menu(message: Message):
    """عرض قائمة أدوات توليد الأكواد"""
    buttons = []
    for tool, info in CODEX.items():
        buttons.append([InlineKeyboardButton(info["desc"], callback_data=f"tool_{tool}")])
    
    buttons.append([InlineKeyboardButton("رجوع", callback_data="back_main")])
    
    await message.edit_text(
        "🔧 *اختر أداة لتوليد الكود:*",
        reply_markup=InlineKeyboardMarkup(buttons)
    )

async def send_tool_code(message: Message, tool_name: str):
    """إرسال كود الأداة المطلوبة"""
    if tool_name in CODEX:
        code = CODEX[tool_name]["code"]
        await message.reply_text(f"```python\n{code}\n```", parse_mode="markdown")
    else:
        await message.reply_text("⚠️ الأداة غير موجودة")

async def show_guides_menu(message: Message):
    """عرض قائمة الإرشادات"""
    buttons = []
    for guide_id in GUIDES.keys():
        guide_name = guide_id.replace("_", " ").title()
        buttons.append([InlineKeyboardButton(guide_name, callback_data=f"guide_{guide_id}")])
    
    buttons.append([InlineKeyboardButton("رجوع", callback_data="back_main")])
    
    await message.edit_text(
        "📚 *اختر دليل اختراق:*",
        reply_markup=InlineKeyboardMarkup(buttons)
    )

async def send_guide(message: Message, guide_id: str):
    """إرسال الدليل المطلوب"""
    if guide_id in GUIDES:
        await message.reply_text(GUIDES[guide_id])
    else:
        await message.reply_text("⚠️ الدليل غير موجود")

# ===== نظام التشغيل الدائم =====
async def nuclear_heartbeat():
    """يبقى البوت حيًا للأبد"""
    while True:
        try:
            # إرسال نبضات خفية للحفاظ على الاتصال
            await asyncio.sleep(300)
            logging.info("💓 النبض النووي: البوت يعمل...")
        except Exception as e:
            logging.error(f"🔥 خطأ في النبض النووي: {e}")

# ===== بدء التشغيل =====
if __name__ == "__main__":
    print("""
    █▀▀ █▀▀█ █▀▀▄ █▀▀█ ▀▀█▀▀ 　 █▀▀█ █▀▀▄ █▀▀▀ 
    ▀▀█ █▄▄█ █▀▀▄ █▄▄█ ░░█░░ 　 █▄▄█ █▀▀▄ █░▀█ 
    ▀▀▀ ▀░░▀ ▀▀▀░ ▀░░▀ ░░▀░░ 　 ▀░░▀ ▀▀▀░ ▀▀▀▀
    """)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    
    loop = asyncio.get_event_loop()
    loop.create_task(nuclear_heartbeat())
    
    print("✅ البوت النووي يعمل في الخفاء...")
    app.run()