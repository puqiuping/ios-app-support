#!/usr/bin/env python3
"""生成iOS App的隐私政策和技术支持页面"""

import sys
import os
from datetime import date

DEFAULT_EMAIL = "puxiaoping@qq.com"
DEFAULT_NAME = "Pu QiuPing"

TEMPLATE_DIR = os.path.dirname(os.path.abspath(__file__))

def generate(app_name, app_slug, contact_email, permissions_notes="", update_date=None):
    """
    app_name: App中文名称
    app_slug: URL用的英文标识（如local-share）
    contact_email: 联系邮箱
    permissions_notes: 权限说明HTML（如：<p>本应用需要访问照片权限...</p>）
    update_date: 更新日期 YYYY-MM-DD
    """
    if update_date is None:
        update_date = date.today().isoformat()

    os.makedirs(app_slug, exist_ok=True)

    # 生成隐私政策
    with open(f"{TEMPLATE_DIR}/privacy-template.html") as f:
        privacy = f.read()
    privacy = privacy.replace("[App名称]", app_name)
    privacy = privacy.replace("2026-01-01", update_date)
    if permissions_notes:
        privacy = privacy.replace("<p>本应用不请求任何设备权限。</p>", permissions_notes)

    with open(f"{app_slug}/privacy.html", "w") as f:
        f.write(privacy)
    print(f"✔ {app_slug}/privacy.html")

    # 生成技术支持
    with open(f"{TEMPLATE_DIR}/support-template.html") as f:
        support = f.read()
    support = support.replace("[App名称]", app_name)
    support = support.replace("[请填写联系邮箱]", contact_email)

    with open(f"{app_slug}/support.html", "w") as f:
        f.write(support)
    print(f"✔ {app_slug}/support.html")


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("用法: python3 generate_pages.py <App中文名> <slug> <邮箱> [权限说明]")
        print("示例: python3 generate_pages.py '我的相册' my-album app@example.com '照片权限说明'")
        sys.exit(1)

    generate(
        app_name=sys.argv[1],
        app_slug=sys.argv[2],
        contact_email=sys.argv[3],
        permissions_notes=sys.argv[4] if len(sys.argv) > 4 else ""
    )