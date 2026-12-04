"""مولّد تلقائياً — مكتبة mujoco_warp لـ APL.

مكتبة mujoco_warp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mujoco_warp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MUJOCO_WARP_FUNCS = {
    "موجوكو_وارب_تيست_بيانات_فيكستور": "mujoco_warp.test_data.fixture",
    "موجوكو_وارب_تيست_بيانات_كوات_إلى_مات": "mujoco_warp.test_data.quat_to_mat",
    "موجوكو_وارب_تيست_بيانات_مات_إلى_كوات": "mujoco_warp.test_data.mat_to_quat",
    "موجوكو_وارب_تيستسبيد_مين": "mujoco_warp.testspeed.main",
    "موجوكو_وارب_ريكورد_مين": "mujoco_warp.record.main",
    "موجوكو_وارب_فيوير_مين": "mujoco_warp.viewer.main",
    "موجوكو_وارب_فيوير_ينجين_خيارات": "mujoco_warp.viewer.EngineOptions",
}

MUJOCO_WARP_CONSTS = {
    "موجوكو_وارب_فيوير_ينجين_خيارات_C": "mujoco_warp.viewer.EngineOptions.C",
    "موجوكو_وارب_فيوير_ينجين_خيارات_WARP": "mujoco_warp.viewer.EngineOptions.WARP",
}

IMPORT_MODULES = ['mujoco_warp', 'mujoco_warp.record', 'mujoco_warp.test_data', 'mujoco_warp.testspeed', 'mujoco_warp.viewer']
IMPORT_CHECK = r"(?<![\w.])(?:mujoco_warp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MUJOCO_WARP_HELP = [
    "# mujoco_warp - مكتبة mujoco_warp للغة APL",
]

_MUJOCO_WARP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mujoco_warp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MUJOCO_WARP_CONSTS:
        return MUJOCO_WARP_CONSTS[word]
    if word in MUJOCO_WARP_FUNCS:
        return MUJOCO_WARP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MUJOCO_WARP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MUJOCO_WARP_TOKEN.sub(_mujoco_warp_replace, text)
