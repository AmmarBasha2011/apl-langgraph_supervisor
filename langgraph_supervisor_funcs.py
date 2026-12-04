"""مولّد تلقائياً — مكتبة langgraph_supervisor لـ APL.

مكتبة langgraph_supervisor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langgraph_supervisor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGGRAPH_SUPERVISOR_FUNCS = {
    "لانجراف_سوبيرفيسور_اجينت_اسم_أضف_ينلين_اجينت_اسم": "langgraph_supervisor.agent_name.add_inline_agent_name",
    "لانجراف_سوبيرفيسور_اجينت_اسم_احذف_ينلين_اجينت_اسم": "langgraph_supervisor.agent_name.remove_inline_agent_name",
    "لانجراف_سوبيرفيسور_اجينت_اسم_ويث_اجينت_اسم": "langgraph_supervisor.agent_name.with_agent_name",
    "لانجراف_سوبيرفيسور_سوبيرفيسور_إنشاء_سوبيرفيسور": "langgraph_supervisor.supervisor.create_supervisor",
    "لانجراف_سوبيرفيسور_هاندوف_إنشاء_فوروارد_ميساج_تول": "langgraph_supervisor.handoff.create_forward_message_tool",
    "لانجراف_سوبيرفيسور_هاندوف_إنشاء_هاندوف_باك_ميساجيس": "langgraph_supervisor.handoff.create_handoff_back_messages",
    "لانجراف_سوبيرفيسور_هاندوف_إنشاء_هاندوف_تول": "langgraph_supervisor.handoff.create_handoff_tool",
}

LANGGRAPH_SUPERVISOR_CONSTS = {
    "لانجراف_سوبيرفيسور_سوبيرفيسور_END": "langgraph_supervisor.supervisor.END",
    "لانجراف_سوبيرفيسور_سوبيرفيسور_START": "langgraph_supervisor.supervisor.START",
    "لانجراف_سوبيرفيسور_سوبيرفيسور_ميتاداتا_KEY_هاندوف_ديستيناتيون": "langgraph_supervisor.supervisor.METADATA_KEY_HANDOFF_DESTINATION",
    "لانجراف_سوبيرفيسور_هاندوف_ميتاداتا_KEY_IS_هاندوف_BACK": "langgraph_supervisor.handoff.METADATA_KEY_IS_HANDOFF_BACK",
    "لانجراف_سوبيرفيسور_هاندوف_ميتاداتا_KEY_هاندوف_ديستيناتيون": "langgraph_supervisor.handoff.METADATA_KEY_HANDOFF_DESTINATION",
}

IMPORT_MODULES = ['langgraph_supervisor', 'langgraph_supervisor.agent_name', 'langgraph_supervisor.handoff', 'langgraph_supervisor.supervisor']
IMPORT_CHECK = r"(?<![\w.])(?:langgraph_supervisor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGGRAPH_SUPERVISOR_HELP = [
    "# langgraph_supervisor - مكتبة langgraph_supervisor للغة APL",
]

_LANGGRAPH_SUPERVISOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langgraph_supervisor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGGRAPH_SUPERVISOR_CONSTS:
        return LANGGRAPH_SUPERVISOR_CONSTS[word]
    if word in LANGGRAPH_SUPERVISOR_FUNCS:
        return LANGGRAPH_SUPERVISOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGGRAPH_SUPERVISOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGGRAPH_SUPERVISOR_TOKEN.sub(_langgraph_supervisor_replace, text)
