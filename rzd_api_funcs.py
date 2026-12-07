"""مولّد تلقائياً — مكتبة rzd_api لـ APL.

مكتبة mcp_server للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_server، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RZD_API_FUNCS = {
    "مكب_سيرفير_سيرفير_إنشاء_مكب_اب": "mcp_server.server.create_mcp_app",
    "مكب_سيرفير_سيرفير_بويلد_هتب_اب": "mcp_server.server.build_http_app",
    "مكب_سيرفير_سيرفير_بيرير_توكين_ميدليوار": "mcp_server.server.BearerTokenMiddleware",
    "مكب_سيرفير_سيرفير_جد_ستاتيونس": "mcp_server.server.find_stations",
    "مكب_سيرفير_سيرفير_جلب_ترين_افيلابيليتي": "mcp_server.server.get_train_availability",
    "مكب_سيرفير_سيرفير_جلب_راوت_ستاتيونس": "mcp_server.server.get_route_stations",
    "مكب_سيرفير_سيرفير_جلب_سيتي_ترانسبورت_هوبس": "mcp_server.server.get_city_transport_hubs",
    "مكب_سيرفير_سيرفير_جلب_كار_ستشيم": "mcp_server.server.get_car_scheme",
    "مكب_سيرفير_سيرفير_جلب_كار_يماجيس": "mcp_server.server.get_car_images",
    "مكب_سيرفير_سيرفير_جلب_كارياجيس": "mcp_server.server.get_carriages",
    "مكب_سيرفير_سيرفير_جلب_مينيمال_بريسيس": "mcp_server.server.get_minimal_prices",
    "مكب_سيرفير_سيرفير_سيرتش_تيكيتس": "mcp_server.server.search_tickets",
    "مكب_سيرفير_سيرفير_معدل_حد_ميدليوار": "mcp_server.server.RateLimitMiddleware",
    "مكب_سيرفير_سيرفير_مين": "mcp_server.server.main",
    "مكب_سيرفير_سيرياليزاتيون_سيرياليز": "mcp_server.serialization.serialize",
}

RZD_API_CONSTS = {
}

IMPORT_MODULES = ['mcp_server', 'mcp_server.serialization', 'mcp_server.server']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_server)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RZD_API_HELP = [
    "# rzd_api - مكتبة mcp_server للغة APL",
]

_RZD_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rzd_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RZD_API_CONSTS:
        return RZD_API_CONSTS[word]
    if word in RZD_API_FUNCS:
        return RZD_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RZD_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RZD_API_TOKEN.sub(_rzd_api_replace, text)
