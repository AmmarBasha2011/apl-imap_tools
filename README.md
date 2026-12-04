# مكتبة imap_tools للغة APL

مكتبة imap_tools للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `imap_tools`.

## التثبيت

```
عمار مكتبة تحميل imap_tools
```

أو من داخل مشروعك:

```apl
استورد imap_tools
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `imap_tools`، فلازم تكون متسطبة:

```
pip install imap-tools
```

## الكلمات اللي بتضيفها

**198 عنصراً عربياً** (الدوال: 165، الثوابت: 33).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يماب_تولس_فولدير_فولدير_معلومات` | `imap_tools.folder.FolderInfo` | دالة |
| `يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير` | `imap_tools.folder.MailBoxFolderManager` | دالة |
| `يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_إنشاء` | `imap_tools.folder.MailBoxFolderManager.create` | دالة |
| `يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_احذف` | `imap_tools.folder.MailBoxFolderManager.delete` | دالة |
| `يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_جلب` | `imap_tools.folder.MailBoxFolderManager.get` | دالة |
| `يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_رينام` | `imap_tools.folder.MailBoxFolderManager.rename` | دالة |
| `يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_ستاتوس` | `imap_tools.folder.MailBoxFolderManager.status` | دالة |
| `يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_سوبسكريب` | `imap_tools.folder.MailBoxFolderManager.subscribe` | دالة |
| `يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_ضبط` | `imap_tools.folder.MailBoxFolderManager.set` | دالة |
| `يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_قائمة` | `imap_tools.folder.MailBoxFolderManager.list` | دالة |
| `يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_ونسيت` | `imap_tools.folder.MailBoxFolderManager.unset` | دالة |
| `يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_يكسيستس` | `imap_tools.folder.MailBoxFolderManager.exists` | دالة |
| `يماب_تولس_كونستس_رتّب_كريتيريا` | `imap_tools.consts.SortCriteria` | دالة |
| `يماب_تولس_كونستس_ميل_بوكس_فولدير_ستاتوس_خيارات` | `imap_tools.consts.MailBoxFolderStatusOptions` | دالة |
| `يماب_تولس_كونستس_ميل_ميساج_أعلام` | `imap_tools.consts.MailMessageFlags` | دالة |
| `يماب_تولس_كويري_AND` | `imap_tools.query.AND` | دالة |
| `يماب_تولس_كويري_AND_كومبين_بارامس` | `imap_tools.query.AND.combine_params` | دالة |
| `يماب_تولس_كويري_NOT` | `imap_tools.query.NOT` | دالة |
| `يماب_تولس_كويري_NOT_كومبين_بارامس` | `imap_tools.query.NOT.combine_params` | دالة |
| `يماب_تولس_كويري_OR` | `imap_tools.query.OR` | دالة |
| `يماب_تولس_كويري_OR_كومبين_بارامس` | `imap_tools.query.OR.combine_params` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير` | `imap_tools.query.ParamConverter` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_فورمات_تاريخ` | `imap_tools.query.ParamConverter.format_date` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كلينيد_تاريخ` | `imap_tools.query.ParamConverter.cleaned_date` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كلينيد_صحيح` | `imap_tools.query.ParamConverter.cleaned_true` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كلينيد_منطقي` | `imap_tools.query.ParamConverter.cleaned_bool` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كلينيد_نص` | `imap_tools.query.ParamConverter.cleaned_str` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كلينيد_هيدير` | `imap_tools.query.ParamConverter.cleaned_header` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كلينيد_ويد` | `imap_tools.query.ParamConverter.cleaned_uid` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كلينيد_وينت` | `imap_tools.query.ParamConverter.cleaned_uint` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت` | `imap_tools.query.ParamConverter.convert` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_إلى` | `imap_tools.query.ParamConverter.convert_to` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_انسويريد` | `imap_tools.query.ParamConverter.convert_answered` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_بك` | `imap_tools.query.ParamConverter.convert_bcc` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_بودي` | `imap_tools.query.ParamConverter.convert_body` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_تاريخ` | `imap_tools.query.ParamConverter.convert_date` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_تاريخ_جت` | `imap_tools.query.ParamConverter.convert_date_gte` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_تاريخ_لت` | `imap_tools.query.ParamConverter.convert_date_lt` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_جديد` | `imap_tools.query.ParamConverter.convert_new` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_جميل_لابيل` | `imap_tools.query.ParamConverter.convert_gmail_label` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_حجم_جت` | `imap_tools.query.ParamConverter.convert_size_gt` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_حجم_لت` | `imap_tools.query.ParamConverter.convert_size_lt` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_درافت` | `imap_tools.query.ParamConverter.convert_draft` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_ديليتيد` | `imap_tools.query.ParamConverter.convert_deleted` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_ريسينت` | `imap_tools.query.ParamConverter.convert_recent` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_سوبجيكت` | `imap_tools.query.ParamConverter.convert_subject` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_سين` | `imap_tools.query.ParamConverter.convert_seen` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_سينت_تاريخ` | `imap_tools.query.ParamConverter.convert_sent_date` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_سينت_تاريخ_جت` | `imap_tools.query.ParamConverter.convert_sent_date_gte` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_سينت_تاريخ_لت` | `imap_tools.query.ParamConverter.convert_sent_date_lt` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_فروم` | `imap_tools.query.ParamConverter.convert_from_` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_فلاجيد` | `imap_tools.query.ParamConverter.convert_flagged` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_ك` | `imap_tools.query.ParamConverter.convert_cc` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_كل` | `imap_tools.query.ParamConverter.convert_all` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_كيورد` | `imap_tools.query.ParamConverter.convert_keyword` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_نص` | `imap_tools.query.ParamConverter.convert_text` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_نو_كيورد` | `imap_tools.query.ParamConverter.convert_no_keyword` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_هيدير` | `imap_tools.query.ParamConverter.convert_header` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_ولد` | `imap_tools.query.ParamConverter.convert_old` | دالة |
| `يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_ويد` | `imap_tools.query.ParamConverter.convert_uid` | دالة |
| `يماب_تولس_كويري_لوجيك_وبيراتور` | `imap_tools.query.LogicOperator` | دالة |
| `يماب_تولس_كويري_لوجيك_وبيراتور_بريفيكس_اربط` | `imap_tools.query.LogicOperator.prefix_join` | دالة |
| `يماب_تولس_كويري_لوجيك_وبيراتور_كومبين_بارامس` | `imap_tools.query.LogicOperator.combine_params` | دالة |
| `يماب_تولس_كويري_هيدير` | `imap_tools.query.Header` | دالة |
| `يماب_تولس_كويري_ويد_مدى` | `imap_tools.query.UidRange` | دالة |
| `يماب_تولس_ميساج_كسول_هيديرس` | `imap_tools.message.LazyHeaders` | دالة |
| `يماب_تولس_ميساج_كسول_هيديرس_جلب` | `imap_tools.message.LazyHeaders.get` | دالة |
| `يماب_تولس_ميساج_كسول_هيديرس_عناصر` | `imap_tools.message.LazyHeaders.items` | دالة |
| `يماب_تولس_ميساج_كسول_هيديرس_قيم` | `imap_tools.message.LazyHeaders.values` | دالة |
| `يماب_تولس_ميساج_كسول_هيديرس_مفاتيح` | `imap_tools.message.LazyHeaders.keys` | دالة |
| `يماب_تولس_ميساج_ميل_اتاتشمينت` | `imap_tools.message.MailAttachment` | دالة |
| `يماب_تولس_ميساج_ميل_اتاتشمينت_بيلود` | `imap_tools.message.MailAttachment.payload` | دالة |
| `يماب_تولس_ميساج_ميل_اتاتشمينت_حجم` | `imap_tools.message.MailAttachment.size` | دالة |
| `يماب_تولس_ميساج_ميل_اتاتشمينت_فيلينام` | `imap_tools.message.MailAttachment.filename` | دالة |
| `يماب_تولس_ميساج_ميل_اتاتشمينت_كونتينت_ديسبوسيتيون` | `imap_tools.message.MailAttachment.content_disposition` | دالة |
| `يماب_تولس_ميساج_ميل_اتاتشمينت_كونتينت_نوع` | `imap_tools.message.MailAttachment.content_type` | دالة |
| `يماب_تولس_ميساج_ميل_اتاتشمينت_كونتينت_يد` | `imap_tools.message.MailAttachment.content_id` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج` | `imap_tools.message.MailMessage` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_أعلام` | `imap_tools.message.MailMessage.flags` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_إلى` | `imap_tools.message.MailMessage.to` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_إلى_قيم` | `imap_tools.message.MailMessage.to_values` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_اتاتشمينتس` | `imap_tools.message.MailMessage.attachments` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_بك` | `imap_tools.message.MailMessage.bcc` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_بك_قيم` | `imap_tools.message.MailMessage.bcc_values` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_تاريخ` | `imap_tools.message.MailMessage.date` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_تاريخ_نص` | `imap_tools.message.MailMessage.date_str` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_حجم` | `imap_tools.message.MailMessage.size` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_حجم_رفك_822` | `imap_tools.message.MailMessage.size_rfc822` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_ريبلي_إلى` | `imap_tools.message.MailMessage.reply_to` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_ريبلي_إلى_قيم` | `imap_tools.message.MailMessage.reply_to_values` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_سوبجيكت` | `imap_tools.message.MailMessage.subject` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_فروم` | `imap_tools.message.MailMessage.from_` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_فروم_بايتات` | `imap_tools.message.MailMessage.from_bytes` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_فروم_قيم` | `imap_tools.message.MailMessage.from_values` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_ك` | `imap_tools.message.MailMessage.cc` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_ك_قيم` | `imap_tools.message.MailMessage.cc_values` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_نص` | `imap_tools.message.MailMessage.text` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_هتمل` | `imap_tools.message.MailMessage.html` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_هيديرس` | `imap_tools.message.MailMessage.headers` | دالة |
| `يماب_تولس_ميساج_ميل_ميساج_ويد` | `imap_tools.message.MailMessage.uid` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس` | `imap_tools.mailbox.BaseMailBox` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_أرقام` | `imap_tools.mailbox.BaseMailBox.numbers` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_أرقام_إلى_ويدس` | `imap_tools.mailbox.BaseMailBox.numbers_to_uids` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_ألحق` | `imap_tools.mailbox.BaseMailBox.append` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_احذف` | `imap_tools.mailbox.BaseMailBox.delete` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_استهلك_ونتيل_تاجيد_ريسبونس` | `imap_tools.mailbox.BaseMailBox.consume_until_tagged_response` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_انسخ` | `imap_tools.mailbox.BaseMailBox.copy` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_علم` | `imap_tools.mailbox.BaseMailBox.flag` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_فيتش` | `imap_tools.mailbox.BaseMailBox.fetch` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_كسوث_2` | `imap_tools.mailbox.BaseMailBox.xoauth2` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_لوجاوت` | `imap_tools.mailbox.BaseMailBox.logout` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_لوجين` | `imap_tools.mailbox.BaseMailBox.login` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_لوجين_وتف_8` | `imap_tools.mailbox.BaseMailBox.login_utf8` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_موف` | `imap_tools.mailbox.BaseMailBox.move` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_ويدس` | `imap_tools.mailbox.BaseMailBox.uids` | دالة |
| `يماب_تولس_ميلبوكس_أساس_ميل_بوكس_يكسبونج` | `imap_tools.mailbox.BaseMailBox.expunge` | دالة |
| `يماب_تولس_ميلبوكس_ميل_بوكس` | `imap_tools.mailbox.MailBox` | دالة |
| `يماب_تولس_ميلبوكس_ميل_بوكس_بدء_تلس` | `imap_tools.mailbox.MailBoxStartTls` | دالة |
| `يماب_تولس_ميلبوكس_ميل_بوكس_ونينكريبتيد` | `imap_tools.mailbox.MailBoxUnencrypted` | دالة |
| `يماب_تولس_وتيلس_أزواج_إلى_قاموس` | `imap_tools.utils.pairs_to_dict` | دالة |
| `يماب_تولس_وتيلس_احذف_نون_برينتابل` | `imap_tools.utils.remove_non_printable` | دالة |
| `يماب_تولس_وتيلس_بارس_يميل_ادريسيس` | `imap_tools.utils.parse_email_addresses` | دالة |
| `يماب_تولس_وتيلس_بارس_يميل_تاريخ` | `imap_tools.utils.parse_email_date` | دالة |
| `يماب_تولس_وتيلس_تشيك_كوماند_ستاتوس` | `imap_tools.utils.check_command_status` | دالة |
| `يماب_تولس_وتيلس_تشيك_مهلة_ارج_سوبورت` | `imap_tools.utils.check_timeout_arg_support` | دالة |
| `يماب_تولس_وتيلس_ديكود_قيمة` | `imap_tools.utils.decode_value` | دالة |
| `يماب_تولس_وتيلس_ريبلاك_هتمل_كت_تشارسيت` | `imap_tools.utils.replace_html_ct_charset` | دالة |
| `يماب_تولس_وتيلس_كلين_أعلام` | `imap_tools.utils.clean_flags` | دالة |
| `يماب_تولس_وتيلس_كلين_ويدس` | `imap_tools.utils.clean_uids` | دالة |
| `يماب_تولس_وتيلس_كوت` | `imap_tools.utils.quote` | دالة |
| `يماب_تولس_وتيلس_مقطّع` | `imap_tools.utils.chunked` | دالة |
| `يماب_تولس_وتيلس_مقطّع_كروب` | `imap_tools.utils.chunked_crop` | دالة |
| `يماب_تولس_وتيلس_يميل_ادريس` | `imap_tools.utils.EmailAddress` | دالة |
| `يماب_تولس_وتيلس_ينكود_فولدير` | `imap_tools.utils.encode_folder` | دالة |
| `يماب_تولس_يدل_جلب_سوكيت_بولير` | `imap_tools.idle.get_socket_poller` | دالة |
| `يماب_تولس_يدل_يدل_ماناجير` | `imap_tools.idle.IdleManager` | دالة |
| `يماب_تولس_يدل_يدل_ماناجير_إيقاف` | `imap_tools.idle.IdleManager.stop` | دالة |
| `يماب_تولس_يدل_يدل_ماناجير_انتظار` | `imap_tools.idle.IdleManager.wait` | دالة |
| `يماب_تولس_يدل_يدل_ماناجير_بدء` | `imap_tools.idle.IdleManager.start` | دالة |
| `يماب_تولس_يدل_يدل_ماناجير_بول` | `imap_tools.idle.IdleManager.poll` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_أرقام_خطأ` | `imap_tools.errors.MailboxNumbersError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_ألحق_خطأ` | `imap_tools.errors.MailboxAppendError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_احذف_خطأ` | `imap_tools.errors.MailboxDeleteError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_انسخ_خطأ` | `imap_tools.errors.MailboxCopyError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_تاجيد_ريسبونس_خطأ` | `imap_tools.errors.MailboxTaggedResponseError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_ستارتلس_خطأ` | `imap_tools.errors.MailboxStarttlsError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_علم_خطأ` | `imap_tools.errors.MailboxFlagError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_فولدير_إنشاء_خطأ` | `imap_tools.errors.MailboxFolderCreateError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_فولدير_احذف_خطأ` | `imap_tools.errors.MailboxFolderDeleteError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_فولدير_رينام_خطأ` | `imap_tools.errors.MailboxFolderRenameError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_فولدير_ستاتوس_خطأ` | `imap_tools.errors.MailboxFolderStatusError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_فولدير_ستاتوس_قيمة_خطأ` | `imap_tools.errors.MailboxFolderStatusValueError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_فولدير_سوبسكريب_خطأ` | `imap_tools.errors.MailboxFolderSubscribeError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_فولدير_سيليكت_خطأ` | `imap_tools.errors.MailboxFolderSelectError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_فولدير_ونسيليكت_خطأ` | `imap_tools.errors.MailboxFolderUnselectError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_فيتش_خطأ` | `imap_tools.errors.MailboxFetchError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_لوجاوت_خطأ` | `imap_tools.errors.MailboxLogoutError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_لوجين_خطأ` | `imap_tools.errors.MailboxLoginError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_موف_خطأ` | `imap_tools.errors.MailboxMoveError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_ويدس_خطأ` | `imap_tools.errors.MailboxUidsError` | دالة |
| `يماب_تولس_يرورس_ميلبوكس_يكسبونج_خطأ` | `imap_tools.errors.MailboxExpungeError` | دالة |
| `يماب_تولس_يرورس_ونيكسبيكتيد_كوماند_ستاتوس_خطأ` | `imap_tools.errors.UnexpectedCommandStatusError` | دالة |
| `يماب_تولس_يرورس_يماب_تولس_خطأ` | `imap_tools.errors.ImapToolsError` | دالة |
| `يماب_تولس_يماب_وتف_7_وتف_7_ديكود` | `imap_tools.imap_utf7.utf7_decode` | دالة |
| `يماب_تولس_يماب_وتف_7_وتف_7_ينكود` | `imap_tools.imap_utf7.utf7_encode` | دالة |
| `يماب_تولس_كونستس_بيثون_فيرسيون_MINOR` | `imap_tools.consts.PYTHON_VERSION_MINOR` | ثابت |
| `يماب_تولس_كونستس_رتّب_كريتيريا_CC_ASC` | `imap_tools.consts.SortCriteria.CC_ASC` | ثابت |
| `يماب_تولس_كونستس_رتّب_كريتيريا_CC_DESC` | `imap_tools.consts.SortCriteria.CC_DESC` | ثابت |
| `يماب_تولس_كونستس_رتّب_كريتيريا_DATE_ASC` | `imap_tools.consts.SortCriteria.DATE_ASC` | ثابت |
| `يماب_تولس_كونستس_رتّب_كريتيريا_DATE_DESC` | `imap_tools.consts.SortCriteria.DATE_DESC` | ثابت |
| `يماب_تولس_كونستس_رتّب_كريتيريا_FROM_ASC` | `imap_tools.consts.SortCriteria.FROM_ASC` | ثابت |
| `يماب_تولس_كونستس_رتّب_كريتيريا_FROM_DESC` | `imap_tools.consts.SortCriteria.FROM_DESC` | ثابت |
| `يماب_تولس_كونستس_رتّب_كريتيريا_SIZE_ASC` | `imap_tools.consts.SortCriteria.SIZE_ASC` | ثابت |
| `يماب_تولس_كونستس_رتّب_كريتيريا_SIZE_DESC` | `imap_tools.consts.SortCriteria.SIZE_DESC` | ثابت |
| `يماب_تولس_كونستس_رتّب_كريتيريا_TO_ASC` | `imap_tools.consts.SortCriteria.TO_ASC` | ثابت |
| `يماب_تولس_كونستس_رتّب_كريتيريا_TO_DESC` | `imap_tools.consts.SortCriteria.TO_DESC` | ثابت |
| `يماب_تولس_كونستس_رتّب_كريتيريا_اريفال_DT_ASC` | `imap_tools.consts.SortCriteria.ARRIVAL_DT_ASC` | ثابت |
| `يماب_تولس_كونستس_رتّب_كريتيريا_اريفال_DT_DESC` | `imap_tools.consts.SortCriteria.ARRIVAL_DT_DESC` | ثابت |
| `يماب_تولس_كونستس_رتّب_كريتيريا_سوبجيكت_ASC` | `imap_tools.consts.SortCriteria.SUBJECT_ASC` | ثابت |
| `يماب_تولس_كونستس_رتّب_كريتيريا_سوبجيكت_DESC` | `imap_tools.consts.SortCriteria.SUBJECT_DESC` | ثابت |
| `يماب_تولس_كونستس_كوديكس_وفيسيال_ريبلاسيمينت_CHAR` | `imap_tools.consts.CODECS_OFFICIAL_REPLACEMENT_CHAR` | ثابت |
| `يماب_تولس_كونستس_ميل_بوكس_فولدير_ستاتوس_خيارات_ريسينت` | `imap_tools.consts.MailBoxFolderStatusOptions.RECENT` | ثابت |
| `يماب_تولس_كونستس_ميل_بوكس_فولدير_ستاتوس_خيارات_ميساجيس` | `imap_tools.consts.MailBoxFolderStatusOptions.MESSAGES` | ثابت |
| `يماب_تولس_كونستس_ميل_بوكس_فولدير_ستاتوس_خيارات_ونسين` | `imap_tools.consts.MailBoxFolderStatusOptions.UNSEEN` | ثابت |
| `يماب_تولس_كونستس_ميل_بوكس_فولدير_ستاتوس_خيارات_ويدفاليديتي` | `imap_tools.consts.MailBoxFolderStatusOptions.UIDVALIDITY` | ثابت |
| `يماب_تولس_كونستس_ميل_بوكس_فولدير_ستاتوس_خيارات_ويدنيكست` | `imap_tools.consts.MailBoxFolderStatusOptions.UIDNEXT` | ثابت |
| `يماب_تولس_كونستس_ميل_ميساج_أعلام_DRAFT` | `imap_tools.consts.MailMessageFlags.DRAFT` | ثابت |
| `يماب_تولس_كونستس_ميل_ميساج_أعلام_SEEN` | `imap_tools.consts.MailMessageFlags.SEEN` | ثابت |
| `يماب_تولس_كونستس_ميل_ميساج_أعلام_انسويريد` | `imap_tools.consts.MailMessageFlags.ANSWERED` | ثابت |
| `يماب_تولس_كونستس_ميل_ميساج_أعلام_ديليتيد` | `imap_tools.consts.MailMessageFlags.DELETED` | ثابت |
| `يماب_تولس_كونستس_ميل_ميساج_أعلام_ريسينت` | `imap_tools.consts.MailMessageFlags.RECENT` | ثابت |
| `يماب_تولس_كونستس_ميل_ميساج_أعلام_فلاجيد` | `imap_tools.consts.MailMessageFlags.FLAGGED` | ثابت |
| `يماب_تولس_ميساج_كوديكس_وفيسيال_ريبلاسيمينت_CHAR` | `imap_tools.message.CODECS_OFFICIAL_REPLACEMENT_CHAR` | ثابت |
| `يماب_تولس_ميلبوكس_بيثون_فيرسيون_MINOR` | `imap_tools.mailbox.PYTHON_VERSION_MINOR` | ثابت |
| `يماب_تولس_وتيلس_بيثون_فيرسيون_MINOR` | `imap_tools.utils.PYTHON_VERSION_MINOR` | ثابت |
| `يماب_تولس_يدل_سوبورتس_سيليكت_POLL` | `imap_tools.idle.SUPPORTS_SELECT_POLL` | ثابت |
| `يماب_تولس_يماب_وتف_7_امبيرساند_ORD` | `imap_tools.imap_utf7.AMPERSAND_ORD` | ثابت |
| `يماب_تولس_يماب_وتف_7_هيفين_ORD` | `imap_tools.imap_utf7.HYPHEN_ORD` | ثابت |
