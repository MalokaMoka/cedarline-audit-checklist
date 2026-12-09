"""Interface text in English and Arabic."""

UI = {
    "en": {
        "page_title": "Cybersecurity Audit Checklist",
        "client": "Cedarline Health Group",
        "client_caption": "Fictional client · 3 hospitals, 14 clinics, ~4,200 workforce members · HIPAA covered entity",
        "header": "**Client:** Cedarline Health Group (fictional) · **Standards:** HIPAA Security Rule & Breach Notification Rule (45 CFR Part 164), NIST CSF 2.0, NIST SP 800-66r2, HHS HPH CPGs · **Prepared by:** Malak Alaa, Berry Hassan, Sarah Mohamed, Yasmeen Farid (BINF 711, Winter 2026)",
        "language": "Language / اللغة",
        "upload": "Load an updated checklist (.xlsx)",
        "upload_help": "Optional. By default the app uses checklist.xlsx from the repository.",
        "assessed_of": "{done} of {total} items assessed",
        "not_assessed": "Not assessed",
        "open": "Open", "partial": "Partially met",
        "confirmed_high": "Confirmed high-risk gaps",
        "confirmed_high_help": "High-risk items marked Open or Partially met",
        "filters": "Filters", "domain": "Domain", "owner": "Owner", "risk": "Risk", "status": "Status",
        "hide_resolved": "Hide completed items",
        "hide_resolved_help": "Items disappear from the checklist as soon as you mark them Completed or N/A.",
        "tab_check": "📋 Checklist", "tab_prio": "🚩 Prioritized Open Items", "tab_dash": "📊 Overview", "tab_about": "ℹ️ About & Sources",
        "no_match": "No items match the filters.",
        "all_hidden": "All items in this view are resolved. Turn off 'Hide completed items' to see them.",
        "assessed_short": "assessed",
        "probe": "Follow-up probe",
        "urgency": "Urgency", "safety": "Patient safety", "score": "Priority score",
        "score_hover": "Risk × Urgency, +1 if patient safety is affected (max 13)",
        "std": "Standard & Control", "source": "Official source text",
        "explain_btn": "📖 What do these requirements say?",
        "explain_note": "Plain-language summaries for quick reference. Open the official links for the exact wording.",
        "csf_verbatim": "official CSF 2.0 text", "csf_summary": "summary",
        "interview": "Interview target", "our_owner": "Owner (our team)",
        "actions": "Associated Action Items", "evidence": "Evidence to request",
        "why": "Justification", "notes": "Audit notes / findings", "notes_ph": "What did the client say or show?",
        "prio_intro": "Every **confirmed gap** (items marked **Open** or **Partially met**), ordered by **Urgency from highest to lowest** (as the project brief requires), then by **Priority Score** within the same urgency (Risk × Urgency, +1 if the gap could affect patient safety). The list fills in as gaps are confirmed during the session. This is the remediation roadmap handed to the client at the end.",
        "top3": "Top priorities",
        "no_gaps": "No gaps confirmed yet. Items appear here when you mark them Open or Partially met during the session.",
        "not_assessed_note": "Not yet assessed ({n}, not included above; recommend follow-up): {ids}",
        "dl_roadmap": "⬇️ Download roadmap (CSV)", "dl_full": "⬇️ Download full checklist with today's statuses (CSV)",
        "dash_open_by_domain": "Confirmed gaps by domain and risk",
        "dash_progress": "Assessment progress by domain",
        "legal": "Legal basis",
        "legal_filter_help": "Show only items the law requires, or only recommended practices.",
        "legal_hover": {
            "HIPAA Required": "Named in HIPAA as Required, or a HIPAA standard that must be met. Not doing it is non-compliance.",
            "HIPAA Addressable": "Named in HIPAA as Addressable: implement it if reasonable and appropriate, otherwise document why and use an equivalent alternative (§164.306(d)(3)). Not optional.",
            "Recommended practice": "Not named in the current HIPAA text. A NIST / HHS recommendation that helps meet a HIPAA standard.",
        },
        "incident_src": "Incident source (official testimony)",
        "law_says": "What HIPAA actually requires",
        "beyond": "Beyond HIPAA (recommended)",
        "dash_legal": "Confirmed gaps by legal basis",
        "dash_legal_note": "Separates compliance gaps (the law requires them) from recommended improvements.",
        "session_note": "Statuses and notes last for this browser session. Use the download buttons to keep them.",
        "col": {"Rank": "Rank", "ID": "ID", "Domain": "Domain", "TL;DR": "TL;DR", "Risk": "Risk", "Urgency": "Urgency",
                "Patient Safety Impact": "Patient Safety", "Priority Score": "Score", "Legal Basis": "Legal Basis", "Owner": "Owner", "Status": "Status",
                "Associated Action Items": "Action Items", "Audit Notes / Findings": "Notes"},
    },
    "ar": {
        "page_title": "قائمة تدقيق الأمن السيبراني",
        "client": "مجموعة سيدرلاين الصحية",
        "client_caption": "عميل افتراضي · 3 مستشفيات و14 عيادة ونحو 4,200 موظف · جهة مشمولة بقانون HIPAA",
        "header": "**العميل:** مجموعة سيدرلاين الصحية (افتراضي) · **المعايير:** قاعدة الأمن وقاعدة الإبلاغ عن الاختراقات في HIPAA (45 CFR الجزء 164)، إطار NIST CSF 2.0، دليل NIST SP 800-66r2، أهداف HHS للأداء الأمني في القطاع الصحي · **إعداد:** ملك علاء، بيري حسن، سارة محمد، ياسمين فريد (مقرر BINF 711، شتاء 2026)",
        "language": "Language / اللغة",
        "upload": "تحميل نسخة محدّثة من القائمة (.xlsx)",
        "upload_help": "اختياري. يستخدم التطبيق افتراضيًا الملف checklist.xlsx من المستودع.",
        "assessed_of": "تم تقييم {done} من أصل {total} بندًا",
        "not_assessed": "لم يُقيَّم",
        "open": "مفتوح", "partial": "مستوفى جزئيًا",
        "confirmed_high": "فجوات مؤكدة عالية الخطورة",
        "confirmed_high_help": "بنود عالية الخطورة مُعلَّمة كمفتوحة أو مستوفاة جزئيًا",
        "filters": "عوامل التصفية", "domain": "المجال", "owner": "المسؤول", "risk": "الخطورة", "status": "الحالة",
        "hide_resolved": "إخفاء البنود المكتملة",
        "hide_resolved_help": "تختفي البنود من القائمة فور تعليمها كمكتملة أو غير منطبقة.",
        "tab_check": "📋 قائمة التدقيق", "tab_prio": "🚩 البنود المفتوحة حسب الأولوية", "tab_dash": "📊 نظرة عامة", "tab_about": "ℹ️ حول المشروع والمصادر",
        "no_match": "لا توجد بنود مطابقة لعوامل التصفية.",
        "all_hidden": "جميع البنود في هذا العرض تمت معالجتها. أوقف خيار «إخفاء البنود المكتملة» لعرضها.",
        "assessed_short": "تم تقييمها",
        "probe": "سؤال متابعة",
        "urgency": "الإلحاح", "safety": "سلامة المرضى", "score": "درجة الأولوية",
        "score_hover": "الخطورة × الإلحاح، +1 إذا تأثرت سلامة المرضى (الحد الأقصى 13)",
        "std": "المعيار والضابط", "source": "النص الرسمي للمصدر",
        "explain_btn": "📖 ماذا تقول هذه المتطلبات؟",
        "explain_note": "ملخصات مبسطة للرجوع السريع (باللغة الإنجليزية، لغة المصدر الرسمي). افتح الروابط الرسمية للصياغة الدقيقة.",
        "csf_verbatim": "النص الرسمي لـ CSF 2.0", "csf_summary": "ملخص",
        "interview": "الجهة التي نسألها", "our_owner": "المسؤول (فريقنا)",
        "actions": "الإجراءات المرتبطة", "evidence": "الأدلة المطلوبة",
        "why": "المبرر", "notes": "ملاحظات / نتائج التدقيق", "notes_ph": "ماذا قال العميل أو ماذا عرض؟",
        "prio_intro": "كل **الفجوات المؤكدة** (البنود المعلَّمة **مفتوح** أو **مستوفى جزئيًا**)، مرتبة حسب **الإلحاح من الأعلى إلى الأدنى** (كما يشترط وصف المشروع)، ثم حسب **درجة الأولوية** داخل مستوى الإلحاح نفسه (الخطورة × الإلحاح، +1 إذا كانت الفجوة تمس سلامة المرضى). تمتلئ القائمة كلما تأكدت فجوة أثناء الجلسة. هذه خارطة طريق المعالجة التي تُسلَّم للعميل في النهاية.",
        "top3": "أهم الأولويات",
        "no_gaps": "لا توجد فجوات مؤكدة بعد. تظهر البنود هنا عند تعليمها كمفتوحة أو مستوفاة جزئيًا أثناء الجلسة.",
        "not_assessed_note": "لم تُقيَّم بعد ({n}، غير مدرجة أعلاه؛ يُوصى بمتابعتها): {ids}",
        "dl_roadmap": "⬇️ تنزيل خارطة الطريق (CSV)", "dl_full": "⬇️ تنزيل القائمة كاملة بحالات اليوم (CSV)",
        "dash_open_by_domain": "الفجوات المؤكدة حسب المجال والخطورة",
        "dash_progress": "تقدم التقييم حسب المجال",
        "legal": "الأساس القانوني",
        "legal_filter_help": "اعرض البنود التي يشترطها القانون فقط، أو الممارسات الموصى بها فقط.",
        "legal_hover": {
            "HIPAA Required": "مذكور في HIPAA كمطلب إلزامي، أو معيار في HIPAA يجب الالتزام به. عدم تطبيقه يعني عدم الامتثال.",
            "HIPAA Addressable": "مذكور في HIPAA كمواصفة قابلة للتقييم: تُطبَّق إذا كانت معقولة ومناسبة، وإلا يُوثَّق السبب ويُستخدم بديل مكافئ (§164.306(d)(3)). ليست اختيارية.",
            "Recommended practice": "غير مذكور في نص HIPAA الحالي. توصية من NIST أو HHS تساعد على الوفاء بأحد معايير HIPAA.",
        },
        "incident_src": "مصدر الحادثة (شهادة رسمية)",
        "law_says": "ما يشترطه HIPAA فعليًا",
        "beyond": "ما بعد HIPAA (موصى به)",
        "dash_legal": "الفجوات المؤكدة حسب الأساس القانوني",
        "dash_legal_note": "يفصل بين فجوات الامتثال (التي يشترطها القانون) والتحسينات الموصى بها.",
        "session_note": "تبقى الحالات والملاحظات طوال جلسة المتصفح هذه. استخدم أزرار التنزيل لحفظها.",
        "col": {"Rank": "الترتيب", "ID": "الرمز", "Domain": "المجال", "TL;DR": "الملخص", "Risk": "الخطورة", "Urgency": "الإلحاح",
                "Patient Safety Impact": "سلامة المرضى", "Priority Score": "الدرجة", "Legal Basis": "الأساس القانوني", "Owner": "المسؤول", "Status": "الحالة",
                "Associated Action Items": "الإجراءات", "Audit Notes / Findings": "الملاحظات"},
    },
}

VALUES = {
    "ar": {
        "Not Assessed": "لم يُقيَّم", "Open": "مفتوح", "Partially met": "مستوفى جزئيًا", "Completed": "مكتمل", "N/A": "غير منطبق",
        "High": "عالية", "Medium": "متوسطة", "Low": "منخفضة",
        "Immediate": "فوري", "1–2 Weeks": "خلال 1–2 أسبوع", "1–3 Months": "خلال 1–3 أشهر", "3–6 Months": "خلال 3–6 أشهر",
        "Yes": "نعم", "No": "لا",
        "HIPAA Required": "إلزامي في HIPAA", "HIPAA Addressable": "قابل للتقييم في HIPAA (Addressable)",
        "Recommended practice": "ممارسة موصى بها",
        "Malak Alaa": "ملك علاء", "Berry Hassan": "بيري حسن", "Sarah Mohamed": "سارة محمد", "Yasmeen Farid": "ياسمين فريد",
    }
}

ABOUT = {
    "en": """
### Client scenario (fictional)
Cedarline Health Group runs 3 hospitals and 14 outpatient clinics in the US (a HIPAA covered entity), with about
4,200 workforce members. Key facts that shape this audit: one shared EHR; cloud-hosted PACS imaging; a telehealth
service; a cardiac remote patient-monitoring program with devices in patients' homes; an outsourced IT help desk;
and 8 Brookfield clinics acquired last year that still run on separate IT.

### Scoring
| Field | Values |
|---|---|
| Risk / Severity | High = 3, Medium = 2, Low = 1 |
| Urgency | Immediate = 4, 1–2 Weeks = 3, 1–3 Months = 2, 3–6 Months = 1 |
| Patient Safety Impact | Yes adds +1 |
| **Priority Score** | Risk × Urgency (+1), maximum 13 |
| **Order of the prioritized list** | Urgency first (highest to lowest), then Priority Score |

**Status values:** Not Assessed = no conclusion reached yet (every item starts here) · Open = gap identified after
reviewing the client's answer and evidence · Partially met = some requirements implemented, gaps remain · Completed =
evidence confirms the control is met · N/A = does not apply (with justification). Only Open and Partially met items go on
the prioritized roadmap; items still Not Assessed at the end are listed separately for follow-up.

### Standards used
- **HIPAA Security Rule**: 45 CFR Part 164, Subpart C (§§164.302–164.318), the rule currently in force. [eCFR](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C)
- **HIPAA Breach Notification Rule**: 45 CFR Part 164, Subpart D (§§164.400–164.414). [eCFR](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D)
- **NIST Cybersecurity Framework 2.0**: NIST CSWP 29 (Feb 2024); subcategory IDs are in Appendix A. [PDF](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
- **NIST SP 800-66 Rev. 2**: Implementing the HIPAA Security Rule (Feb 2024); Section 5 key activities, Appendix D crosswalk. [PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-66r2.pdf)
- **HHS HPH Cybersecurity Performance Goals**: 10 Essential + 10 Enhanced voluntary goals (Jan 2024). [HHS](https://hhscyber.hhs.gov/cybersecurity-performance-goals.html)
- **HHS HC3 Sector Alert**: Social Engineering Attacks Targeting IT Help Desks in the Health Sector (Apr 2024). [PDF](https://www.hhs.gov/sites/default/files/help-desk-social-engineering-sector-alert-tlpclear.pdf)
- **Real-incident sources (Change Healthcare, 2024)**, used for IAM-02, GOV-08 and VEN-02: UnitedHealth CEO Andrew Witty's official testimony that attackers used compromised credentials on a Change Healthcare Citrix portal without multi-factor authentication. [Written testimony, House Energy & Commerce, May 1, 2024 (PDF)](https://docs.house.gov/meetings/IF/IF02/20240501/117242/HHRG-118-IF02-Wstate-WittyS-20240501-U5.pdf) · [Senate Finance hearing transcript (GovInfo)](https://www.govinfo.gov/content/pkg/CHRG-118shrg63595/html/CHRG-118shrg63595.htm)

### Legal requirement vs. recommended practice
Every item has a **Legal basis** label, describing the core control its audit question asks about:

| Label | Meaning |
|---|---|
| ⚖️ **HIPAA Required** | A Required implementation specification, a HIPAA standard with no separate specifications (the standard itself must be met, §164.306(c)), or a Breach Notification / business associate contract rule. Not doing it is non-compliance. |
| ⚖️ **HIPAA Addressable** | An Addressable specification. **Addressable does not mean optional**: under §164.306(d)(3) it must be implemented if reasonable and appropriate; otherwise the entity documents why and implements an equivalent alternative if reasonable and appropriate. |
| 💡 **Recommended practice** | Not named in the current HIPAA text. A NIST CSF 2.0 / HHS CPG recommendation that helps meet the HIPAA standard cited (for example MFA, network segmentation, EDR, penetration testing). |

Each item also shows **What HIPAA actually requires** and what it asks **Beyond HIPAA (recommended)**, so a control is never
presented as a legal mandate when it is a best practice. NIST CSF 2.0 describes outcomes, not mandatory methods, and the
HHS CPGs are voluntary goals; neither replaces HIPAA.

**Proposed HIPAA update:** HHS proposed a major Security Rule update on Jan 6, 2025 (it would require, for example, MFA,
encryption, network segmentation, anti-malware, vulnerability scans and penetration tests). It is not final, and HHS's
2026 regulatory agenda moved final action to July 2027 at the earliest, so this checklist cites the rule currently in force.
[HHS fact sheet](https://www.hhs.gov/hipaa/for-professionals/security/hipaa-security-rule-nprm/factsheet/index.html)
""",
    "ar": """
### سيناريو العميل (افتراضي)
تدير مجموعة سيدرلاين الصحية 3 مستشفيات و14 عيادة خارجية في الولايات المتحدة (جهة مشمولة بقانون HIPAA)، ويعمل بها نحو
4,200 موظف. الحقائق الرئيسية التي تشكّل هذا التدقيق: سجل صحي إلكتروني (EHR) موحّد؛ نظام أشعة PACS مستضاف سحابيًا؛ خدمة
رعاية صحية عن بُعد؛ برنامج لمراقبة القلب عن بُعد بأجهزة في منازل المرضى؛ مكتب دعم فني خارجي؛ و8 عيادات «بروكفيلد»
تم الاستحواذ عليها العام الماضي ولا تزال تعمل على أنظمة تقنية منفصلة.

### طريقة التقييم
| الحقل | القيم |
|---|---|
| الخطورة | عالية = 3، متوسطة = 2، منخفضة = 1 |
| الإلحاح | فوري = 4، خلال 1–2 أسبوع = 3، خلال 1–3 أشهر = 2، خلال 3–6 أشهر = 1 |
| التأثير على سلامة المرضى | «نعم» تضيف +1 |
| **درجة الأولوية** | الخطورة × الإلحاح (+1)، الحد الأقصى 13 |
| **ترتيب قائمة الأولويات** | الإلحاح أولًا (من الأعلى إلى الأدنى)، ثم درجة الأولوية |

**قيم الحالة:** لم يُقيَّم = لم نصل إلى نتيجة بعد (كل البنود تبدأ هنا) · مفتوح = فجوة تأكدت بعد مراجعة إجابة العميل
وأدلته · مستوفى جزئيًا = بعض المتطلبات مطبقة مع بقاء فجوات · مكتمل = الأدلة تؤكد استيفاء الضابط · غير منطبق = لا ينطبق
(مع ذكر السبب). تدخل خارطة الأولويات البنود المفتوحة والمستوفاة جزئيًا فقط؛ أما البنود التي لم تُقيَّم حتى النهاية فتُذكر
منفصلة للمتابعة.

### المعايير المستخدمة
- **قاعدة الأمن في HIPAA**: ‏45 CFR الجزء 164، الجزء الفرعي C (§§164.302–164.318)، وهي القاعدة السارية حاليًا. [eCFR](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C)
- **قاعدة الإبلاغ عن الاختراقات في HIPAA**: ‏45 CFR الجزء 164، الجزء الفرعي D (§§164.400–164.414). [eCFR](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D)
- **إطار NIST للأمن السيبراني 2.0**: ‏NIST CSWP 29 (فبراير 2024)؛ رموز الفئات الفرعية في الملحق A. [PDF](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
- **دليل NIST SP 800-66 الإصدار 2**: تطبيق قاعدة الأمن في HIPAA (فبراير 2024)؛ الأنشطة الرئيسية في القسم 5 وجدول المطابقة في الملحق D. [PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-66r2.pdf)
- **أهداف HHS للأداء الأمني في القطاع الصحي**: ‏10 أهداف أساسية و10 متقدمة طوعية (يناير 2024). [HHS](https://hhscyber.hhs.gov/cybersecurity-performance-goals.html)
- **تنبيه HHS HC3 للقطاع**: هجمات الهندسة الاجتماعية التي تستهدف مكاتب الدعم الفني في القطاع الصحي (أبريل 2024). [PDF](https://www.hhs.gov/sites/default/files/help-desk-social-engineering-sector-alert-tlpclear.pdf)
- **مصادر الحادثة الحقيقية (Change Healthcare، 2024)**، مستخدمة في IAM-02 وGOV-08 وVEN-02: الشهادة الرسمية للرئيس التنفيذي لـ UnitedHealth أندرو ويتي بأن المهاجمين استخدموا بيانات دخول مخترقة على بوابة Citrix لدى Change Healthcare لم تكن عليها المصادقة متعددة العوامل. [الشهادة المكتوبة أمام لجنة الطاقة والتجارة بمجلس النواب، 1 مايو 2024 (PDF)](https://docs.house.gov/meetings/IF/IF02/20240501/117242/HHRG-118-IF02-Wstate-WittyS-20240501-U5.pdf) · [محضر جلسة لجنة المالية بمجلس الشيوخ (GovInfo)](https://www.govinfo.gov/content/pkg/CHRG-118shrg63595/html/CHRG-118shrg63595.htm)

### المطلب القانوني مقابل الممارسة الموصى بها
لكل بند تصنيف **«الأساس القانوني»** يصف الضابط الأساسي الذي يسأل عنه سؤال التدقيق:

| التصنيف | المعنى |
|---|---|
| ⚖️ **إلزامي في HIPAA** | مواصفة تنفيذ إلزامية، أو معيار في HIPAA ليس له مواصفات منفصلة (فيجب الالتزام بالمعيار نفسه، §164.306(c))، أو قاعدة من قواعد الإبلاغ عن الاختراقات أو عقود شركاء الأعمال. عدم تطبيقه يعني عدم الامتثال. |
| ⚖️ **قابل للتقييم في HIPAA (Addressable)** | مواصفة قابلة للتقييم. **وهي ليست اختيارية**: وفق §164.306(d)(3) يجب تطبيقها إذا كانت معقولة ومناسبة؛ وإلا توثّق الجهة السبب وتطبّق بديلًا مكافئًا إن كان معقولًا ومناسبًا. |
| 💡 **ممارسة موصى بها** | غير مذكورة في نص HIPAA الحالي. توصية من NIST CSF 2.0 أو أهداف HHS (CPG) تساعد على الوفاء بمعيار HIPAA المذكور (مثل MFA وتقسيم الشبكة وEDR واختبار الاختراق). |

ويعرض كل بند أيضًا **ما يشترطه HIPAA فعليًا** و**ما بعد HIPAA (موصى به)**، حتى لا تُقدَّم أي ممارسة جيدة على أنها إلزام قانوني.
فإطار NIST CSF 2.0 يصف نتائج لا طرقًا إلزامية، وأهداف HHS طوعية؛ ولا يحل أي منهما محل HIPAA.

**التحديث المقترح لـ HIPAA:** اقترحت HHS تحديثًا كبيرًا لقاعدة الأمن في 6 يناير 2025 (سيشترط مثلًا MFA والتشفير وتقسيم
الشبكة والحماية من البرمجيات الخبيثة وفحص الثغرات واختبار الاختراق). لم يصبح نهائيًا، وقد أجّلت أجندة HHS التنظيمية لعام 2026
الإجراء النهائي إلى يوليو 2027 على الأقل، لذا تستند هذه القائمة إلى القاعدة السارية حاليًا.
[صفحة HHS التعريفية](https://www.hhs.gov/hipaa/for-professionals/security/hipaa-security-rule-nprm/factsheet/index.html)
""",
}
