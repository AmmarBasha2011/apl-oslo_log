"""مولّد تلقائياً — مكتبة oslo_log لـ APL.

مكتبة oslo_log للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslo_log، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLO_LOG_FUNCS = {
    "وسلو_سجل_سجل_أساس_لوجير_ادابتير": "oslo_log.log.BaseLoggerAdapter",
    "وسلو_سجل_سجل_أساس_لوجير_ادابتير_تراك": "oslo_log.log.BaseLoggerAdapter.trace",
    "وسلو_سجل_سجل_أساس_لوجير_ادابتير_وارن": "oslo_log.log.BaseLoggerAdapter.warn",
    "وسلو_سجل_سجل_تيمبيست_ضبط_سجل_ملف": "oslo_log.log.tempest_set_log_file",
    "وسلو_سجل_سجل_جلب_افتراضي_سجل_ليفيلس": "oslo_log.log.get_default_log_levels",
    "وسلو_سجل_سجل_جلب_لوجير": "oslo_log.log.getLogger",
    "وسلو_سجل_سجل_جلب_لوجيرس": "oslo_log.log.get_loggers",
    "وسلو_سجل_سجل_ريجيستير_خيارات": "oslo_log.log.register_options",
    "وسلو_سجل_سجل_سجل_إعداد_خطأ": "oslo_log.log.LogConfigError",
    "وسلو_سجل_سجل_سيتوب": "oslo_log.log.setup",
    "وسلو_سجل_سجل_ضبط_ديفاولتس": "oslo_log.log.set_defaults",
    "وسلو_سجل_سجل_كيورد_ارجومينت_ادابتير": "oslo_log.log.KeywordArgumentAdapter",
    "وسلو_سجل_سجل_كيورد_ارجومينت_ادابتير_بروسيس": "oslo_log.log.KeywordArgumentAdapter.process",
    "وسلو_سجل_سجل_هل_ديبوج_ينابليد": "oslo_log.log.is_debug_enabled",
    "وسلو_سجل_فورماتيرس_JSON_سجل_ريكورد": "oslo_log.formatters.JSONLogRecord",
    "وسلو_سجل_فورماتيرس_JSON_فورماتير": "oslo_log.formatters.JSONFormatter",
    "وسلو_سجل_فورماتيرس_JSON_فورماتير_فورمات": "oslo_log.formatters.JSONFormatter.format",
    "وسلو_سجل_فورماتيرس_JSON_فورماتير_فورمات_استثناء": "oslo_log.formatters.JSONFormatter.formatException",
    "وسلو_سجل_فورماتيرس_فلوينت_فورماتير": "oslo_log.formatters.FluentFormatter",
    "وسلو_سجل_فورماتيرس_فلوينت_فورماتير_فورمات": "oslo_log.formatters.FluentFormatter.format",
    "وسلو_سجل_فورماتيرس_فلوينت_فورماتير_فورمات_استثناء": "oslo_log.formatters.FluentFormatter.formatException",
    "وسلو_سجل_فورماتيرس_كونتيكست_فورماتير": "oslo_log.formatters.ContextFormatter",
    "وسلو_سجل_فورماتيرس_كونتيكست_فورماتير_فورمات": "oslo_log.formatters.ContextFormatter.format",
    "وسلو_سجل_فورماتيرس_كونتيكست_فورماتير_فورمات_استثناء": "oslo_log.formatters.ContextFormatter.formatException",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد": "oslo_log.versionutils.deprecated",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_إعداد": "oslo_log.versionutils.DeprecatedConfig",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيون_وارنينج": "oslo_log.versionutils.deprecation_warning",
    "وسلو_سجل_فيرسيونوتيلس_ريبورت_ديبريكاتيد_فيتور": "oslo_log.versionutils.report_deprecated_feature",
    "وسلو_سجل_فيرسيونوتيلس_ريجيستير_خيارات": "oslo_log.versionutils.register_options",
    "وسلو_سجل_كمدس_كونفيرت_جسون_بارس_ارجس": "oslo_log.cmds.convert_json.parse_args",
    "وسلو_سجل_كمدس_كونفيرت_جسون_ريفورمات_جسون": "oslo_log.cmds.convert_json.reformat_json",
    "وسلو_سجل_كمدس_كونفيرت_جسون_كولوريس": "oslo_log.cmds.convert_json.colorise",
    "وسلو_سجل_كمدس_كونفيرت_جسون_كونسول_فورمات": "oslo_log.cmds.convert_json.console_format",
    "وسلو_سجل_كمدس_كونفيرت_جسون_مين": "oslo_log.cmds.convert_json.main",
    "وسلو_سجل_كمدس_كونفيرت_جسون_وارن": "oslo_log.cmds.convert_json.warn",
    "وسلو_سجل_معدل_حد_ونينستال_صفّي": "oslo_log.rate_limit.uninstall_filter",
    "وسلو_سجل_معدل_حد_ينستال_صفّي": "oslo_log.rate_limit.install_filter",
    "وسلو_سجل_هاندليرس_OS_جاورنال_هاندلير": "oslo_log.handlers.OSJournalHandler",
    "وسلو_سجل_هاندليرس_OS_جاورنال_هاندلير_يميت": "oslo_log.handlers.OSJournalHandler.emit",
    "وسلو_سجل_هاندليرس_OS_سيس_سجل_هاندلير": "oslo_log.handlers.OSSysLogHandler",
    "وسلو_سجل_هاندليرس_OS_سيس_سجل_هاندلير_يميت": "oslo_log.handlers.OSSysLogHandler.emit",
    "وسلو_سجل_هاندليرس_كولور_هاندلير": "oslo_log.handlers.ColorHandler",
    "وسلو_سجل_هاندليرس_كولور_هاندلير_فورمات": "oslo_log.handlers.ColorHandler.format",
    "وسلو_سجل_هيلبيرس_سجل_ميثود_استدعاء": "oslo_log.helpers.log_method_call",
}

OSLO_LOG_CONSTS = {
    "وسلو_سجل_سجل_DEBUG": "oslo_log.log.DEBUG",
    "وسلو_سجل_سجل_ERROR": "oslo_log.log.ERROR",
    "وسلو_سجل_سجل_FATAL": "oslo_log.log.FATAL",
    "وسلو_سجل_سجل_INFO": "oslo_log.log.INFO",
    "وسلو_سجل_سجل_TRACE": "oslo_log.log.TRACE",
    "وسلو_سجل_سجل_TYPE_تشيكينج": "oslo_log.log.TYPE_CHECKING",
    "وسلو_سجل_سجل_WARN": "oslo_log.log.WARN",
    "وسلو_سجل_سجل_كريتيكال": "oslo_log.log.CRITICAL",
    "وسلو_سجل_سجل_نوتسيت": "oslo_log.log.NOTSET",
    "وسلو_سجل_سجل_وارنينج": "oslo_log.log.WARNING",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_EPOXY": "oslo_log.versionutils.deprecated.EPOXY",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_INDRI": "oslo_log.versionutils.deprecated.INDRI",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_JUNO": "oslo_log.versionutils.deprecated.JUNO",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_KILO": "oslo_log.versionutils.deprecated.KILO",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_OCATA": "oslo_log.versionutils.deprecated.OCATA",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_PIKE": "oslo_log.versionutils.deprecated.PIKE",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_ROCKY": "oslo_log.versionutils.deprecated.ROCKY",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_STEIN": "oslo_log.versionutils.deprecated.STEIN",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_TRAIN": "oslo_log.versionutils.deprecated.TRAIN",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_XENA": "oslo_log.versionutils.deprecated.XENA",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_YOGA": "oslo_log.versionutils.deprecated.YOGA",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_ZED": "oslo_log.versionutils.deprecated.ZED",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_انتيلوب": "oslo_log.versionutils.deprecated.ANTELOPE",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_بوبكات": "oslo_log.versionutils.deprecated.BOBCAT",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_جازباتشو": "oslo_log.versionutils.deprecated.GAZPACHO",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_جريزلي": "oslo_log.versionutils.deprecated.GRIZZLY",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_دالماتيان": "oslo_log.versionutils.deprecated.DALMATIAN",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_فلامينجو": "oslo_log.versionutils.deprecated.FLAMINGO",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_فولسوم": "oslo_log.versionutils.deprecated.FOLSOM",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_فيكتوريا": "oslo_log.versionutils.deprecated.VICTORIA",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_كاراكال": "oslo_log.versionutils.deprecated.CARACAL",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_كوينس": "oslo_log.versionutils.deprecated.QUEENS",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_ليبيرتي": "oslo_log.versionutils.deprecated.LIBERTY",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_ميتاكا": "oslo_log.versionutils.deprecated.MITAKA",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_نيوتون": "oslo_log.versionutils.deprecated.NEWTON",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_هافانا": "oslo_log.versionutils.deprecated.HAVANA",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_هيبيسكوس": "oslo_log.versionutils.deprecated.HIBISCUS",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_والابي": "oslo_log.versionutils.deprecated.WALLABY",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_وسوري": "oslo_log.versionutils.deprecated.USSURI",
    "وسلو_سجل_فيرسيونوتيلس_ديبريكاتيد_يسيهاوس": "oslo_log.versionutils.deprecated.ICEHOUSE",
    "وسلو_سجل_كمدس_كونفيرت_جسون_افتراضي_LEVEL_KEY": "oslo_log.cmds.convert_json.DEFAULT_LEVEL_KEY",
    "وسلو_سجل_كمدس_كونفيرت_جسون_افتراضي_تراسيباك_KEY": "oslo_log.cmds.convert_json.DEFAULT_TRACEBACK_KEY",
    "وسلو_سجل_هاندليرس_TYPE_تشيكينج": "oslo_log.handlers.TYPE_CHECKING",
}

IMPORT_MODULES = ['oslo_log', 'oslo_log.cmds.convert_json', 'oslo_log.formatters', 'oslo_log.handlers', 'oslo_log.helpers', 'oslo_log.log', 'oslo_log.rate_limit', 'oslo_log.versionutils']
IMPORT_CHECK = r"(?<![\w.])(?:oslo_log)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLO_LOG_HELP = [
    "# oslo_log - مكتبة oslo_log للغة APL",
]

_OSLO_LOG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslo_log_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLO_LOG_CONSTS:
        return OSLO_LOG_CONSTS[word]
    if word in OSLO_LOG_FUNCS:
        return OSLO_LOG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLO_LOG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLO_LOG_TOKEN.sub(_oslo_log_replace, text)
