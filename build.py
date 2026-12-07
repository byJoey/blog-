"""从共享模板生成 Cloudflare 抓取的 7 个独立 HTML 页面。"""
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent
TEMPLATE = Template((ROOT / "templates/page.html").read_text(encoding="utf-8"))
STYLES = (ROOT / "templates/page.css").read_text(encoding="utf-8").rstrip()

# 文件名沿用现有 Cloudflare 配置。
PAGES = (
    ("a.html", "安全检查", "正在检查连接", "验证后继续访问。",
     "检查通常会自动完成。看到验证框时，按提示操作即可。", "CAPTCHA_BOX", False),
    ("zxdq.html", "安全检查", "此连接需要验证", "完成后即可继续。",
     "请按验证组件里的提示操作。", "CAPTCHA_BOX", True),
    ("403.html", "访问受限 · 403", "访问受限", "请使用其他国家或地区的 IP 地址重新访问。",
     "若问题仍未解决，请联系站长并提供下方的 Ray ID。", "", False),
    ("403gj.html", "区域限制 · 403", "暂时无法访问", "当前连接受区域访问规则限制。",
     "需要帮助时，请把页面下方的 Ray ID 发给站长。", "", True),
    ("429.html", "请求受限 · 429", "请求太频繁了", "稍等一会儿再试。",
     "等几分钟后，再刷新原页面。", "", False),
    ("500.html", "服务故障 · 5XX", "服务暂时不可用", "请稍后再试。",
     "如果问题一直存在，请把页面下方的 Ray ID 发给站长。", "CLOUDFLARE_ERROR_500S_BOX", True),
    ("1000.html", "连接错误 · 1XXX", "暂时无法连接", "Cloudflare 遇到了连接或配置错误。",
     "如果问题一直存在，请把页面下方的 Ray ID 发给站长。", "CLOUDFLARE_ERROR_1000S_BOX", False),
)

for name, label, title, subtitle, hint, token, region in PAGES:
    widget = ""
    if token:
        kind = "" if token == "CAPTCHA_BOX" else " jb-widget-error"
        widget = f'    <div class="jb-widget{kind}">::{token}::</div>'
    primary = ""
    if token != "CAPTCHA_BOX" and name != "429.html":
        primary = '      <a class="jb-button jb-button-primary" href="https://joeyblog.net/">返回博客首页</a>'
    html = TEMPLATE.substitute(
        styles=STYLES,
        label=escape(label),
        title=escape(title),
        subtitle=escape(subtitle),
        hint=escape(hint),
        widget=widget,
        primary=primary,
        region="      <dt>地区</dt>\n      <dd><code>::GEO::</code></dd>" if region else "",
    )
    (ROOT / name).write_text(html, encoding="utf-8")
