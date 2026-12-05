"""مولّد تلقائياً — مكتبة python_vagrant لـ APL.

مكتبة vagrant للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vagrant، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_VAGRANT_FUNCS = {
    "فاجرانت_بلوجين": "vagrant.Plugin",
    "فاجرانت_بوكس": "vagrant.Box",
    "فاجرانت_جلب_فاجرانت_يكسيكوتابل": "vagrant.get_vagrant_executable",
    "فاجرانت_ديفنول_كم": "vagrant.devnull_cm",
    "فاجرانت_ساندبوكس_فاجرانت": "vagrant.SandboxVagrant",
    "فاجرانت_ساندبوكس_فاجرانت_ساندبوكس_رولباك": "vagrant.SandboxVagrant.sandbox_rollback",
    "فاجرانت_ساندبوكس_فاجرانت_ساندبوكس_ستاتوس": "vagrant.SandboxVagrant.sandbox_status",
    "فاجرانت_ساندبوكس_فاجرانت_ساندبوكس_عند": "vagrant.SandboxVagrant.sandbox_on",
    "فاجرانت_ساندبوكس_فاجرانت_ساندبوكس_كوميت": "vagrant.SandboxVagrant.sandbox_commit",
    "فاجرانت_ساندبوكس_فاجرانت_ساندبوكس_وف": "vagrant.SandboxVagrant.sandbox_off",
    "فاجرانت_ستاتوس": "vagrant.Status",
    "فاجرانت_ستداوت_كم": "vagrant.stdout_cm",
    "فاجرانت_ستدير_كم": "vagrant.stderr_cm",
    "فاجرانت_فاجرانت": "vagrant.Vagrant",
    "فاجرانت_فاجرانت_باكاج": "vagrant.Vagrant.package",
    "فاجرانت_فاجرانت_بروفيسيون": "vagrant.Vagrant.provision",
    "فاجرانت_فاجرانت_بلوجين_قائمة": "vagrant.Vagrant.plugin_list",
    "فاجرانت_فاجرانت_بورت": "vagrant.Vagrant.port",
    "فاجرانت_فاجرانت_بوكس_أضف": "vagrant.Vagrant.box_add",
    "فاجرانت_فاجرانت_بوكس_احذف": "vagrant.Vagrant.box_remove",
    "فاجرانت_فاجرانت_بوكس_حدّث": "vagrant.Vagrant.box_update",
    "فاجرانت_فاجرانت_بوكس_قائمة": "vagrant.Vagrant.box_list",
    "فاجرانت_فاجرانت_ديستروي": "vagrant.Vagrant.destroy",
    "فاجرانت_فاجرانت_ريسوم": "vagrant.Vagrant.resume",
    "فاجرانت_فاجرانت_ريلود": "vagrant.Vagrant.reload",
    "فاجرانت_فاجرانت_ستاتوس": "vagrant.Vagrant.status",
    "فاجرانت_فاجرانت_سش": "vagrant.Vagrant.ssh",
    "فاجرانت_فاجرانت_سش_إعداد": "vagrant.Vagrant.ssh_config",
    "فاجرانت_فاجرانت_سنابشوت_احذف": "vagrant.Vagrant.snapshot_delete",
    "فاجرانت_فاجرانت_سنابشوت_اسحب": "vagrant.Vagrant.snapshot_pop",
    "فاجرانت_فاجرانت_سنابشوت_بوش": "vagrant.Vagrant.snapshot_push",
    "فاجرانت_فاجرانت_سنابشوت_ريستور": "vagrant.Vagrant.snapshot_restore",
    "فاجرانت_فاجرانت_سنابشوت_ساف": "vagrant.Vagrant.snapshot_save",
    "فاجرانت_فاجرانت_سنابشوت_قائمة": "vagrant.Vagrant.snapshot_list",
    "فاجرانت_فاجرانت_سوسبيند": "vagrant.Vagrant.suspend",
    "فاجرانت_فاجرانت_فاليدات": "vagrant.Vagrant.validate",
    "فاجرانت_فاجرانت_فيرسيون": "vagrant.Vagrant.version",
    "فاجرانت_فاجرانت_كونف": "vagrant.Vagrant.conf",
    "فاجرانت_فاجرانت_كيفيل": "vagrant.Vagrant.keyfile",
    "فاجرانت_فاجرانت_هالت": "vagrant.Vagrant.halt",
    "فاجرانت_فاجرانت_هوستنام": "vagrant.Vagrant.hostname",
    "فاجرانت_فاجرانت_وب": "vagrant.Vagrant.up",
    "فاجرانت_فاجرانت_وسير": "vagrant.Vagrant.user",
    "فاجرانت_فاجرانت_وسير_هوستنام": "vagrant.Vagrant.user_hostname",
    "فاجرانت_فاجرانت_وسير_هوستنام_بورت": "vagrant.Vagrant.user_hostname_port",
    "فاجرانت_فاجرانت_ينيت": "vagrant.Vagrant.init",
    "فاجرانت_كومبات_ديكود": "vagrant.compat.decode",
    "فاجرانت_لاشيء_كم": "vagrant.none_cm",
    "فاجرانت_ماك_ملف_كم": "vagrant.make_file_cm",
    "فاجرانت_وهيتش": "vagrant.which",
}

PYTHON_VAGRANT_CONSTS = {
    "فاجرانت_فاجرانت_NOT_FOUND_وارنينج": "vagrant.VAGRANT_NOT_FOUND_WARNING",
    "فاجرانت_فاجرانت_NOT_كريتيد": "vagrant.Vagrant.NOT_CREATED",
    "فاجرانت_فاجرانت_SAVED": "vagrant.Vagrant.SAVED",
    "فاجرانت_فاجرانت_ابورتيد": "vagrant.Vagrant.ABORTED",
    "فاجرانت_فاجرانت_بويروف": "vagrant.Vagrant.POWEROFF",
    "فاجرانت_فاجرانت_رونينج": "vagrant.Vagrant.RUNNING",
    "فاجرانت_فاجرانت_ستوبيد": "vagrant.Vagrant.STOPPED",
    "فاجرانت_فاجرانت_شوتوف": "vagrant.Vagrant.SHUTOFF",
    "فاجرانت_فاجرانت_فروزين": "vagrant.Vagrant.FROZEN",
    "فاجرانت_كومبات_PY2": "vagrant.compat.PY2",
}

IMPORT_MODULES = ['vagrant', 'vagrant.compat']
IMPORT_CHECK = r"(?<![\w.])(?:vagrant)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_VAGRANT_HELP = [
    "# python_vagrant - مكتبة vagrant للغة APL",
]

_PYTHON_VAGRANT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_vagrant_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_VAGRANT_CONSTS:
        return PYTHON_VAGRANT_CONSTS[word]
    if word in PYTHON_VAGRANT_FUNCS:
        return PYTHON_VAGRANT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_VAGRANT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_VAGRANT_TOKEN.sub(_python_vagrant_replace, text)
