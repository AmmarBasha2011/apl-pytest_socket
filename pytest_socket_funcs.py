"""مولّد تلقائياً — مكتبة pytest_socket لـ APL.

مكتبة pytest_socket للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_socket، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_SOCKET_FUNCS = {
    "بيتيست_سوكيت_بيتيست_ادوبتيون": "pytest_socket.pytest_addoption",
    "بيتيست_سوكيت_بيتيست_رونتيست_تيردون": "pytest_socket.pytest_runtest_teardown",
    "بيتيست_سوكيت_بيتيست_رونتيست_سيتوب": "pytest_socket.pytest_runtest_setup",
    "بيتيست_سوكيت_بيتيست_كونفيجور": "pytest_socket.pytest_configure",
    "بيتيست_سوكيت_ديسابل_سوكيت": "pytest_socket.disable_socket",
    "بيتيست_سوكيت_ريسولف_هوستناميس": "pytest_socket.resolve_hostnames",
    "بيتيست_سوكيت_سوكيت_الو_هوستس": "pytest_socket.socket_allow_hosts",
    "بيتيست_سوكيت_سوكيت_بلوكيد_خطأ": "pytest_socket.SocketBlockedError",
    "بيتيست_سوكيت_سوكيت_كونيكت_بلوكيد_خطأ": "pytest_socket.SocketConnectBlockedError",
    "بيتيست_سوكيت_نورماليز_الويد_هوستس": "pytest_socket.normalize_allowed_hosts",
    "بيتيست_سوكيت_هل_يبادريس": "pytest_socket.is_ipaddress",
    "بيتيست_سوكيت_هوست_فروم_ادريس": "pytest_socket.host_from_address",
    "بيتيست_سوكيت_هوست_فروم_كونيكت_ارجس": "pytest_socket.host_from_connect_args",
    "بيتيست_سوكيت_ينابل_سوكيت": "pytest_socket.enable_socket",
}

PYTEST_SOCKET_CONSTS = {
}

IMPORT_MODULES = ['pytest_socket']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_socket)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_SOCKET_HELP = [
    "# pytest_socket - مكتبة pytest_socket للغة APL",
]

_PYTEST_SOCKET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_socket_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_SOCKET_CONSTS:
        return PYTEST_SOCKET_CONSTS[word]
    if word in PYTEST_SOCKET_FUNCS:
        return PYTEST_SOCKET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_SOCKET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_SOCKET_TOKEN.sub(_pytest_socket_replace, text)
