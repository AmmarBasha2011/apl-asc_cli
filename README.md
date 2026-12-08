# مكتبة asc_cli للغة APL

مكتبة asc_cli للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `asc_cli`.

## التثبيت

```
عمار مكتبة تحميل asc_cli
```

أو من داخل مشروعك:

```apl
استورد asc_cli
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `asc_cli`، فلازم تكون متسطبة:

```
pip install asc-cli
```

## الكلمات اللي بتضيفها

**86 عنصراً عربياً** (الدوال: 75، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسك_كلي_إعداد_ستشيما_جينيرات_يكسامبل_إعداد` | `asc_cli.config.schema.generate_example_config` | دالة |
| `اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_إعداد` | `asc_cli.config.schema.SubscriptionConfig` | دالة |
| `اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود` | `asc_cli.config.schema.SubscriptionPeriod` | دالة |
| `اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود_إلى_ابي_قيمة` | `asc_cli.config.schema.SubscriptionPeriod.to_api_value` | دالة |
| `اسك_كلي_إعداد_ستشيما_سوبسكريبتيونس_إعداد` | `asc_cli.config.schema.SubscriptionsConfig` | دالة |
| `اسك_كلي_إعداد_ستشيما_سوبسكريبتيونس_إعداد_إلى_يامل` | `asc_cli.config.schema.SubscriptionsConfig.to_yaml` | دالة |
| `اسك_كلي_إعداد_ستشيما_سوبسكريبتيونس_إعداد_اكتب_جسون_ستشيما` | `asc_cli.config.schema.SubscriptionsConfig.write_json_schema` | دالة |
| `اسك_كلي_إعداد_ستشيما_سوبسكريبتيونس_إعداد_جينيرات_جسون_ستشيما` | `asc_cli.config.schema.SubscriptionsConfig.generate_json_schema` | دالة |
| `اسك_كلي_إعداد_ستشيما_سوبسكريبتيونس_إعداد_فروم_يامل` | `asc_cli.config.schema.SubscriptionsConfig.from_yaml` | دالة |
| `اسك_كلي_إعداد_ستشيما_وفير_نوع` | `asc_cli.config.schema.OfferType` | دالة |
| `اسك_كلي_إعداد_ستشيما_ينترودوكتوري_وفير` | `asc_cli.config.schema.IntroductoryOffer` | دالة |
| `اسك_كلي_إعداد_ستشيما_ينترودوكتوري_وفير_فاليدات_بريك_فور_نوع` | `asc_cli.config.schema.IntroductoryOffer.validate_price_for_type` | دالة |
| `اسك_كلي_إعداد_ستشيما_ينترودوكتوري_وفير_موديل_بوست_ينيت` | `asc_cli.config.schema.IntroductoryOffer.model_post_init` | دالة |
| `اسك_كلي_ابي_اوث_اوث_ماناجير` | `asc_cli.api.auth.AuthManager` | دالة |
| `اسك_كلي_ابي_اوث_اوث_ماناجير_اوتو` | `asc_cli.api.auth.AuthManager.auto` | دالة |
| `اسك_كلي_ابي_اوث_اوث_ماناجير_فروم_ملف` | `asc_cli.api.auth.AuthManager.from_file` | دالة |
| `اسك_كلي_ابي_اوث_اوث_ماناجير_فروم_ينف` | `asc_cli.api.auth.AuthManager.from_env` | دالة |
| `اسك_كلي_ابي_اوث_اوثينتيكاتيون_خطأ` | `asc_cli.api.auth.AuthenticationError` | دالة |
| `اسك_كلي_ابي_اوث_كريدينتيالس` | `asc_cli.api.auth.Credentials` | دالة |
| `اسك_كلي_ابي_اوث_كريدينتيالس_ساف` | `asc_cli.api.auth.Credentials.save` | دالة |
| `اسك_كلي_ابي_اوث_كريدينتيالس_فروم_ملف` | `asc_cli.api.auth.Credentials.from_file` | دالة |
| `اسك_كلي_ابي_اوث_كريدينتيالس_فروم_ينف` | `asc_cli.api.auth.Credentials.from_env` | دالة |
| `اسك_كلي_ابي_كلينت_API_خطأ` | `asc_cli.api.client.APIError` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت` | `asc_cli.api.client.AppStoreConnectClient` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_أغلق` | `asc_cli.api.client.AppStoreConnectClient.close` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_إنشاء_سوبسكريبتيون_بريك` | `asc_cli.api.client.AppStoreConnectClient.create_subscription_price` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_إنشاء_ينترودوكتوري_وفير` | `asc_cli.api.client.AppStoreConnectClient.create_introductory_offer` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_احذف` | `asc_cli.api.client.AppStoreConnectClient.delete` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_احذف_ينترودوكتوري_وفير` | `asc_cli.api.client.AppStoreConnectClient.delete_introductory_offer` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_باتش` | `asc_cli.api.client.AppStoreConnectClient.patch` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_بوست` | `asc_cli.api.client.AppStoreConnectClient.post` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_جد_بريك_بوينت_حسب_وسد` | `asc_cli.api.client.AppStoreConnectClient.find_price_point_by_usd` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_جد_يكواليزينج_بريك_بوينتس` | `asc_cli.api.client.AppStoreConnectClient.find_equalizing_price_points` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_جلب` | `asc_cli.api.client.AppStoreConnectClient.get` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_جلب_اب` | `asc_cli.api.client.AppStoreConnectClient.get_app` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_جلب_اب_حسب_يد` | `asc_cli.api.client.AppStoreConnectClient.get_app_by_id` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_جلب_سوبسكريبتيون` | `asc_cli.api.client.AppStoreConnectClient.get_subscription` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_جلب_سوبسكريبتيون_افيلابيليتي` | `asc_cli.api.client.AppStoreConnectClient.get_subscription_availability` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_ضبط_سوبسكريبتيون_افيلابيليتي` | `asc_cli.api.client.AppStoreConnectClient.set_subscription_availability` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_ابس` | `asc_cli.api.client.AppStoreConnectClient.list_apps` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_بريك_بوينتس` | `asc_cli.api.client.AppStoreConnectClient.list_price_points` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_تيريتوريس` | `asc_cli.api.client.AppStoreConnectClient.list_territories` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_سوبسكريبتيون_بريسيس` | `asc_cli.api.client.AppStoreConnectClient.list_subscription_prices` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_سوبسكريبتيون_جراوبس` | `asc_cli.api.client.AppStoreConnectClient.list_subscription_groups` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_سوبسكريبتيون_لوكاليزاتيونس` | `asc_cli.api.client.AppStoreConnectClient.list_subscription_localizations` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_سوبسكريبتيونس` | `asc_cli.api.client.AppStoreConnectClient.list_subscriptions` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_كل_بريك_بوينتس_حسب_تيريتوري` | `asc_cli.api.client.AppStoreConnectClient.list_all_price_points_by_territory` | دالة |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_ينترودوكتوري_وفيرس` | `asc_cli.api.client.AppStoreConnectClient.list_introductory_offers` | دالة |
| `اسك_كلي_كلي_فيرسيون_رد_نداء` | `asc_cli.cli.version_callback` | دالة |
| `اسك_كلي_كلي_مين` | `asc_cli.cli.main` | دالة |
| `اسك_كلي_كوماندس_ابس_اب_معلومات` | `asc_cli.commands.apps.app_info` | دالة |
| `اسك_كلي_كوماندس_ابس_قائمة_ابس` | `asc_cli.commands.apps.list_apps` | دالة |
| `اسك_كلي_كوماندس_اوث_تيست` | `asc_cli.commands.auth.test` | دالة |
| `اسك_كلي_كوماندس_اوث_ستاتوس` | `asc_cli.commands.auth.status` | دالة |
| `اسك_كلي_كوماندس_اوث_لوجاوت` | `asc_cli.commands.auth.logout` | دالة |
| `اسك_كلي_كوماندس_اوث_لوجين` | `asc_cli.commands.auth.login` | دالة |
| `اسك_كلي_كوماندس_بولك_ابلي_إعداد` | `asc_cli.commands.bulk.apply_config` | دالة |
| `اسك_كلي_كوماندس_بولك_فاليدات_إعداد` | `asc_cli.commands.bulk.validate_config` | دالة |
| `اسك_كلي_كوماندس_بولك_يكسبورت_ستشيما` | `asc_cli.commands.bulk.export_schema` | دالة |
| `اسك_كلي_كوماندس_بولك_ينيت_إعداد` | `asc_cli.commands.bulk.init_config` | دالة |
| `اسك_كلي_كوماندس_تيستفليغت_أضف_تيستير` | `asc_cli.commands.testflight.add_tester` | دالة |
| `اسك_كلي_كوماندس_تيستفليغت_إنشاء_جمّع` | `asc_cli.commands.testflight.create_group` | دالة |
| `اسك_كلي_كوماندس_تيستفليغت_احذف_تيستير` | `asc_cli.commands.testflight.remove_tester` | دالة |
| `اسك_كلي_كوماندس_تيستفليغت_انتهاء_بويلد` | `asc_cli.commands.testflight.expire_build` | دالة |
| `اسك_كلي_كوماندس_تيستفليغت_قائمة_بويلدس` | `asc_cli.commands.testflight.list_builds` | دالة |
| `اسك_كلي_كوماندس_تيستفليغت_قائمة_تيستيرس` | `asc_cli.commands.testflight.list_testers` | دالة |
| `اسك_كلي_كوماندس_تيستفليغت_قائمة_جراوبس` | `asc_cli.commands.testflight.list_groups` | دالة |
| `اسك_كلي_كوماندس_سوبسكريبتيونس_إنشاء_وفير` | `asc_cli.commands.subscriptions.create_offer` | دالة |
| `اسك_كلي_كوماندس_سوبسكريبتيونس_احذف_وفير` | `asc_cli.commands.subscriptions.delete_offer` | دالة |
| `اسك_كلي_كوماندس_سوبسكريبتيونس_بارس_دوراتيون` | `asc_cli.commands.subscriptions.parse_duration` | دالة |
| `اسك_كلي_كوماندس_سوبسكريبتيونس_تشيك_سوبسكريبتيونس` | `asc_cli.commands.subscriptions.check_subscriptions` | دالة |
| `اسك_كلي_كوماندس_سوبسكريبتيونس_ضبط_بريسينج` | `asc_cli.commands.subscriptions.set_pricing` | دالة |
| `اسك_كلي_كوماندس_سوبسكريبتيونس_قائمة_بريسينج` | `asc_cli.commands.subscriptions.list_pricing` | دالة |
| `اسك_كلي_كوماندس_سوبسكريبتيونس_قائمة_سوبسكريبتيونس` | `asc_cli.commands.subscriptions.list_subscriptions` | دالة |
| `اسك_كلي_كوماندس_سوبسكريبتيونس_قائمة_وفيرس` | `asc_cli.commands.subscriptions.list_offers` | دالة |
| `اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود_ONE_MONTH` | `asc_cli.config.schema.SubscriptionPeriod.ONE_MONTH` | ثابت |
| `اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود_ONE_WEEK` | `asc_cli.config.schema.SubscriptionPeriod.ONE_WEEK` | ثابت |
| `اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود_ONE_YEAR` | `asc_cli.config.schema.SubscriptionPeriod.ONE_YEAR` | ثابت |
| `اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود_SIX_مونثس` | `asc_cli.config.schema.SubscriptionPeriod.SIX_MONTHS` | ثابت |
| `اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود_THREE_مونثس` | `asc_cli.config.schema.SubscriptionPeriod.THREE_MONTHS` | ثابت |
| `اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود_TWO_مونثس` | `asc_cli.config.schema.SubscriptionPeriod.TWO_MONTHS` | ثابت |
| `اسك_كلي_إعداد_ستشيما_وفير_نوع_FREE_TRIAL` | `asc_cli.config.schema.OfferType.FREE_TRIAL` | ثابت |
| `اسك_كلي_إعداد_ستشيما_وفير_نوع_PAY_AS_YOU_GO` | `asc_cli.config.schema.OfferType.PAY_AS_YOU_GO` | ثابت |
| `اسك_كلي_إعداد_ستشيما_وفير_نوع_PAY_UP_FRONT` | `asc_cli.config.schema.OfferType.PAY_UP_FRONT` | ثابت |
| `اسك_كلي_إعداد_ستشيما_يكسامبل_إعداد` | `asc_cli.config.schema.EXAMPLE_CONFIG` | ثابت |
| `اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_BASE_URL` | `asc_cli.api.client.AppStoreConnectClient.BASE_URL` | ثابت |
