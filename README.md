# مكتبة python_vagrant للغة APL

مكتبة vagrant للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vagrant`.

## التثبيت

```
عمار مكتبة تحميل python_vagrant
```

أو من داخل مشروعك:

```apl
استورد vagrant
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vagrant`، فلازم تكون متسطبة:

```
pip install python-vagrant
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 50، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاجرانت_بلوجين` | `vagrant.Plugin` | دالة |
| `فاجرانت_بوكس` | `vagrant.Box` | دالة |
| `فاجرانت_جلب_فاجرانت_يكسيكوتابل` | `vagrant.get_vagrant_executable` | دالة |
| `فاجرانت_ديفنول_كم` | `vagrant.devnull_cm` | دالة |
| `فاجرانت_ساندبوكس_فاجرانت` | `vagrant.SandboxVagrant` | دالة |
| `فاجرانت_ساندبوكس_فاجرانت_ساندبوكس_رولباك` | `vagrant.SandboxVagrant.sandbox_rollback` | دالة |
| `فاجرانت_ساندبوكس_فاجرانت_ساندبوكس_ستاتوس` | `vagrant.SandboxVagrant.sandbox_status` | دالة |
| `فاجرانت_ساندبوكس_فاجرانت_ساندبوكس_عند` | `vagrant.SandboxVagrant.sandbox_on` | دالة |
| `فاجرانت_ساندبوكس_فاجرانت_ساندبوكس_كوميت` | `vagrant.SandboxVagrant.sandbox_commit` | دالة |
| `فاجرانت_ساندبوكس_فاجرانت_ساندبوكس_وف` | `vagrant.SandboxVagrant.sandbox_off` | دالة |
| `فاجرانت_ستاتوس` | `vagrant.Status` | دالة |
| `فاجرانت_ستداوت_كم` | `vagrant.stdout_cm` | دالة |
| `فاجرانت_ستدير_كم` | `vagrant.stderr_cm` | دالة |
| `فاجرانت_فاجرانت` | `vagrant.Vagrant` | دالة |
| `فاجرانت_فاجرانت_باكاج` | `vagrant.Vagrant.package` | دالة |
| `فاجرانت_فاجرانت_بروفيسيون` | `vagrant.Vagrant.provision` | دالة |
| `فاجرانت_فاجرانت_بلوجين_قائمة` | `vagrant.Vagrant.plugin_list` | دالة |
| `فاجرانت_فاجرانت_بورت` | `vagrant.Vagrant.port` | دالة |
| `فاجرانت_فاجرانت_بوكس_أضف` | `vagrant.Vagrant.box_add` | دالة |
| `فاجرانت_فاجرانت_بوكس_احذف` | `vagrant.Vagrant.box_remove` | دالة |
| `فاجرانت_فاجرانت_بوكس_حدّث` | `vagrant.Vagrant.box_update` | دالة |
| `فاجرانت_فاجرانت_بوكس_قائمة` | `vagrant.Vagrant.box_list` | دالة |
| `فاجرانت_فاجرانت_ديستروي` | `vagrant.Vagrant.destroy` | دالة |
| `فاجرانت_فاجرانت_ريسوم` | `vagrant.Vagrant.resume` | دالة |
| `فاجرانت_فاجرانت_ريلود` | `vagrant.Vagrant.reload` | دالة |
| `فاجرانت_فاجرانت_ستاتوس` | `vagrant.Vagrant.status` | دالة |
| `فاجرانت_فاجرانت_سش` | `vagrant.Vagrant.ssh` | دالة |
| `فاجرانت_فاجرانت_سش_إعداد` | `vagrant.Vagrant.ssh_config` | دالة |
| `فاجرانت_فاجرانت_سنابشوت_احذف` | `vagrant.Vagrant.snapshot_delete` | دالة |
| `فاجرانت_فاجرانت_سنابشوت_اسحب` | `vagrant.Vagrant.snapshot_pop` | دالة |
| `فاجرانت_فاجرانت_سنابشوت_بوش` | `vagrant.Vagrant.snapshot_push` | دالة |
| `فاجرانت_فاجرانت_سنابشوت_ريستور` | `vagrant.Vagrant.snapshot_restore` | دالة |
| `فاجرانت_فاجرانت_سنابشوت_ساف` | `vagrant.Vagrant.snapshot_save` | دالة |
| `فاجرانت_فاجرانت_سنابشوت_قائمة` | `vagrant.Vagrant.snapshot_list` | دالة |
| `فاجرانت_فاجرانت_سوسبيند` | `vagrant.Vagrant.suspend` | دالة |
| `فاجرانت_فاجرانت_فاليدات` | `vagrant.Vagrant.validate` | دالة |
| `فاجرانت_فاجرانت_فيرسيون` | `vagrant.Vagrant.version` | دالة |
| `فاجرانت_فاجرانت_كونف` | `vagrant.Vagrant.conf` | دالة |
| `فاجرانت_فاجرانت_كيفيل` | `vagrant.Vagrant.keyfile` | دالة |
| `فاجرانت_فاجرانت_هالت` | `vagrant.Vagrant.halt` | دالة |
| `فاجرانت_فاجرانت_هوستنام` | `vagrant.Vagrant.hostname` | دالة |
| `فاجرانت_فاجرانت_وب` | `vagrant.Vagrant.up` | دالة |
| `فاجرانت_فاجرانت_وسير` | `vagrant.Vagrant.user` | دالة |
| `فاجرانت_فاجرانت_وسير_هوستنام` | `vagrant.Vagrant.user_hostname` | دالة |
| `فاجرانت_فاجرانت_وسير_هوستنام_بورت` | `vagrant.Vagrant.user_hostname_port` | دالة |
| `فاجرانت_فاجرانت_ينيت` | `vagrant.Vagrant.init` | دالة |
| `فاجرانت_كومبات_ديكود` | `vagrant.compat.decode` | دالة |
| `فاجرانت_لاشيء_كم` | `vagrant.none_cm` | دالة |
| `فاجرانت_ماك_ملف_كم` | `vagrant.make_file_cm` | دالة |
| `فاجرانت_وهيتش` | `vagrant.which` | دالة |
| `فاجرانت_فاجرانت_NOT_FOUND_وارنينج` | `vagrant.VAGRANT_NOT_FOUND_WARNING` | ثابت |
| `فاجرانت_فاجرانت_NOT_كريتيد` | `vagrant.Vagrant.NOT_CREATED` | ثابت |
| `فاجرانت_فاجرانت_SAVED` | `vagrant.Vagrant.SAVED` | ثابت |
| `فاجرانت_فاجرانت_ابورتيد` | `vagrant.Vagrant.ABORTED` | ثابت |
| `فاجرانت_فاجرانت_بويروف` | `vagrant.Vagrant.POWEROFF` | ثابت |
| `فاجرانت_فاجرانت_رونينج` | `vagrant.Vagrant.RUNNING` | ثابت |
| `فاجرانت_فاجرانت_ستوبيد` | `vagrant.Vagrant.STOPPED` | ثابت |
| `فاجرانت_فاجرانت_شوتوف` | `vagrant.Vagrant.SHUTOFF` | ثابت |
| `فاجرانت_فاجرانت_فروزين` | `vagrant.Vagrant.FROZEN` | ثابت |
| `فاجرانت_كومبات_PY2` | `vagrant.compat.PY2` | ثابت |
