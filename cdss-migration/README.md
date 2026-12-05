# أرشيف تسليم مشروع التخرج

تضم هذه الحزمة نسخة Git كاملة من فرع `main` للمشروع، بما فيها التقرير والأصول المستعادة وتاريخ العمل. الأجزاء ملف واحد مشفّر باستخدام GnuPG. مفتاح الاستعادة محفوظ لدى صاحب الأرشيف.

من هذا المجلد، تحقّق من بصمات الأجزاء بالترتيب ثم استعد المستودع عبر Git.

```bash
sha256sum -c SHA256SUMS
cat cdss-main.bundle.gpg.part-* > cdss-main.bundle.gpg
gpg --output cdss-main.bundle --decrypt cdss-main.bundle.gpg
git clone --branch main cdss-main.bundle clinical-cdss-research-recovered
```

يحتوي المسار `migration/archives/` بعد الاستعادة على أجزاء حزمة الترحيل ودليل فحصها.
