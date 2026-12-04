"""مولّد تلقائياً — مكتبة imap_tools لـ APL.

مكتبة imap_tools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية imap_tools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMAP_TOOLS_FUNCS = {
    "يماب_تولس_فولدير_فولدير_معلومات": "imap_tools.folder.FolderInfo",
    "يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير": "imap_tools.folder.MailBoxFolderManager",
    "يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_إنشاء": "imap_tools.folder.MailBoxFolderManager.create",
    "يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_احذف": "imap_tools.folder.MailBoxFolderManager.delete",
    "يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_جلب": "imap_tools.folder.MailBoxFolderManager.get",
    "يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_رينام": "imap_tools.folder.MailBoxFolderManager.rename",
    "يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_ستاتوس": "imap_tools.folder.MailBoxFolderManager.status",
    "يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_سوبسكريب": "imap_tools.folder.MailBoxFolderManager.subscribe",
    "يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_ضبط": "imap_tools.folder.MailBoxFolderManager.set",
    "يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_قائمة": "imap_tools.folder.MailBoxFolderManager.list",
    "يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_ونسيت": "imap_tools.folder.MailBoxFolderManager.unset",
    "يماب_تولس_فولدير_ميل_بوكس_فولدير_ماناجير_يكسيستس": "imap_tools.folder.MailBoxFolderManager.exists",
    "يماب_تولس_كونستس_رتّب_كريتيريا": "imap_tools.consts.SortCriteria",
    "يماب_تولس_كونستس_ميل_بوكس_فولدير_ستاتوس_خيارات": "imap_tools.consts.MailBoxFolderStatusOptions",
    "يماب_تولس_كونستس_ميل_ميساج_أعلام": "imap_tools.consts.MailMessageFlags",
    "يماب_تولس_كويري_AND": "imap_tools.query.AND",
    "يماب_تولس_كويري_AND_كومبين_بارامس": "imap_tools.query.AND.combine_params",
    "يماب_تولس_كويري_NOT": "imap_tools.query.NOT",
    "يماب_تولس_كويري_NOT_كومبين_بارامس": "imap_tools.query.NOT.combine_params",
    "يماب_تولس_كويري_OR": "imap_tools.query.OR",
    "يماب_تولس_كويري_OR_كومبين_بارامس": "imap_tools.query.OR.combine_params",
    "يماب_تولس_كويري_بارام_كونفيرتير": "imap_tools.query.ParamConverter",
    "يماب_تولس_كويري_بارام_كونفيرتير_فورمات_تاريخ": "imap_tools.query.ParamConverter.format_date",
    "يماب_تولس_كويري_بارام_كونفيرتير_كلينيد_تاريخ": "imap_tools.query.ParamConverter.cleaned_date",
    "يماب_تولس_كويري_بارام_كونفيرتير_كلينيد_صحيح": "imap_tools.query.ParamConverter.cleaned_true",
    "يماب_تولس_كويري_بارام_كونفيرتير_كلينيد_منطقي": "imap_tools.query.ParamConverter.cleaned_bool",
    "يماب_تولس_كويري_بارام_كونفيرتير_كلينيد_نص": "imap_tools.query.ParamConverter.cleaned_str",
    "يماب_تولس_كويري_بارام_كونفيرتير_كلينيد_هيدير": "imap_tools.query.ParamConverter.cleaned_header",
    "يماب_تولس_كويري_بارام_كونفيرتير_كلينيد_ويد": "imap_tools.query.ParamConverter.cleaned_uid",
    "يماب_تولس_كويري_بارام_كونفيرتير_كلينيد_وينت": "imap_tools.query.ParamConverter.cleaned_uint",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت": "imap_tools.query.ParamConverter.convert",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_إلى": "imap_tools.query.ParamConverter.convert_to",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_انسويريد": "imap_tools.query.ParamConverter.convert_answered",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_بك": "imap_tools.query.ParamConverter.convert_bcc",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_بودي": "imap_tools.query.ParamConverter.convert_body",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_تاريخ": "imap_tools.query.ParamConverter.convert_date",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_تاريخ_جت": "imap_tools.query.ParamConverter.convert_date_gte",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_تاريخ_لت": "imap_tools.query.ParamConverter.convert_date_lt",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_جديد": "imap_tools.query.ParamConverter.convert_new",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_جميل_لابيل": "imap_tools.query.ParamConverter.convert_gmail_label",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_حجم_جت": "imap_tools.query.ParamConverter.convert_size_gt",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_حجم_لت": "imap_tools.query.ParamConverter.convert_size_lt",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_درافت": "imap_tools.query.ParamConverter.convert_draft",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_ديليتيد": "imap_tools.query.ParamConverter.convert_deleted",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_ريسينت": "imap_tools.query.ParamConverter.convert_recent",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_سوبجيكت": "imap_tools.query.ParamConverter.convert_subject",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_سين": "imap_tools.query.ParamConverter.convert_seen",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_سينت_تاريخ": "imap_tools.query.ParamConverter.convert_sent_date",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_سينت_تاريخ_جت": "imap_tools.query.ParamConverter.convert_sent_date_gte",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_سينت_تاريخ_لت": "imap_tools.query.ParamConverter.convert_sent_date_lt",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_فروم": "imap_tools.query.ParamConverter.convert_from_",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_فلاجيد": "imap_tools.query.ParamConverter.convert_flagged",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_ك": "imap_tools.query.ParamConverter.convert_cc",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_كل": "imap_tools.query.ParamConverter.convert_all",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_كيورد": "imap_tools.query.ParamConverter.convert_keyword",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_نص": "imap_tools.query.ParamConverter.convert_text",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_نو_كيورد": "imap_tools.query.ParamConverter.convert_no_keyword",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_هيدير": "imap_tools.query.ParamConverter.convert_header",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_ولد": "imap_tools.query.ParamConverter.convert_old",
    "يماب_تولس_كويري_بارام_كونفيرتير_كونفيرت_ويد": "imap_tools.query.ParamConverter.convert_uid",
    "يماب_تولس_كويري_لوجيك_وبيراتور": "imap_tools.query.LogicOperator",
    "يماب_تولس_كويري_لوجيك_وبيراتور_بريفيكس_اربط": "imap_tools.query.LogicOperator.prefix_join",
    "يماب_تولس_كويري_لوجيك_وبيراتور_كومبين_بارامس": "imap_tools.query.LogicOperator.combine_params",
    "يماب_تولس_كويري_هيدير": "imap_tools.query.Header",
    "يماب_تولس_كويري_ويد_مدى": "imap_tools.query.UidRange",
    "يماب_تولس_ميساج_كسول_هيديرس": "imap_tools.message.LazyHeaders",
    "يماب_تولس_ميساج_كسول_هيديرس_جلب": "imap_tools.message.LazyHeaders.get",
    "يماب_تولس_ميساج_كسول_هيديرس_عناصر": "imap_tools.message.LazyHeaders.items",
    "يماب_تولس_ميساج_كسول_هيديرس_قيم": "imap_tools.message.LazyHeaders.values",
    "يماب_تولس_ميساج_كسول_هيديرس_مفاتيح": "imap_tools.message.LazyHeaders.keys",
    "يماب_تولس_ميساج_ميل_اتاتشمينت": "imap_tools.message.MailAttachment",
    "يماب_تولس_ميساج_ميل_اتاتشمينت_بيلود": "imap_tools.message.MailAttachment.payload",
    "يماب_تولس_ميساج_ميل_اتاتشمينت_حجم": "imap_tools.message.MailAttachment.size",
    "يماب_تولس_ميساج_ميل_اتاتشمينت_فيلينام": "imap_tools.message.MailAttachment.filename",
    "يماب_تولس_ميساج_ميل_اتاتشمينت_كونتينت_ديسبوسيتيون": "imap_tools.message.MailAttachment.content_disposition",
    "يماب_تولس_ميساج_ميل_اتاتشمينت_كونتينت_نوع": "imap_tools.message.MailAttachment.content_type",
    "يماب_تولس_ميساج_ميل_اتاتشمينت_كونتينت_يد": "imap_tools.message.MailAttachment.content_id",
    "يماب_تولس_ميساج_ميل_ميساج": "imap_tools.message.MailMessage",
    "يماب_تولس_ميساج_ميل_ميساج_أعلام": "imap_tools.message.MailMessage.flags",
    "يماب_تولس_ميساج_ميل_ميساج_إلى": "imap_tools.message.MailMessage.to",
    "يماب_تولس_ميساج_ميل_ميساج_إلى_قيم": "imap_tools.message.MailMessage.to_values",
    "يماب_تولس_ميساج_ميل_ميساج_اتاتشمينتس": "imap_tools.message.MailMessage.attachments",
    "يماب_تولس_ميساج_ميل_ميساج_بك": "imap_tools.message.MailMessage.bcc",
    "يماب_تولس_ميساج_ميل_ميساج_بك_قيم": "imap_tools.message.MailMessage.bcc_values",
    "يماب_تولس_ميساج_ميل_ميساج_تاريخ": "imap_tools.message.MailMessage.date",
    "يماب_تولس_ميساج_ميل_ميساج_تاريخ_نص": "imap_tools.message.MailMessage.date_str",
    "يماب_تولس_ميساج_ميل_ميساج_حجم": "imap_tools.message.MailMessage.size",
    "يماب_تولس_ميساج_ميل_ميساج_حجم_رفك_822": "imap_tools.message.MailMessage.size_rfc822",
    "يماب_تولس_ميساج_ميل_ميساج_ريبلي_إلى": "imap_tools.message.MailMessage.reply_to",
    "يماب_تولس_ميساج_ميل_ميساج_ريبلي_إلى_قيم": "imap_tools.message.MailMessage.reply_to_values",
    "يماب_تولس_ميساج_ميل_ميساج_سوبجيكت": "imap_tools.message.MailMessage.subject",
    "يماب_تولس_ميساج_ميل_ميساج_فروم": "imap_tools.message.MailMessage.from_",
    "يماب_تولس_ميساج_ميل_ميساج_فروم_بايتات": "imap_tools.message.MailMessage.from_bytes",
    "يماب_تولس_ميساج_ميل_ميساج_فروم_قيم": "imap_tools.message.MailMessage.from_values",
    "يماب_تولس_ميساج_ميل_ميساج_ك": "imap_tools.message.MailMessage.cc",
    "يماب_تولس_ميساج_ميل_ميساج_ك_قيم": "imap_tools.message.MailMessage.cc_values",
    "يماب_تولس_ميساج_ميل_ميساج_نص": "imap_tools.message.MailMessage.text",
    "يماب_تولس_ميساج_ميل_ميساج_هتمل": "imap_tools.message.MailMessage.html",
    "يماب_تولس_ميساج_ميل_ميساج_هيديرس": "imap_tools.message.MailMessage.headers",
    "يماب_تولس_ميساج_ميل_ميساج_ويد": "imap_tools.message.MailMessage.uid",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس": "imap_tools.mailbox.BaseMailBox",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_أرقام": "imap_tools.mailbox.BaseMailBox.numbers",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_أرقام_إلى_ويدس": "imap_tools.mailbox.BaseMailBox.numbers_to_uids",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_ألحق": "imap_tools.mailbox.BaseMailBox.append",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_احذف": "imap_tools.mailbox.BaseMailBox.delete",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_استهلك_ونتيل_تاجيد_ريسبونس": "imap_tools.mailbox.BaseMailBox.consume_until_tagged_response",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_انسخ": "imap_tools.mailbox.BaseMailBox.copy",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_علم": "imap_tools.mailbox.BaseMailBox.flag",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_فيتش": "imap_tools.mailbox.BaseMailBox.fetch",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_كسوث_2": "imap_tools.mailbox.BaseMailBox.xoauth2",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_لوجاوت": "imap_tools.mailbox.BaseMailBox.logout",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_لوجين": "imap_tools.mailbox.BaseMailBox.login",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_لوجين_وتف_8": "imap_tools.mailbox.BaseMailBox.login_utf8",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_موف": "imap_tools.mailbox.BaseMailBox.move",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_ويدس": "imap_tools.mailbox.BaseMailBox.uids",
    "يماب_تولس_ميلبوكس_أساس_ميل_بوكس_يكسبونج": "imap_tools.mailbox.BaseMailBox.expunge",
    "يماب_تولس_ميلبوكس_ميل_بوكس": "imap_tools.mailbox.MailBox",
    "يماب_تولس_ميلبوكس_ميل_بوكس_بدء_تلس": "imap_tools.mailbox.MailBoxStartTls",
    "يماب_تولس_ميلبوكس_ميل_بوكس_ونينكريبتيد": "imap_tools.mailbox.MailBoxUnencrypted",
    "يماب_تولس_وتيلس_أزواج_إلى_قاموس": "imap_tools.utils.pairs_to_dict",
    "يماب_تولس_وتيلس_احذف_نون_برينتابل": "imap_tools.utils.remove_non_printable",
    "يماب_تولس_وتيلس_بارس_يميل_ادريسيس": "imap_tools.utils.parse_email_addresses",
    "يماب_تولس_وتيلس_بارس_يميل_تاريخ": "imap_tools.utils.parse_email_date",
    "يماب_تولس_وتيلس_تشيك_كوماند_ستاتوس": "imap_tools.utils.check_command_status",
    "يماب_تولس_وتيلس_تشيك_مهلة_ارج_سوبورت": "imap_tools.utils.check_timeout_arg_support",
    "يماب_تولس_وتيلس_ديكود_قيمة": "imap_tools.utils.decode_value",
    "يماب_تولس_وتيلس_ريبلاك_هتمل_كت_تشارسيت": "imap_tools.utils.replace_html_ct_charset",
    "يماب_تولس_وتيلس_كلين_أعلام": "imap_tools.utils.clean_flags",
    "يماب_تولس_وتيلس_كلين_ويدس": "imap_tools.utils.clean_uids",
    "يماب_تولس_وتيلس_كوت": "imap_tools.utils.quote",
    "يماب_تولس_وتيلس_مقطّع": "imap_tools.utils.chunked",
    "يماب_تولس_وتيلس_مقطّع_كروب": "imap_tools.utils.chunked_crop",
    "يماب_تولس_وتيلس_يميل_ادريس": "imap_tools.utils.EmailAddress",
    "يماب_تولس_وتيلس_ينكود_فولدير": "imap_tools.utils.encode_folder",
    "يماب_تولس_يدل_جلب_سوكيت_بولير": "imap_tools.idle.get_socket_poller",
    "يماب_تولس_يدل_يدل_ماناجير": "imap_tools.idle.IdleManager",
    "يماب_تولس_يدل_يدل_ماناجير_إيقاف": "imap_tools.idle.IdleManager.stop",
    "يماب_تولس_يدل_يدل_ماناجير_انتظار": "imap_tools.idle.IdleManager.wait",
    "يماب_تولس_يدل_يدل_ماناجير_بدء": "imap_tools.idle.IdleManager.start",
    "يماب_تولس_يدل_يدل_ماناجير_بول": "imap_tools.idle.IdleManager.poll",
    "يماب_تولس_يرورس_ميلبوكس_أرقام_خطأ": "imap_tools.errors.MailboxNumbersError",
    "يماب_تولس_يرورس_ميلبوكس_ألحق_خطأ": "imap_tools.errors.MailboxAppendError",
    "يماب_تولس_يرورس_ميلبوكس_احذف_خطأ": "imap_tools.errors.MailboxDeleteError",
    "يماب_تولس_يرورس_ميلبوكس_انسخ_خطأ": "imap_tools.errors.MailboxCopyError",
    "يماب_تولس_يرورس_ميلبوكس_تاجيد_ريسبونس_خطأ": "imap_tools.errors.MailboxTaggedResponseError",
    "يماب_تولس_يرورس_ميلبوكس_ستارتلس_خطأ": "imap_tools.errors.MailboxStarttlsError",
    "يماب_تولس_يرورس_ميلبوكس_علم_خطأ": "imap_tools.errors.MailboxFlagError",
    "يماب_تولس_يرورس_ميلبوكس_فولدير_إنشاء_خطأ": "imap_tools.errors.MailboxFolderCreateError",
    "يماب_تولس_يرورس_ميلبوكس_فولدير_احذف_خطأ": "imap_tools.errors.MailboxFolderDeleteError",
    "يماب_تولس_يرورس_ميلبوكس_فولدير_رينام_خطأ": "imap_tools.errors.MailboxFolderRenameError",
    "يماب_تولس_يرورس_ميلبوكس_فولدير_ستاتوس_خطأ": "imap_tools.errors.MailboxFolderStatusError",
    "يماب_تولس_يرورس_ميلبوكس_فولدير_ستاتوس_قيمة_خطأ": "imap_tools.errors.MailboxFolderStatusValueError",
    "يماب_تولس_يرورس_ميلبوكس_فولدير_سوبسكريب_خطأ": "imap_tools.errors.MailboxFolderSubscribeError",
    "يماب_تولس_يرورس_ميلبوكس_فولدير_سيليكت_خطأ": "imap_tools.errors.MailboxFolderSelectError",
    "يماب_تولس_يرورس_ميلبوكس_فولدير_ونسيليكت_خطأ": "imap_tools.errors.MailboxFolderUnselectError",
    "يماب_تولس_يرورس_ميلبوكس_فيتش_خطأ": "imap_tools.errors.MailboxFetchError",
    "يماب_تولس_يرورس_ميلبوكس_لوجاوت_خطأ": "imap_tools.errors.MailboxLogoutError",
    "يماب_تولس_يرورس_ميلبوكس_لوجين_خطأ": "imap_tools.errors.MailboxLoginError",
    "يماب_تولس_يرورس_ميلبوكس_موف_خطأ": "imap_tools.errors.MailboxMoveError",
    "يماب_تولس_يرورس_ميلبوكس_ويدس_خطأ": "imap_tools.errors.MailboxUidsError",
    "يماب_تولس_يرورس_ميلبوكس_يكسبونج_خطأ": "imap_tools.errors.MailboxExpungeError",
    "يماب_تولس_يرورس_ونيكسبيكتيد_كوماند_ستاتوس_خطأ": "imap_tools.errors.UnexpectedCommandStatusError",
    "يماب_تولس_يرورس_يماب_تولس_خطأ": "imap_tools.errors.ImapToolsError",
    "يماب_تولس_يماب_وتف_7_وتف_7_ديكود": "imap_tools.imap_utf7.utf7_decode",
    "يماب_تولس_يماب_وتف_7_وتف_7_ينكود": "imap_tools.imap_utf7.utf7_encode",
}

IMAP_TOOLS_CONSTS = {
    "يماب_تولس_كونستس_بيثون_فيرسيون_MINOR": "imap_tools.consts.PYTHON_VERSION_MINOR",
    "يماب_تولس_كونستس_رتّب_كريتيريا_CC_ASC": "imap_tools.consts.SortCriteria.CC_ASC",
    "يماب_تولس_كونستس_رتّب_كريتيريا_CC_DESC": "imap_tools.consts.SortCriteria.CC_DESC",
    "يماب_تولس_كونستس_رتّب_كريتيريا_DATE_ASC": "imap_tools.consts.SortCriteria.DATE_ASC",
    "يماب_تولس_كونستس_رتّب_كريتيريا_DATE_DESC": "imap_tools.consts.SortCriteria.DATE_DESC",
    "يماب_تولس_كونستس_رتّب_كريتيريا_FROM_ASC": "imap_tools.consts.SortCriteria.FROM_ASC",
    "يماب_تولس_كونستس_رتّب_كريتيريا_FROM_DESC": "imap_tools.consts.SortCriteria.FROM_DESC",
    "يماب_تولس_كونستس_رتّب_كريتيريا_SIZE_ASC": "imap_tools.consts.SortCriteria.SIZE_ASC",
    "يماب_تولس_كونستس_رتّب_كريتيريا_SIZE_DESC": "imap_tools.consts.SortCriteria.SIZE_DESC",
    "يماب_تولس_كونستس_رتّب_كريتيريا_TO_ASC": "imap_tools.consts.SortCriteria.TO_ASC",
    "يماب_تولس_كونستس_رتّب_كريتيريا_TO_DESC": "imap_tools.consts.SortCriteria.TO_DESC",
    "يماب_تولس_كونستس_رتّب_كريتيريا_اريفال_DT_ASC": "imap_tools.consts.SortCriteria.ARRIVAL_DT_ASC",
    "يماب_تولس_كونستس_رتّب_كريتيريا_اريفال_DT_DESC": "imap_tools.consts.SortCriteria.ARRIVAL_DT_DESC",
    "يماب_تولس_كونستس_رتّب_كريتيريا_سوبجيكت_ASC": "imap_tools.consts.SortCriteria.SUBJECT_ASC",
    "يماب_تولس_كونستس_رتّب_كريتيريا_سوبجيكت_DESC": "imap_tools.consts.SortCriteria.SUBJECT_DESC",
    "يماب_تولس_كونستس_كوديكس_وفيسيال_ريبلاسيمينت_CHAR": "imap_tools.consts.CODECS_OFFICIAL_REPLACEMENT_CHAR",
    "يماب_تولس_كونستس_ميل_بوكس_فولدير_ستاتوس_خيارات_ريسينت": "imap_tools.consts.MailBoxFolderStatusOptions.RECENT",
    "يماب_تولس_كونستس_ميل_بوكس_فولدير_ستاتوس_خيارات_ميساجيس": "imap_tools.consts.MailBoxFolderStatusOptions.MESSAGES",
    "يماب_تولس_كونستس_ميل_بوكس_فولدير_ستاتوس_خيارات_ونسين": "imap_tools.consts.MailBoxFolderStatusOptions.UNSEEN",
    "يماب_تولس_كونستس_ميل_بوكس_فولدير_ستاتوس_خيارات_ويدفاليديتي": "imap_tools.consts.MailBoxFolderStatusOptions.UIDVALIDITY",
    "يماب_تولس_كونستس_ميل_بوكس_فولدير_ستاتوس_خيارات_ويدنيكست": "imap_tools.consts.MailBoxFolderStatusOptions.UIDNEXT",
    "يماب_تولس_كونستس_ميل_ميساج_أعلام_DRAFT": "imap_tools.consts.MailMessageFlags.DRAFT",
    "يماب_تولس_كونستس_ميل_ميساج_أعلام_SEEN": "imap_tools.consts.MailMessageFlags.SEEN",
    "يماب_تولس_كونستس_ميل_ميساج_أعلام_انسويريد": "imap_tools.consts.MailMessageFlags.ANSWERED",
    "يماب_تولس_كونستس_ميل_ميساج_أعلام_ديليتيد": "imap_tools.consts.MailMessageFlags.DELETED",
    "يماب_تولس_كونستس_ميل_ميساج_أعلام_ريسينت": "imap_tools.consts.MailMessageFlags.RECENT",
    "يماب_تولس_كونستس_ميل_ميساج_أعلام_فلاجيد": "imap_tools.consts.MailMessageFlags.FLAGGED",
    "يماب_تولس_ميساج_كوديكس_وفيسيال_ريبلاسيمينت_CHAR": "imap_tools.message.CODECS_OFFICIAL_REPLACEMENT_CHAR",
    "يماب_تولس_ميلبوكس_بيثون_فيرسيون_MINOR": "imap_tools.mailbox.PYTHON_VERSION_MINOR",
    "يماب_تولس_وتيلس_بيثون_فيرسيون_MINOR": "imap_tools.utils.PYTHON_VERSION_MINOR",
    "يماب_تولس_يدل_سوبورتس_سيليكت_POLL": "imap_tools.idle.SUPPORTS_SELECT_POLL",
    "يماب_تولس_يماب_وتف_7_امبيرساند_ORD": "imap_tools.imap_utf7.AMPERSAND_ORD",
    "يماب_تولس_يماب_وتف_7_هيفين_ORD": "imap_tools.imap_utf7.HYPHEN_ORD",
}

IMPORT_MODULES = ['imap_tools', 'imap_tools.consts', 'imap_tools.errors', 'imap_tools.folder', 'imap_tools.idle', 'imap_tools.imap_utf7', 'imap_tools.mailbox', 'imap_tools.message', 'imap_tools.query', 'imap_tools.utils']
IMPORT_CHECK = r"(?<![\w.])(?:imap_tools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMAP_TOOLS_HELP = [
    "# imap_tools - مكتبة imap_tools للغة APL",
]

_IMAP_TOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _imap_tools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMAP_TOOLS_CONSTS:
        return IMAP_TOOLS_CONSTS[word]
    if word in IMAP_TOOLS_FUNCS:
        return IMAP_TOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMAP_TOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMAP_TOOLS_TOKEN.sub(_imap_tools_replace, text)
