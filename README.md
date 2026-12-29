Last updated: 2026-12-07

# مكتبة rzd_api للغة APL

مكتبة mcp_server للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mcp_server`.

## التثبيت

```
عمار مكتبة تحميل rzd_api
```

أو من داخل مشروعك:

```apl
استورد mcp_server
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mcp_server`، فلازم تكون متسطبة:

```
pip install rzd-api
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 15، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكب_سيرفير_سيرفير_إنشاء_مكب_اب` | `mcp_server.server.create_mcp_app` | دالة |
| `مكب_سيرفير_سيرفير_بويلد_هتب_اب` | `mcp_server.server.build_http_app` | دالة |
| `مكب_سيرفير_سيرفير_بيرير_توكين_ميدليوار` | `mcp_server.server.BearerTokenMiddleware` | دالة |
| `مكب_سيرفير_سيرفير_جد_ستاتيونس` | `mcp_server.server.find_stations` | دالة |
| `مكب_سيرفير_سيرفير_جلب_ترين_افيلابيليتي` | `mcp_server.server.get_train_availability` | دالة |
| `مكب_سيرفير_سيرفير_جلب_راوت_ستاتيونس` | `mcp_server.server.get_route_stations` | دالة |
| `مكب_سيرفير_سيرفير_جلب_سيتي_ترانسبورت_هوبس` | `mcp_server.server.get_city_transport_hubs` | دالة |
| `مكب_سيرفير_سيرفير_جلب_كار_ستشيم` | `mcp_server.server.get_car_scheme` | دالة |
| `مكب_سيرفير_سيرفير_جلب_كار_يماجيس` | `mcp_server.server.get_car_images` | دالة |
| `مكب_سيرفير_سيرفير_جلب_كارياجيس` | `mcp_server.server.get_carriages` | دالة |
| `مكب_سيرفير_سيرفير_جلب_مينيمال_بريسيس` | `mcp_server.server.get_minimal_prices` | دالة |
| `مكب_سيرفير_سيرفير_سيرتش_تيكيتس` | `mcp_server.server.search_tickets` | دالة |
| `مكب_سيرفير_سيرفير_معدل_حد_ميدليوار` | `mcp_server.server.RateLimitMiddleware` | دالة |
| `مكب_سيرفير_سيرفير_مين` | `mcp_server.server.main` | دالة |
| `مكب_سيرفير_سيرياليزاتيون_سيرياليز` | `mcp_server.serialization.serialize` | دالة |
