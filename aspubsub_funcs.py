"""مولّد تلقائياً — مكتبة aspubsub لـ APL.

مكتبة aspubsub للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aspubsub، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASPUBSUB_FUNCS = {
    "اسبوبسوب_اسبوبسوب_تشانيل_ور_باتيرن_نوت_فاوند": "aspubsub.aspubsub.ChannelOrPatternNotFound",
    "اسبوبسوب_اسبوبسوب_جينيرال_بوربوس_بوب_سوب_ماناجير": "aspubsub.aspubsub.GeneralPurposePubSubManager",
    "اسبوبسوب_اسبوبسوب_جينيرال_بوربوس_بوب_سوب_ماناجير_بوبليش": "aspubsub.aspubsub.GeneralPurposePubSubManager.publish",
    "اسبوبسوب_اسبوبسوب_جينيرال_بوربوس_بوب_سوب_ماناجير_ديسباتش_ميساج": "aspubsub.aspubsub.GeneralPurposePubSubManager.dispatch_message",
    "اسبوبسوب_اسبوبسوب_جينيرال_بوربوس_بوب_سوب_ماناجير_ديسكونيكت": "aspubsub.aspubsub.GeneralPurposePubSubManager.disconnect",
    "اسبوبسوب_اسبوبسوب_جينيرال_بوربوس_بوب_سوب_ماناجير_سوبسكريب": "aspubsub.aspubsub.GeneralPurposePubSubManager.subscribe",
    "اسبوبسوب_اسبوبسوب_جينيرال_بوربوس_بوب_سوب_ماناجير_سيند_إلى_كلينت": "aspubsub.aspubsub.GeneralPurposePubSubManager.send_to_client",
    "اسبوبسوب_اسبوبسوب_جينيرال_بوربوس_بوب_سوب_ماناجير_كلينوب": "aspubsub.aspubsub.GeneralPurposePubSubManager.cleanup",
    "اسبوبسوب_اسبوبسوب_جينيرال_بوربوس_بوب_سوب_ماناجير_ونسوبسكريب": "aspubsub.aspubsub.GeneralPurposePubSubManager.unsubscribe",
    "اسبوبسوب_اسبوبسوب_جينيرال_بوربوس_بوب_سوب_ماناجير_ينيتياليز": "aspubsub.aspubsub.GeneralPurposePubSubManager.initialize",
    "اسبوبسوب_اسبوبسوب_دومب_برودكاستير": "aspubsub.aspubsub.DumbBroadcaster",
    "اسبوبسوب_اسبوبسوب_دومب_برودكاستير_سيند_إلى_كلينت": "aspubsub.aspubsub.DumbBroadcaster.send_to_client",
    "اسبوبسوب_اسبوبسوب_كلينت_نوت_فاوند": "aspubsub.aspubsub.ClientNotFound",
    "اسبوبسوب_اسبوبسوب_كونيكتيون_وبجيكت_نوت_بروفيديد": "aspubsub.aspubsub.ConnectionObjectNotProvided",
    "اسبوبسوب_باكيندس_ريديس_ريديس_بوب_سوب_باكيند": "aspubsub.backends.redis.RedisPubSubBackend",
    "اسبوبسوب_باكيندس_ريديس_ريديس_بوب_سوب_باكيند_التالي_بوبليشيد": "aspubsub.backends.redis.RedisPubSubBackend.next_published",
    "اسبوبسوب_باكيندس_ريديس_ريديس_بوب_سوب_باكيند_بسوبسكريب": "aspubsub.backends.redis.RedisPubSubBackend.psubscribe",
    "اسبوبسوب_باكيندس_ريديس_ريديس_بوب_سوب_باكيند_بوبليش": "aspubsub.backends.redis.RedisPubSubBackend.publish",
    "اسبوبسوب_باكيندس_ريديس_ريديس_بوب_سوب_باكيند_بونسوبسكريب": "aspubsub.backends.redis.RedisPubSubBackend.punsubscribe",
    "اسبوبسوب_باكيندس_ريديس_ريديس_بوب_سوب_باكيند_ديسكونيكت": "aspubsub.backends.redis.RedisPubSubBackend.disconnect",
    "اسبوبسوب_باكيندس_ريديس_ريديس_بوب_سوب_باكيند_سوبسكريب": "aspubsub.backends.redis.RedisPubSubBackend.subscribe",
    "اسبوبسوب_باكيندس_ريديس_ريديس_بوب_سوب_باكيند_كونيكت": "aspubsub.backends.redis.RedisPubSubBackend.connect",
    "اسبوبسوب_باكيندس_ريديس_ريديس_بوب_سوب_باكيند_ونسوبسكريب": "aspubsub.backends.redis.RedisPubSubBackend.unsubscribe",
    "اسبوبسوب_باكيندس_ليب_باكيند_نوت_سوبورت_باتيرن_ماتشينج": "aspubsub.backends.lib.BackendNotSuppoortPatternMatching",
    "اسبوبسوب_باكيندس_ليب_بوب_سوب_باكيند_ينتيرفاك": "aspubsub.backends.lib.PubSubBackendInterface",
    "اسبوبسوب_باكيندس_ليب_بوب_سوب_باكيند_ينتيرفاك_التالي_بوبليشيد": "aspubsub.backends.lib.PubSubBackendInterface.next_published",
    "اسبوبسوب_باكيندس_ليب_بوب_سوب_باكيند_ينتيرفاك_بسوبسكريب": "aspubsub.backends.lib.PubSubBackendInterface.psubscribe",
    "اسبوبسوب_باكيندس_ليب_بوب_سوب_باكيند_ينتيرفاك_بوبليش": "aspubsub.backends.lib.PubSubBackendInterface.publish",
    "اسبوبسوب_باكيندس_ليب_بوب_سوب_باكيند_ينتيرفاك_بونسوبسكريب": "aspubsub.backends.lib.PubSubBackendInterface.punsubscribe",
    "اسبوبسوب_باكيندس_ليب_بوب_سوب_باكيند_ينتيرفاك_ديسكونيكت": "aspubsub.backends.lib.PubSubBackendInterface.disconnect",
    "اسبوبسوب_باكيندس_ليب_بوب_سوب_باكيند_ينتيرفاك_سوبسكريب": "aspubsub.backends.lib.PubSubBackendInterface.subscribe",
    "اسبوبسوب_باكيندس_ليب_بوب_سوب_باكيند_ينتيرفاك_كونيكت": "aspubsub.backends.lib.PubSubBackendInterface.connect",
    "اسبوبسوب_باكيندس_ليب_بوب_سوب_باكيند_ينتيرفاك_ونسوبسكريب": "aspubsub.backends.lib.PubSubBackendInterface.unsubscribe",
    "اسبوبسوب_باكيندس_ميموري_ين_ميموري_بوب_سوب_باكيند": "aspubsub.backends.memory.InMemoryPubSubBackend",
    "اسبوبسوب_باكيندس_ميموري_ين_ميموري_بوب_سوب_باكيند_التالي_بوبليشيد": "aspubsub.backends.memory.InMemoryPubSubBackend.next_published",
    "اسبوبسوب_باكيندس_ميموري_ين_ميموري_بوب_سوب_باكيند_بوبليش": "aspubsub.backends.memory.InMemoryPubSubBackend.publish",
    "اسبوبسوب_باكيندس_ميموري_ين_ميموري_بوب_سوب_باكيند_ديسكونيكت": "aspubsub.backends.memory.InMemoryPubSubBackend.disconnect",
    "اسبوبسوب_باكيندس_ميموري_ين_ميموري_بوب_سوب_باكيند_سوبسكريب": "aspubsub.backends.memory.InMemoryPubSubBackend.subscribe",
    "اسبوبسوب_باكيندس_ميموري_ين_ميموري_بوب_سوب_باكيند_كونيكت": "aspubsub.backends.memory.InMemoryPubSubBackend.connect",
    "اسبوبسوب_باكيندس_ميموري_ين_ميموري_بوب_سوب_باكيند_ونسوبسكريب": "aspubsub.backends.memory.InMemoryPubSubBackend.unsubscribe",
    "اسبوبسوب_ليب_يفينت": "aspubsub.lib.Event",
}

ASPUBSUB_CONSTS = {
}

IMPORT_MODULES = ['aspubsub', 'aspubsub.aspubsub', 'aspubsub.backends.lib', 'aspubsub.backends.memory', 'aspubsub.backends.redis', 'aspubsub.lib']
IMPORT_CHECK = r"(?<![\w.])(?:aspubsub)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASPUBSUB_HELP = [
    "# aspubsub - مكتبة aspubsub للغة APL",
]

_ASPUBSUB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aspubsub_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASPUBSUB_CONSTS:
        return ASPUBSUB_CONSTS[word]
    if word in ASPUBSUB_FUNCS:
        return ASPUBSUB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASPUBSUB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASPUBSUB_TOKEN.sub(_aspubsub_replace, text)
