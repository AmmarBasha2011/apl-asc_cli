"""مولّد تلقائياً — مكتبة asc_cli لـ APL.

مكتبة asc_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asc_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASC_CLI_FUNCS = {
    "اسك_كلي_إعداد_ستشيما_جينيرات_يكسامبل_إعداد": "asc_cli.config.schema.generate_example_config",
    "اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_إعداد": "asc_cli.config.schema.SubscriptionConfig",
    "اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود": "asc_cli.config.schema.SubscriptionPeriod",
    "اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود_إلى_ابي_قيمة": "asc_cli.config.schema.SubscriptionPeriod.to_api_value",
    "اسك_كلي_إعداد_ستشيما_سوبسكريبتيونس_إعداد": "asc_cli.config.schema.SubscriptionsConfig",
    "اسك_كلي_إعداد_ستشيما_سوبسكريبتيونس_إعداد_إلى_يامل": "asc_cli.config.schema.SubscriptionsConfig.to_yaml",
    "اسك_كلي_إعداد_ستشيما_سوبسكريبتيونس_إعداد_اكتب_جسون_ستشيما": "asc_cli.config.schema.SubscriptionsConfig.write_json_schema",
    "اسك_كلي_إعداد_ستشيما_سوبسكريبتيونس_إعداد_جينيرات_جسون_ستشيما": "asc_cli.config.schema.SubscriptionsConfig.generate_json_schema",
    "اسك_كلي_إعداد_ستشيما_سوبسكريبتيونس_إعداد_فروم_يامل": "asc_cli.config.schema.SubscriptionsConfig.from_yaml",
    "اسك_كلي_إعداد_ستشيما_وفير_نوع": "asc_cli.config.schema.OfferType",
    "اسك_كلي_إعداد_ستشيما_ينترودوكتوري_وفير": "asc_cli.config.schema.IntroductoryOffer",
    "اسك_كلي_إعداد_ستشيما_ينترودوكتوري_وفير_فاليدات_بريك_فور_نوع": "asc_cli.config.schema.IntroductoryOffer.validate_price_for_type",
    "اسك_كلي_إعداد_ستشيما_ينترودوكتوري_وفير_موديل_بوست_ينيت": "asc_cli.config.schema.IntroductoryOffer.model_post_init",
    "اسك_كلي_ابي_اوث_اوث_ماناجير": "asc_cli.api.auth.AuthManager",
    "اسك_كلي_ابي_اوث_اوث_ماناجير_اوتو": "asc_cli.api.auth.AuthManager.auto",
    "اسك_كلي_ابي_اوث_اوث_ماناجير_فروم_ملف": "asc_cli.api.auth.AuthManager.from_file",
    "اسك_كلي_ابي_اوث_اوث_ماناجير_فروم_ينف": "asc_cli.api.auth.AuthManager.from_env",
    "اسك_كلي_ابي_اوث_اوثينتيكاتيون_خطأ": "asc_cli.api.auth.AuthenticationError",
    "اسك_كلي_ابي_اوث_كريدينتيالس": "asc_cli.api.auth.Credentials",
    "اسك_كلي_ابي_اوث_كريدينتيالس_ساف": "asc_cli.api.auth.Credentials.save",
    "اسك_كلي_ابي_اوث_كريدينتيالس_فروم_ملف": "asc_cli.api.auth.Credentials.from_file",
    "اسك_كلي_ابي_اوث_كريدينتيالس_فروم_ينف": "asc_cli.api.auth.Credentials.from_env",
    "اسك_كلي_ابي_كلينت_API_خطأ": "asc_cli.api.client.APIError",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت": "asc_cli.api.client.AppStoreConnectClient",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_أغلق": "asc_cli.api.client.AppStoreConnectClient.close",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_إنشاء_سوبسكريبتيون_بريك": "asc_cli.api.client.AppStoreConnectClient.create_subscription_price",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_إنشاء_ينترودوكتوري_وفير": "asc_cli.api.client.AppStoreConnectClient.create_introductory_offer",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_احذف": "asc_cli.api.client.AppStoreConnectClient.delete",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_احذف_ينترودوكتوري_وفير": "asc_cli.api.client.AppStoreConnectClient.delete_introductory_offer",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_باتش": "asc_cli.api.client.AppStoreConnectClient.patch",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_بوست": "asc_cli.api.client.AppStoreConnectClient.post",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_جد_بريك_بوينت_حسب_وسد": "asc_cli.api.client.AppStoreConnectClient.find_price_point_by_usd",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_جد_يكواليزينج_بريك_بوينتس": "asc_cli.api.client.AppStoreConnectClient.find_equalizing_price_points",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_جلب": "asc_cli.api.client.AppStoreConnectClient.get",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_جلب_اب": "asc_cli.api.client.AppStoreConnectClient.get_app",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_جلب_اب_حسب_يد": "asc_cli.api.client.AppStoreConnectClient.get_app_by_id",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_جلب_سوبسكريبتيون": "asc_cli.api.client.AppStoreConnectClient.get_subscription",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_جلب_سوبسكريبتيون_افيلابيليتي": "asc_cli.api.client.AppStoreConnectClient.get_subscription_availability",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_ضبط_سوبسكريبتيون_افيلابيليتي": "asc_cli.api.client.AppStoreConnectClient.set_subscription_availability",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_ابس": "asc_cli.api.client.AppStoreConnectClient.list_apps",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_بريك_بوينتس": "asc_cli.api.client.AppStoreConnectClient.list_price_points",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_تيريتوريس": "asc_cli.api.client.AppStoreConnectClient.list_territories",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_سوبسكريبتيون_بريسيس": "asc_cli.api.client.AppStoreConnectClient.list_subscription_prices",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_سوبسكريبتيون_جراوبس": "asc_cli.api.client.AppStoreConnectClient.list_subscription_groups",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_سوبسكريبتيون_لوكاليزاتيونس": "asc_cli.api.client.AppStoreConnectClient.list_subscription_localizations",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_سوبسكريبتيونس": "asc_cli.api.client.AppStoreConnectClient.list_subscriptions",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_كل_بريك_بوينتس_حسب_تيريتوري": "asc_cli.api.client.AppStoreConnectClient.list_all_price_points_by_territory",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_قائمة_ينترودوكتوري_وفيرس": "asc_cli.api.client.AppStoreConnectClient.list_introductory_offers",
    "اسك_كلي_كلي_فيرسيون_رد_نداء": "asc_cli.cli.version_callback",
    "اسك_كلي_كلي_مين": "asc_cli.cli.main",
    "اسك_كلي_كوماندس_ابس_اب_معلومات": "asc_cli.commands.apps.app_info",
    "اسك_كلي_كوماندس_ابس_قائمة_ابس": "asc_cli.commands.apps.list_apps",
    "اسك_كلي_كوماندس_اوث_تيست": "asc_cli.commands.auth.test",
    "اسك_كلي_كوماندس_اوث_ستاتوس": "asc_cli.commands.auth.status",
    "اسك_كلي_كوماندس_اوث_لوجاوت": "asc_cli.commands.auth.logout",
    "اسك_كلي_كوماندس_اوث_لوجين": "asc_cli.commands.auth.login",
    "اسك_كلي_كوماندس_بولك_ابلي_إعداد": "asc_cli.commands.bulk.apply_config",
    "اسك_كلي_كوماندس_بولك_فاليدات_إعداد": "asc_cli.commands.bulk.validate_config",
    "اسك_كلي_كوماندس_بولك_يكسبورت_ستشيما": "asc_cli.commands.bulk.export_schema",
    "اسك_كلي_كوماندس_بولك_ينيت_إعداد": "asc_cli.commands.bulk.init_config",
    "اسك_كلي_كوماندس_تيستفليغت_أضف_تيستير": "asc_cli.commands.testflight.add_tester",
    "اسك_كلي_كوماندس_تيستفليغت_إنشاء_جمّع": "asc_cli.commands.testflight.create_group",
    "اسك_كلي_كوماندس_تيستفليغت_احذف_تيستير": "asc_cli.commands.testflight.remove_tester",
    "اسك_كلي_كوماندس_تيستفليغت_انتهاء_بويلد": "asc_cli.commands.testflight.expire_build",
    "اسك_كلي_كوماندس_تيستفليغت_قائمة_بويلدس": "asc_cli.commands.testflight.list_builds",
    "اسك_كلي_كوماندس_تيستفليغت_قائمة_تيستيرس": "asc_cli.commands.testflight.list_testers",
    "اسك_كلي_كوماندس_تيستفليغت_قائمة_جراوبس": "asc_cli.commands.testflight.list_groups",
    "اسك_كلي_كوماندس_سوبسكريبتيونس_إنشاء_وفير": "asc_cli.commands.subscriptions.create_offer",
    "اسك_كلي_كوماندس_سوبسكريبتيونس_احذف_وفير": "asc_cli.commands.subscriptions.delete_offer",
    "اسك_كلي_كوماندس_سوبسكريبتيونس_بارس_دوراتيون": "asc_cli.commands.subscriptions.parse_duration",
    "اسك_كلي_كوماندس_سوبسكريبتيونس_تشيك_سوبسكريبتيونس": "asc_cli.commands.subscriptions.check_subscriptions",
    "اسك_كلي_كوماندس_سوبسكريبتيونس_ضبط_بريسينج": "asc_cli.commands.subscriptions.set_pricing",
    "اسك_كلي_كوماندس_سوبسكريبتيونس_قائمة_بريسينج": "asc_cli.commands.subscriptions.list_pricing",
    "اسك_كلي_كوماندس_سوبسكريبتيونس_قائمة_سوبسكريبتيونس": "asc_cli.commands.subscriptions.list_subscriptions",
    "اسك_كلي_كوماندس_سوبسكريبتيونس_قائمة_وفيرس": "asc_cli.commands.subscriptions.list_offers",
}

ASC_CLI_CONSTS = {
    "اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود_ONE_MONTH": "asc_cli.config.schema.SubscriptionPeriod.ONE_MONTH",
    "اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود_ONE_WEEK": "asc_cli.config.schema.SubscriptionPeriod.ONE_WEEK",
    "اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود_ONE_YEAR": "asc_cli.config.schema.SubscriptionPeriod.ONE_YEAR",
    "اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود_SIX_مونثس": "asc_cli.config.schema.SubscriptionPeriod.SIX_MONTHS",
    "اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود_THREE_مونثس": "asc_cli.config.schema.SubscriptionPeriod.THREE_MONTHS",
    "اسك_كلي_إعداد_ستشيما_سوبسكريبتيون_بيريود_TWO_مونثس": "asc_cli.config.schema.SubscriptionPeriod.TWO_MONTHS",
    "اسك_كلي_إعداد_ستشيما_وفير_نوع_FREE_TRIAL": "asc_cli.config.schema.OfferType.FREE_TRIAL",
    "اسك_كلي_إعداد_ستشيما_وفير_نوع_PAY_AS_YOU_GO": "asc_cli.config.schema.OfferType.PAY_AS_YOU_GO",
    "اسك_كلي_إعداد_ستشيما_وفير_نوع_PAY_UP_FRONT": "asc_cli.config.schema.OfferType.PAY_UP_FRONT",
    "اسك_كلي_إعداد_ستشيما_يكسامبل_إعداد": "asc_cli.config.schema.EXAMPLE_CONFIG",
    "اسك_كلي_ابي_كلينت_اب_ستور_كونيكت_كلينت_BASE_URL": "asc_cli.api.client.AppStoreConnectClient.BASE_URL",
}

IMPORT_MODULES = ['asc_cli', 'asc_cli.api.auth', 'asc_cli.api.client', 'asc_cli.cli', 'asc_cli.commands.apps', 'asc_cli.commands.auth', 'asc_cli.commands.bulk', 'asc_cli.commands.subscriptions', 'asc_cli.commands.testflight', 'asc_cli.config.schema']
IMPORT_CHECK = r"(?<![\w.])(?:asc_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASC_CLI_HELP = [
    "# asc_cli - مكتبة asc_cli للغة APL",
]

_ASC_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asc_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASC_CLI_CONSTS:
        return ASC_CLI_CONSTS[word]
    if word in ASC_CLI_FUNCS:
        return ASC_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASC_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASC_CLI_TOKEN.sub(_asc_cli_replace, text)
