#!/usr/bin/env python3
"""Generate index.html and ar/index.html from data/.

    python3 scripts/build.py

One template, two dictionaries: the English and Arabic pages are built from the
same markup, so they cannot drift apart. Project copy comes from
data/projects.json, credentials from data/certs.json. No dependencies beyond
the standard library.
"""

from __future__ import annotations

import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SITE = "https://ahmedmarzouk-ai.github.io"

T = {
    "en": {
        "lang": "en",
        "dir": "ltr",
        "home": "./",
        "other": "ar/",
        "other_label": "العربية",
        "other_lang": "ar",
        "title": "Ahmed Marzouk — computer vision, Arabic NLP, and the hardware to run them on",
        "description": (
            "Ahmed Marzouk is an AI and Data Science student at Menoufia National "
            "University, Egypt. Computer vision, Arabic NLP, an autonomous rover, and "
            "four MaharaTech certificates with the PDFs attached."
        ),
        "skip": "Skip to content",
        "brand_role": "AI &amp; Data Science",
        "nav": [("work", "Work"), ("rover", "Rover"), ("credentials", "Credentials"),
                ("about", "About"), ("contact", "Contact")],
        "nav_label": "Sections",
        "lang_switch": "النسخة العربية",

        "eyebrow": "AI &amp; Data Science · Menoufia National University · class of 2028",
        "thesis": (
            "I build systems that read Arabic, and systems that see the room in front of "
            "them, then measure both until the numbers stop flattering me."
        ),
        "hero_meta": ["Tanta, Gharbia, Egypt", "Open to AI and ML internships, Egypt and remote"],
        "cta_work": "See the work",
        "cta_mail": "Write to me",
        "hero_cap": "At the stand with the rover. Faculty of Engineering exhibition, 2026.",
        "hero_fig": "Fig. 1",

        "readouts": [
            ("58/60", "injected leaks caught, and no false flags"),
            ("0.836", "macro F1, five Arabic dialects, 29,249 tweets"),
            ("44.0/s", "Arabic NLP endpoint, one vCPU, 22 ms median"),
            ("0.649", "ESC-50 accuracy from scratch, 595k parameters"),
        ],

        "work_kicker": "01 — Selected work",
        "work_h": "Twenty-two repositories, each with a number that could embarrass it.",
        "work_lede": (
            "Every figure below is read from that repository's own results file, produced "
            "by a run on one CPU core. Where a result is bad, the card says so. Open a row "
            "to see the figure behind the number."
        ),
        "repo": "Repository",
        "repo_note": "on GitHub",

        "rover_kicker": "02 — Case study",
        "rover_h": "The rover: a robot that has to work in a room with people in it.",
        "rover_p1": (
            "I built this with one teammate for the Robotics course: a four-wheeled car on "
            "two microcontrollers that senses its surroundings with range sensors, builds a "
            "local map, plans a route in a browser window, and drives itself around obstacles. "
            "An ESP32 is the master, an Arduino Uno handles the low-level drive, and the two "
            "talk over a serial link."
        ),
        "rover_p2": (
            "Nothing leaves the table. There is no camera, no internet connection and no cloud "
            "service anywhere in the pipeline, which is the whole point of the design: it has to "
            "work in a warehouse aisle or a GPS-denied basement. Navigation runs a Dynamic A* "
            "planner in a browser UI, and a small MLP controller smooths the drive commands. "
            "Motor timing is hardware PWM on Timer1, and the power rail carries 400 µF of "
            "decoupling so the motors cannot brown out the logic."
        ),
        "rover_measured_h": "Measured",
        "rover_measured": (
            "It runs, it builds a local map, and it avoids obstacles in front of an examining "
            "panel at the faculty exhibition. The design, the firmware and the planner were all "
            "demonstrated live."
        ),
        "rover_open_h": "Not measured yet",
        "rover_open": (
            "Avoidance success rate over a fixed course, path efficiency against the planned "
            "route, control-loop jitter, odometry drift. Those need a bench day, and I would "
            "rather publish them when they exist than put a number on a poster."
        ),
        "rover_specs": [
            ("Compute", "ESP32 master, Arduino Uno slave"),
            ("Sensing", "Range sensors, no camera"),
            ("Mapping", "Local 2D grid, 3D voxel exploration"),
            ("Planning", "Dynamic A* in the browser, MLP controller"),
            ("Drive", "4WD, hardware Timer1 PWM"),
            ("Cloud", "None. Fully offline by design"),
            ("Team", "Two people. I was the coordinator"),
            ("Supervisor", "Dr. Emad El-Sheikh"),
            ("Result", "First place, Faculty of Artificial Intelligence, 2026"),
        ],
        "rover_figs": [
            ("rover-demo", "Ahmed demonstrating the rover to a panel of examiners while it drives on the floor.", "Demonstrating to the examining panel."),
            ("hardware", "The rover and a small smart car on a desk, wiring and sensors visible.", "The hardware: two microcontrollers, sensor turret, motor driver."),
            ("stand", "The project stand seen from the front, with the poster and the rover on the table.", "The stand, poster and rover together."),
        ],

        "cred_kicker": "03 — Credentials",
        "cred_h": "Four certificates from MaharaTech, one from the Faculty of Engineering.",
        "cred_lede": (
            "MaharaTech is the training platform of Egypt's Ministry of Communications and "
            "Information Technology. Every document below is the file the issuer sent me, with "
            "its credential ID where one exists, so nothing here has to be taken on trust."
        ),
        "cred_issued": "Issued",
        "cred_length": "Length",
        "cred_id": "Credential ID",
        "cred_open": "Open the certificate",
        "cred_en": "English PDF",
        "cred_ar": "Arabic PDF",
        "cred_alt": "Also issued in Arabic with its own ID",
        "cred_project": "Project",
        "cred_image": "Open the certificate · image",
        "cred_image_alt": "The faculty's certificate of thanks and appreciation, naming the rover project, the supervisor and the Robotics course.",
        "cred_image_cap": "Issued by the Faculty of Engineering for the rover, named on the certificate.",
        "award_tag": "His own account",
        "award_h": "First place, Faculty of Artificial Intelligence, 2026",
        "award_p": (
            "The rover took first place in the Faculty of Artificial Intelligence at Menoufia "
            "National University in 2026. It was built for the Robotics course under Dr. Emad "
            "El-Sheikh, and the Faculty of Engineering exhibited it at its Engineering Projects "
            "Exhibition, which is where the appreciation certificate above comes from. The "
            "placing itself has no paper: this paragraph is my own account of it."
        ),
        "award_cap": "The faculty's exhibition of engineering projects, 2026.",
        "also_h": "Also completed, no certificate issued",
        "also": [
            ("Apr 2025", "Learn HTML &amp; CSS"),
            ("Apr 2025", "JavaScript"),
            ("Apr 2025", "TypeScript Fundamentals"),
            ("Apr 2025", "Implementing DevSecOps with OWASP tools"),
            ("Nov 2024", "Getting started as a freelancer (Khamsat), sign language"),
            ("Jun 2026", "Learn HTML &amp; CSS, revisited"),
        ],
        "also_note": "MaharaTech records these as completions only. They are listed here as that, nothing more.",

        "about_kicker": "04 — About",
        "about_h": "The short version.",
        "about_p1": (
            "I am studying AI and Data Science at Menoufia National University in Egypt, "
            "graduating in 2028. Most of what I build sits where Arabic text meets computer "
            "vision: OCR for Arabic script, dialect identification, and the unglamorous "
            "evaluation work that tells you whether a model actually improved."
        ),
        "about_p2": (
            "Outside coursework I build hardware, because a number on a screen is not the same "
            "as something that moves. The rover is the one that got examined by a panel. I work "
            "in Python and PyTorch by default, C++ when a microcontroller is involved, and I "
            "trust a measured baseline over a leaderboard screenshot."
        ),
        "facts": [
            ("Based", "Tanta, Gharbia, Egypt"),
            ("Studying", "AI &amp; Data Science, Menoufia National University, class of 2028"),
            ("Focus", "Computer vision, Arabic NLP, embedded systems"),
            ("Open to", "AI and ML internships, Egypt and remote"),
            ("Languages", "Arabic (native), English (intermediate)"),
        ],
        "edu_h": "Education",
        "edu": [
            ("University", "Menoufia National University"),
            ("Faculty", "Artificial Intelligence"),
            ("Department", "Data Science"),
            ("Expected", "Graduating 2028"),
            ("Before that", "MaharaTech, Coursera, Black Academy, Khatwetak El-Oula"),
            ("Self-study", "Harvard online AI material, no certificate claimed"),
        ],
        "speaking_h": "Speaking",
        "speaking": [
            ("Khatwetak El-Oula Fel-Barmaga", "Speaker on the AI track: a session for people starting from zero, on the concepts and on the paths that lead somewhere.", "AI track"),
            ("Google Developer Groups", "Technical sessions at GDG community events, to developer and student audiences.", "Speaker"),
            ("Future Eyes Conference", "Spoke at the conference on AI and technology topics.", "Speaker"),
            ("AI conferences and university events", "Multiple AI conferences and university technology events, mostly on where the field is going and how a student gets into it.", "Speaker"),
        ],
        "speak_figs": [
            ("teaching-class", "Ahmed presenting to a classroom with a screen behind him.", "Teaching a class session."),
            ("creativa-session", "Ahmed speaking at Creativa Tanta.", "A session at Creativa Tanta."),
        ],
        "lead_h": "Leadership",
        "lead": [
            ("Shabab Mostadam Foundation", "Deputy Chair, Digital Transformation Committee", "The committee's technology and digital work at central level, across the foundation.", "Current"),
            ("Shabab Mostadam Foundation", "General Coordinator, Gharbia Governorate", "Teams and initiatives involving up to 400 participants, activity organisation and youth development.", "Current"),
            ("Youth Union to Support Egypt", "General Coordinator, Gharbia Governorate", "The same governorate coordination role, in the union.", ""),
            ("Youth Union to Support Egypt", "Head of Public Relations, central level", "Public relations for the central committee, across governorates.", ""),
            ("Youth Union to Support Egypt", "Head of the AI Committee", "Chairing the union's artificial intelligence committee at governorate level.", ""),
            ("Menoufia National University", "Head of the Media Committee", "Media committee head and public relations team leader.", ""),
        ],
        "stack_h": "Working with",
        "stack": [
            ("Languages", ["Python", "C/C++", "SQL", "JavaScript", "HTML", "CSS"]),
            ("Machine learning", ["PyTorch", "TensorFlow", "scikit-learn", "NumPy", "model evaluation"]),
            ("Computer vision", ["OpenCV", "image processing", "feature detection", "feature matching"]),
            ("Arabic NLP", ["normalisation", "dialect identification", "corpus cleaning", "CRF tagging"]),
            ("Serving", ["FastAPI", "ONNX Runtime", "int8 quantisation", "latency measurement", "Docker basics"]),
            ("Hardware", ["ESP32", "Arduino", "PWM", "serial links"]),
        ],

        "contact_kicker": "05 — Contact",
        "contact_h": "Write to me. I answer.",
        "contact_p": (
            "Open to AI and ML internships in Egypt and remote. The code is public, so start "
            "there, or write to me directly."
        ),
        "contact_links": [
            ("Email", "ahmedgoucodj@gmail.com", "mailto:ahmedgoucodj@gmail.com"),
            ("GitHub", "AhmedMarzouk-AI", "https://github.com/AhmedMarzouk-AI"),
            ("LinkedIn", "ahmed-marzouk", "https://www.linkedin.com/in/ahmed-marzouk-5ab797406"),
            ("WhatsApp", "+20 100 492 0562", "https://wa.me/201004920562"),
            ("Facebook", "Ahmed Marzouk", "https://www.facebook.com/share/1Ci8k9grT2/"),
            ("Instagram", "ahmed_marzouk_100", "https://www.instagram.com/ahmed_marzouk_100"),
        ],
        "qr_cap": "Scan to open this page",
        "foot": "© 2026 Ahmed Marzouk · Tanta, Egypt",
        "foot_note": "One static page, no framework, no trackers.",
    },
    "ar": {
        "lang": "ar",
        "dir": "rtl",
        "home": "../",
        "other": "../",
        "other_label": "English",
        "other_lang": "en",
        "title": "أحمد مرزوق — رؤية حاسوبية، ومعالجة لغة عربية، والعتاد الذي يشغّلها",
        "description": (
            "أحمد مرزوق، طالب ذكاء اصطناعي وعلوم بيانات في جامعة المنوفية الأهلية. رؤية "
            "حاسوبية، ومعالجة لغة عربية، وروفر مستقل، وأربع شهادات من مهارتك بملفاتها."
        ),
        "skip": "تخطَّ إلى المحتوى",
        "brand_role": "ذكاء اصطناعي وعلوم بيانات",
        "nav": [("work", "الشغل"), ("rover", "الروفر"), ("credentials", "الشهادات"),
                ("about", "عني"), ("contact", "تواصل")],
        "nav_label": "أقسام الصفحة",
        "lang_switch": "English version",

        "eyebrow": "ذكاء اصطناعي وعلوم بيانات · جامعة المنوفية الأهلية · دفعة 2028",
        "thesis": (
            "أبني أنظمة تقرأ العربية، وأنظمة ترى الغرفة التي أمامها، ثم أقيس الاثنين حتى "
            "تكفّ الأرقام عن مجاملتي."
        ),
        "hero_meta": ["طنطا، الغربية، مصر", "متاح لتدريب في الذكاء الاصطناعي وتعلّم الآلة، في مصر أو عن بُعد"],
        "cta_work": "شوف الشغل",
        "cta_mail": "اكتب لي",
        "hero_cap": "عند المنصة مع الروفر. معرض كلية الهندسة، 2026.",
        "hero_fig": "شكل 1",

        "readouts": [
            ("58/60", "تسريبًا مزروعًا وُجد من 60، وبلا أي اتهام خاطئ"),
            ("0.836", "ماكرو F1 على خمس لهجات عربية و29,249 تغريدة"),
            ("44.0/s", "طلبًا في الثانية من نقطة عربية على نواة واحدة، 22 مللي ثانية وسيط"),
            ("0.649", "دقة على ESC-50 من الصفر، 595 ألف معامل"),
        ],

        "work_kicker": "01 — شغل مختار",
        "work_h": "اثنان وعشرون مستودعًا، ولكل واحد رقم يمكن أن يحرجه.",
        "work_lede": (
            "كل رقم هنا مقروء من ملف النتائج داخل المستودع نفسه، وناتج عن تشغيل على نواة "
            "واحدة. وحيث تكون النتيجة سيئة، تقولها البطاقة. افتح أي صف لترى الشكل الذي "
            "يقف وراء الرقم."
        ),
        "repo": "المستودع",
        "repo_note": "على GitHub",

        "rover_kicker": "02 — حالة مفصّلة",
        "rover_h": "الروفر: روبوت لازم يشتغل في غرفة فيها ناس.",
        "rover_p1": (
            "بنيته مع زميل واحد في مقرر الروبوتيكس: سيارة بأربع عجلات على متحكّمين دقيقين، "
            "تستشعر ما حولها بحساسات مسافة، وتبني خريطة محلية، وتخطّط مسارها في نافذة "
            "متصفح، ثم تقود نفسها حول العوائق. الـESP32 هو المتحكّم الرئيسي، وArduino Uno "
            "يتولّى القيادة منخفضة المستوى، وبينهما رابط تسلسلي."
        ),
        "rover_p2": (
            "لا شيء يخرج من الطاولة: لا كاميرا، ولا اتصال بالإنترنت، ولا خدمة سحابية في أي "
            "جزء من المسار، وهذا هو مقصد التصميم كله، أن يعمل في ممر مخزن أو قبو بلا GPS. "
            "الملاحة بمخطّط Dynamic A* في واجهة متصفح، ومتحكّم MLP صغير ينعّم أوامر القيادة. "
            "توقيت المحركات PWM عتادي على المؤقّت Timer1، وعلى خط الطاقة 400 ميكروفاراد من "
            "العزل حتى لا تُسقط المحركات الجهد عن المنطق."
        ),
        "rover_measured_h": "ما قيس",
        "rover_measured": (
            "الروفر يعمل، ويبني خريطة محلية، ويتجنّب العوائق أمام لجنة تحكيم في معرض "
            "الكلية. التصميم والبرمجيات والمخطّط عُرضت كلها مباشرة."
        ),
        "rover_open_h": "ما لم يُقس بعد",
        "rover_open": (
            "نسبة نجاح تجنّب العوائق على مسار ثابت، وكفاءة المسار مقابل الخطّة، وتذبذب حلقة "
            "التحكّم، وانحراف حساب المسافة. هذه تحتاج يوم قياسات، وأفضّل أن أنشرها حين تصبح "
            "موجودة بدل أن أضع رقمًا على بوستر."
        ),
        "rover_specs": [
            ("الحوسبة", "ESP32 رئيسي، وArduino Uno مساعد"),
            ("الاستشعار", "حساسات مسافة، بلا كاميرا"),
            ("الخريطة", "شبكة محلية ثنائية الأبعاد، واستكشاف ثلاثي"),
            ("التخطيط", "Dynamic A* في المتصفح، ومتحكّم MLP"),
            ("الدفع", "أربع عجلات، PWM عتادي على Timer1"),
            ("السحابة", "لا شيء. يعمل دون اتصال بالتصميم"),
            ("الفريق", "شخصان. كنت المنسّق"),
            ("الإشراف", "د. عماد الشيخ"),
            ("النتيجة", "المركز الأول، كلية الذكاء الاصطناعي، 2026"),
        ],
        "rover_figs": [
            ("rover-demo", "أحمد يشرح الروفر للجنة وهو يتحرك على الأرض.", "الشرح أمام لجنة التحكيم."),
            ("hardware", "الروفر وسيارة صغيرة على مكتب، والأسلاك والحساسات ظاهرة.", "العتاد: متحكّمان، وبرج حساسات، ودرايفر محركات."),
            ("stand", "منصة العرض من الأمام، والبورستر والروفر على الطاولة.", "المنصة والبورستر والروفر."),
        ],

        "cred_kicker": "03 — الشهادات",
        "cred_h": "أربع شهادات من مهارتك، وواحدة من كلية الهندسة.",
        "cred_lede": (
            "مهارتك هي منصة تدريب وزارة الاتصالات وتكنولوجيا المعلومات. كل مستند هنا هو "
            "الملف الذي أرسلته الجهة المانحة، ومعه رقم الشهادة حيث يوجد، فلا شيء هنا يؤخذ على "
            "الثقة."
        ),
        "cred_issued": "صدرت",
        "cred_length": "المدة",
        "cred_id": "رقم الشهادة",
        "cred_open": "افتح الشهادة",
        "cred_en": "PDF بالإنجليزية",
        "cred_ar": "PDF بالعربية",
        "cred_alt": "صدرت أيضًا بالعربية برقم آخر",
        "cred_project": "المشروع",
        "cred_image": "افتح الشهادة · صورة",
        "cred_image_alt": "شهادة شكر وتقدير من كلية الهندسة، مكتوب فيها اسم مشروع الروفر والمشرف والمقرر.",
        "cred_image_cap": "صادرة من كلية الهندسة عن الروفر، والاسم مكتوب على الشهادة.",
        "award_tag": "روايتي أنا",
        "award_h": "المركز الأول، كلية الذكاء الاصطناعي، 2026",
        "award_p": (
            "حصل الروفر على المركز الأول في كلية الذكاء الاصطناعي بجامعة المنوفية الأهلية "
            "عام 2026. أُنجز لمقرر الروبوتيك بإشراف د. عماد الشيخ، وعرضته كلية الهندسة في "
            "معرضها للمشاريع الهندسية، ومن هناك جاءت شهادة الشكر والتقدير أعلاه. المركز الأول "
            "نفسه بلا ورقة: هذه الفقرة روايتي أنا عنه."
        ),
        "award_cap": "معرض الكلية للمشاريع الهندسية، 2026.",
        "also_h": "وأيضًا أُكملت، بلا شهادة صادرة",
        "also": [
            ("أبريل 2025", "Learn HTML &amp; CSS"),
            ("أبريل 2025", "JavaScript"),
            ("أبريل 2025", "TypeScript Fundamentals"),
            ("أبريل 2025", "Implementing DevSecOps with OWASP tools"),
            ("نوفمبر 2024", "Getting started as a freelancer (Khamsat)، بلغة الإشارة"),
            ("يونيو 2026", "Learn HTML &amp; CSS، مرة أخرى"),
        ],
        "also_note": "مهارتك تسجّل هذه كمقررات مكتملة فقط. هي مذكورة هنا كذلك، ولا أكثر.",

        "about_kicker": "04 — عني",
        "about_h": "النسخة القصيرة.",
        "about_p1": (
            "أدرس الذكاء الاصطناعي وعلوم البيانات في جامعة المنوفية الأهلية، وأتخرّج في 2028. "
            "معظم ما أبنيه يقع عند تقاطع النص العربي مع الرؤية الحاسوبية: تعرّف على الحروف "
            "العربية، وتحديد اللهجة، وعمل التقييم غير اللافت الذي يخبرك هل تحسّن النموذج فعلًا "
            "أم لا."
        ),
        "about_p2": (
            "خارج الدراسة أبني أجهزة، لأن رقمًا على شاشة ليس مثل شيء يتحرّك. الروفر هو ما "
            "امتحنته لجنة. أعمل بـPython وPyTorch افتراضيًا، وبـC++ حين يكون هناك متحكّم دقيق، "
            "وأثق بخط أساس مقيس أكثر من لقطة من لوحة صدارة."
        ),
        "facts": [
            ("المقر", "طنطا، الغربية، مصر"),
            ("الدراسة", "ذكاء اصطناعي وعلوم بيانات، جامعة المنوفية الأهلية، دفعة 2028"),
            ("التركيز", "رؤية حاسوبية، معالجة لغة عربية، أنظمة مدمجة"),
            ("متاح لـ", "تدريب في الذكاء الاصطناعي وتعلّم الآلة، في مصر أو عن بُعد"),
            ("اللغات", "العربية (أصلية)، الإنجليزية (متوسطة)"),
        ],
        "edu_h": "التعليم",
        "edu": [
            ("الجامعة", "جامعة المنوفية الأهلية"),
            ("الكلية", "الذكاء الاصطناعي"),
            ("القسم", "علوم البيانات"),
            ("التخرّج المتوقّع", "2028"),
            ("قبلها", "مهارتك، Coursera، أكاديمية Black، خطوتك الأولى"),
            ("دراسة ذاتية", "مادة هارفارد في الذكاء الاصطناعي، بلا شهادة أدّعيها"),
        ],
        "speaking_h": "التحدث",
        "speaking": [
            ("خطوتك الأولى في البرمجة", "متحدث في مسار الذكاء الاصطناعي: جلسة لمن يبدأ من الصفر، في المفاهيم وفي المسارات التي تؤدي إلى شيء.", "مسار AI"),
            ("Google Developer Groups", "جلسات تقنية في لقاءات GDG، لجمهور من المطورين والطلاب.", "متحدث"),
            ("مؤتمر Future Eyes", "تحدثت في المؤتمر في موضوعات الذكاء الاصطناعي والتقنية.", "متحدث"),
            ("مؤتمرات ولقاءات جامعية", "عدد من مؤتمرات الذكاء الاصطناعي واللقاءات التقنية الجامعية، معظمها عن أين يتجه المجال وكيف يدخله طالب.", "متحدث"),
        ],
        "speak_figs": [
            ("teaching-class", "أحمد يشرح أمام فصل وشاشة خلفه.", "جلسة تعليمية."),
            ("creativa-session", "أحمد يتحدث في كريتيفا طنطا.", "جلسة في كريتيفا طنطا."),
        ],
        "lead_h": "القيادة",
        "lead": [
            ("مؤسسة شباب مستقبل", "نائب رئيس لجنة التحول الرقمي", "عمل اللجنة التقني والرقمي على المستوى المركزي، في المؤسسة كلها.", "حاليًا"),
            ("مؤسسة شباب مستقبل", "منسّق عام محافظة الغربية", "فرق ومبادرات تصل إلى 400 مشارك، وتنظيم أنشطة، وتنمية شبابية.", "حاليًا"),
            ("اتحاد شباب مصر", "منسّق عام محافظة الغربية", "دور التنسيق نفسه في المحافظة، داخل الاتحاد.", ""),
            ("اتحاد شباب مصر", "رئيس العلاقات العامة، المستوى المركزي", "العلاقات العامة للجنة المركزية، على مستوى المحافظات.", ""),
            ("اتحاد شباب مصر", "رئيس لجنة الذكاء الاصطناعي", "رئاسة لجنة الذكاء الاصطناعي في الاتحاد على مستوى المحافظة.", ""),
            ("جامعة المنوفية الأهلية", "رئيس لجنة الإعلام", "رئاسة لجنة الإعلام وقيادة فريق العلاقات العامة.", ""),
        ],
        "stack_h": "ما أعمل به",
        "stack": [
            ("اللغات", ["Python", "C/C++", "SQL", "JavaScript", "HTML", "CSS"]),
            ("تعلّم الآلة", ["PyTorch", "TensorFlow", "scikit-learn", "NumPy", "تقييم النماذج"]),
            ("الرؤية الحاسوبية", ["OpenCV", "معالجة الصور", "استخراج السمات", "مطابقة السمات"]),
            ("اللغة العربية", ["التطبيع", "تحديد اللهجة", "تنظيف المدوّنات", "وسم CRF"]),
            ("التشغيل", ["FastAPI", "ONNX Runtime", "تكميم int8", "قياس الكمون", "أساسيات Docker"]),
            ("العتاد", ["ESP32", "Arduino", "PWM", "روابط تسلسلية"]),
        ],

        "contact_kicker": "05 — تواصل",
        "contact_h": "اكتب لي. بردّ.",
        "contact_p": (
            "متاح لتدريب في الذكاء الاصطناعي وتعلّم الآلة، في مصر أو عن بُعد. الكود عام، "
            "فابدأ من هناك، أو اكتب لي مباشرة."
        ),
        "contact_links": [
            ("إيميل", "ahmedgoucodj@gmail.com", "mailto:ahmedgoucodj@gmail.com"),
            ("GitHub", "AhmedMarzouk-AI", "https://github.com/AhmedMarzouk-AI"),
            ("LinkedIn", "ahmed-marzouk", "https://www.linkedin.com/in/ahmed-marzouk-5ab797406"),
            ("واتساب", "+20 100 492 0562", "https://wa.me/201004920562"),
            ("فيسبوك", "Ahmed Marzouk", "https://www.facebook.com/share/1Ci8k9grT2/"),
            ("إنستجرام", "ahmed_marzouk_100", "https://www.instagram.com/ahmed_marzouk_100"),
        ],
        "qr_cap": "امسح الكود لتفتح الصفحة",
        "foot": "© 2026 أحمد مرزوق · طنطا، مصر",
        "foot_note": "صفحة واحدة ثابتة، بلا إطار عمل وبلا متتبعات.",
    },
}


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def pic(prefix: str, name: str, alt: str, w: int, h: int, *, lazy: bool = True,
        sizes: str | None = None, cls: str = "") -> str:
    load = ' loading="lazy" decoding="async"' if lazy else ' decoding="async"'
    size = f' sizes="{sizes}"' if sizes else ""
    klass = f' class="{cls}"' if cls else ""
    return (
        f'<picture><source srcset="{prefix}assets/img/{name}.webp"{size} type="image/webp">'
        f'<img src="{prefix}assets/img/{name}.jpg" width="{w}" height="{h}"{klass} '
        f'alt="{esc(alt)}"{load}></picture>'
    )


def ledger(projects: list[dict], lang: str, prefix: str, t: dict) -> str:
    rows = []
    for i, p in enumerate(projects, start=1):
        nums = "".join(
            f'<span class="n"><b>{esc(n["v"])}</b><i>{esc(n["k"][lang])}</i></span>'
            for n in p["numbers"]
        )
        fig = ""
        body_cls = "row__body"
        if p.get("image"):
            fig = (
                f'<figure class="row__fig">'
                f'{pic(prefix, p["image"].rsplit(".", 1)[0], p["image_alt"][lang], 900, 500)}'
                f'<figcaption>{esc(p["caption"][lang])}</figcaption></figure>'
            )
        else:
            body_cls += " row__body--text"
        rows.append(f'''
      <details class="row" data-reveal>
        <summary>
          <span class="row__idx">{i:02d}</span>
          <span class="row__head">
            <span class="row__name">{esc(p["name"])}</span>
            <span class="row__shows">{esc(p["shows"][lang])}</span>
          </span>
          <span class="row__nums">{nums}</span>
          <span class="row__chev" aria-hidden="true"></span>
        </summary>
        <div class="{body_cls}">
          {fig}
          <div class="row__txt">
            <p class="row__desc">{esc(p["desc"][lang])}</p>
            <p class="row__stack">{esc(p["stack"])}</p>
            <a class="row__link" href="https://github.com/AhmedMarzouk-AI/{esc(p["repo"])}" rel="me">{t["repo"]} <span aria-hidden="true">↗</span></a>
          </div>
        </div>
      </details>''')
    return "\n".join(rows)


def creds(certs: list[dict], lang: str, prefix: str, t: dict) -> str:
    cards = []
    for c in certs:
        meta = [(t["cred_issued"], esc(c["date_label"][lang]))]
        if c.get("length"):
            meta.append((t["cred_length"], esc(c["length"][lang])))
        if c.get("credential"):
            meta.append((t["cred_id"], f'<code>{esc(c["credential"])}</code>'))
        if c.get("project"):
            meta.append((t["cred_project"], esc(c["project"][lang])))
        meta_html = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in meta)

        links = []
        pdf = c.get("pdf") or {}
        primary = pdf.get(lang) or pdf.get("en") or pdf.get("ar")
        if primary:
            primary_label = t["cred_en"] if primary.endswith("-en.pdf") else t["cred_ar"]
            links.append(
                f'<a class="cred__dl" href="{prefix}assets/certs/{primary}">'
                f'{t["cred_open"]} · {primary_label} <span aria-hidden="true">↗</span></a>'
            )
            other = pdf.get("ar") if primary == pdf.get("en") else pdf.get("en")
            if other and other != primary:
                other_label = t["cred_ar"] if other == pdf.get("ar") else t["cred_en"]
                links.append(
                    f'<a class="cred__dl cred__dl--alt" href="{prefix}assets/certs/{other}">'
                    f'{other_label} <span aria-hidden="true">↗</span></a>'
                )
        if c.get("image"):
            links.append(
                f'<a class="cred__dl" href="{prefix}assets/img/{c["image"]}">'
                f'{t["cred_image"]} <span aria-hidden="true">↗</span></a>'
            )

        mono = "MT" if c["issuer"]["en"].startswith("Mahara") else "MNU"
        body = f'''
        <div class="cred__body">
          <div class="cred__top">
            <span class="cred__mono" aria-hidden="true">{mono}</span>
            <span class="cred__issuer">{esc(c["issuer"][lang])}<em>{esc(c["issuer_note"][lang])}</em></span>
          </div>
          <h3 class="cred__title">{esc(c["title"][lang])}</h3>
          <dl class="cred__meta">{meta_html}</dl>
          <div class="cred__links">{"".join(links)}</div>
        </div>'''

        if c.get("image"):
            cards.append(f'''
      <article class="cred cred--wide" data-reveal>
        {body}
        <figure class="cred__doc">
          {pic(prefix, c["image"].rsplit(".", 1)[0], t["cred_image_alt"], 591, 420)}
          <figcaption>{esc(t["cred_image_cap"])}</figcaption>
        </figure>
      </article>''')
        else:
            cards.append(f'''
      <article class="cred" data-reveal>
        {body}
      </article>''')
    return "\n".join(cards)


def build(lang: str, projects: list[dict], certs_data: list[dict]) -> str:
    t = T[lang]
    prefix = "" if lang == "en" else "../"
    other = "ar/" if lang == "en" else "../"
    nav = "".join(f'<a href="#{i}">{esc(label)}</a>' for i, label in t["nav"])
    readouts = "".join(
        f'<div class="readout" data-reveal style="--i:{i}"><b>{esc(v)}</b><span>{esc(k)}</span></div>'
        for i, (v, k) in enumerate(t["readouts"])
    )
    hero_meta = "".join(f"<li>{esc(m)}</li>" for m in t["hero_meta"])
    rover_specs = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in t["rover_specs"])
    rover_figs = "".join(
        f'<figure class="strip__item" data-reveal style="--i:{i}">'
        f'{pic(prefix, name, alt, 1400, 900)}'
        f'<figcaption>{esc(cap)}</figcaption></figure>'
        for i, (name, alt, cap) in enumerate(t["rover_figs"])
    )
    also = "".join(f'<li><span class="mono">{esc(d)}</span>{v}</li>' for d, v in t["also"])
    facts = "".join(f"<div><dt>{esc(k)}</dt><dd>{v}</dd></div>" for k, v in t["facts"])
    edu = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in t["edu"])
    speaking = "".join(
        f'<li class="list__item"><h4>{esc(name)}</h4><p>{esc(body)}</p>'
        f'<span class="list__tag">{esc(tag)}</span></li>'
        for name, body, tag in t["speaking"]
    )
    speak_figs = "".join(
        f'<figure class="strip__item" data-reveal style="--i:{i}">'
        f'{pic(prefix, name, alt, 1400, 1000)}'
        f'<figcaption>{esc(cap)}</figcaption></figure>'
        for i, (name, alt, cap) in enumerate(t["speak_figs"])
    )
    lead_items = []
    for org, role, body, tag in t["lead"]:
        tag_html = f'<span class="list__tag">{esc(tag)}</span>' if tag else ""
        lead_items.append(
            f'<li class="list__item"><h4>{esc(role)}</h4>'
            f'<p>{esc(org)} — {esc(body)}</p>{tag_html}</li>'
        )
    lead = "".join(lead_items)
    stack = "".join(
        f'<div class="stack__row"><h4>{esc(group)}</h4><ul>'
        + "".join(f"<li>{esc(item)}</li>" for item in items)
        + "</ul></div>"
        for group, items in t["stack"]
    )
    contact_items = []
    for label, value, href in t["contact_links"]:
        rel = ' rel="me"' if ("github.com/AhmedMarzouk-AI" in href or "linkedin.com/in/" in href) else ""
        contact_items.append(
            f'<a class="link-card" href="{href}"{rel}>'
            f'<span class="link-card__k">{esc(label)}</span>'
            f'<span class="link-card__v">{esc(value)}</span></a>'
        )
    contact = "".join(contact_items)
    cred_items = []
    for c in certs_data:
        org = c["issuer"]["en"]
        if c.get("issuer_note"):
            org = f'{org}, {c["issuer_note"]["en"]}'
        item = {
            "@type": "EducationalOccupationalCredential",
            "name": c["title"]["en"],
            "credentialCategory": "certificate",
            "recognizedBy": {"@type": "Organization", "name": org},
            "dateCreated": c["date"],
        }
        if c.get("credential"):
            item["identifier"] = c["credential"]
        cred_items.append("    " + json.dumps(item, ensure_ascii=False))
    cred_json = ",\n".join(cred_items)
    cred_cards = creds(certs_data, lang, prefix, t)
    rows = ledger(projects, lang, prefix, t)
    og_locale = "en" if lang == "en" else "ar"
    canonical = SITE + "/" if lang == "en" else SITE + "/ar/"

    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}" dir="{t["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(t["title"])}</title>
<meta name="description" content="{esc(t["description"])}">
<meta name="author" content="Ahmed Marzouk">
<meta name="theme-color" content="#05070B">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{SITE}/">
<link rel="alternate" hreflang="ar" href="{SITE}/ar/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="profile">
<meta property="og:title" content="{esc(t["title"])}">
<meta property="og:description" content="{esc(t["description"])}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{og_locale}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/assets/img/og.png">
<link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{prefix}assets/img/apple-touch-icon.png">
<link rel="preload" href="{prefix}assets/fonts/InstrumentSans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/fonts/IBMPlexMono-400-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/css/site.css">
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "Ahmed Marzouk",
  "jobTitle": "AI & Data Science student",
  "affiliation": {{ "@type": "CollegeOrUniversity", "name": "Menoufia National University" }},
  "address": {{ "@type": "PostalAddress", "addressLocality": "Tanta", "addressCountry": "EG" }},
  "email": "mailto:ahmedgoucodj@gmail.com",
  "url": "{SITE}/",
  "sameAs": [
    "https://github.com/AhmedMarzouk-AI",
    "https://www.linkedin.com/in/ahmed-marzouk-5ab797406",
    "https://www.facebook.com/share/1Ci8k9grT2/",
    "https://www.instagram.com/ahmed_marzouk_100"
  ],
  "knowsAbout": ["Computer vision", "Arabic NLP", "Machine learning", "Embedded systems"],
  "hasCredential": [
{cred_json}
  ]
}}
</script>
<script>document.documentElement.classList.add("js");</script>
</head>
<body>
<a class="skip" href="#main">{esc(t["skip"])}</a>
<div class="glow" aria-hidden="true"></div>

<header class="head">
  <div class="head__in">
    <a class="brand" href="{t["home"]}" aria-label="Ahmed Marzouk">
      <span class="brand__mark" aria-hidden="true">AM</span>
      <span class="brand__txt"><b>Ahmed Marzouk</b><em>{t["brand_role"]}</em></span>
    </a>
    <nav class="head__nav" aria-label="{esc(t["nav_label"])}">{nav}</nav>
    <div class="head__end">
      <a class="lang" href="{other}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}" aria-label="{esc(t["lang_switch"])}">{esc(t["other_label"])}</a>
      <a class="btn btn--sm" href="mailto:ahmedgoucodj@gmail.com">{esc(t["cta_mail"])}</a>
    </div>
  </div>
  <div class="head__prog" aria-hidden="true"><i></i></div>
</header>

<main id="main">
  <section class="hero">
    <div class="hero__field" aria-hidden="true"></div>
    <div class="wrap hero__in">
      <div class="hero__txt">
        <p class="eyebrow" data-reveal><span class="dot" aria-hidden="true"></span>{t["eyebrow"]}</p>
        <h1 class="display" data-reveal style="--i:1"><span class="display__l1">Ahmed</span><span class="display__l2">Marzouk</span></h1>
        <p class="thesis" data-reveal style="--i:2">{esc(t["thesis"])}</p>
        <ul class="hero__meta" data-reveal style="--i:3">{hero_meta}</ul>
        <div class="hero__acts" data-reveal style="--i:4">
          <a class="btn" href="#work">{esc(t["cta_work"])} <span aria-hidden="true">↓</span></a>
          <a class="btn btn--ghost" href="https://github.com/AhmedMarzouk-AI" rel="me">GitHub <span aria-hidden="true">↗</span></a>
        </div>
      </div>
      <figure class="plate" data-reveal style="--i:2">
        {pic(prefix, "portrait-hero", "Ahmed Marzouk at his exhibition stand, the rover and its poster on the table beside him.", 1000, 1333, lazy=False, sizes="(max-width: 900px) 88vw, 34vw")}
        <figcaption><span class="mono">{t["hero_fig"]}</span> {esc(t["hero_cap"])}</figcaption>
      </figure>
    </div>
    <div class="ruler" aria-hidden="true"></div>
  </section>

  <section class="readouts" aria-label="{esc(t["readouts"][0][1])}">
    <div class="wrap readouts__in">{readouts}</div>
  </section>

  <section class="sec" id="work">
    <div class="wrap">
      <header class="sec__head">
        <p class="kicker" data-reveal>{esc(t["work_kicker"])}</p>
        <h2 data-reveal style="--i:1">{esc(t["work_h"])}</h2>
        <p class="lede" data-reveal style="--i:2">{esc(t["work_lede"])}</p>
      </header>
      <div class="ledger">{rows}</div>
    </div>
  </section>

  <section class="sec sec--rover" id="rover">
    <div class="wrap">
      <header class="sec__head">
        <p class="kicker" data-reveal>{esc(t["rover_kicker"])}</p>
        <h2 data-reveal style="--i:1">{esc(t["rover_h"])}</h2>
      </header>
      <div class="rover__grid">
        <div class="rover__prose" data-reveal>
          <p>{esc(t["rover_p1"])}</p>
          <p>{esc(t["rover_p2"])}</p>
        </div>
        <dl class="rover__specs" data-reveal style="--i:1">{rover_specs}</dl>
      </div>
      <div class="split">
        <div class="split__col" data-reveal><h3>{esc(t["rover_measured_h"])}</h3><p>{esc(t["rover_measured"])}</p></div>
        <div class="split__col" data-reveal style="--i:1"><h3>{esc(t["rover_open_h"])}</h3><p>{esc(t["rover_open"])}</p></div>
      </div>
      <div class="strip">{rover_figs}</div>
    </div>
  </section>

  <section class="sec" id="credentials">
    <div class="wrap">
      <header class="sec__head">
        <p class="kicker" data-reveal>{esc(t["cred_kicker"])}</p>
        <h2 data-reveal style="--i:1">{esc(t["cred_h"])}</h2>
        <p class="lede" data-reveal style="--i:2">{esc(t["cred_lede"])}</p>
      </header>
      <div class="creds">{cred_cards}</div>
      <div class="award" data-reveal>
        <div class="award__txt">
          <p class="kicker kicker--gold">{esc(t["award_tag"])}</p>
          <h3>{esc(t["award_h"])}</h3>
          <p>{esc(t["award_p"])}</p>
        </div>
      </div>
      <div class="also" data-reveal>
        <h3>{esc(t["also_h"])}</h3>
        <ul>{also}</ul>
        <p class="also__note">{esc(t["also_note"])}</p>
      </div>
    </div>
  </section>

  <section class="sec" id="about">
    <div class="wrap about">
      <div class="about__txt">
        <p class="kicker" data-reveal>{esc(t["about_kicker"])}</p>
        <h2 data-reveal style="--i:1">{esc(t["about_h"])}</h2>
        <p class="about__p" data-reveal style="--i:2">{esc(t["about_p1"])}</p>
        <p class="about__p" data-reveal style="--i:3">{esc(t["about_p2"])}</p>
        <dl class="facts" data-reveal style="--i:4">{facts}</dl>
      </div>
      <figure class="about__fig" data-reveal style="--i:2">
        {pic(prefix, "portrait", "Ahmed Marzouk, portrait.", 720, 1600, sizes="(max-width: 900px) 70vw, 26vw")}
      </figure>
    </div>
  </section>

  <section class="sec sec--edu">
    <div class="wrap">
      <h2 class="h3" data-reveal>{esc(t["edu_h"])}</h2>
      <dl class="edu" data-reveal style="--i:1">{edu}</dl>
    </div>
  </section>

  <section class="sec">
    <div class="wrap cols">
      <div class="cols__col">
        <h2 class="h3" data-reveal>{esc(t["speaking_h"])}</h2>
        <ul class="list" data-reveal style="--i:1">{speaking}</ul>
        <div class="strip strip--two">{speak_figs}</div>
      </div>
      <div class="cols__col">
        <h2 class="h3" data-reveal>{esc(t["lead_h"])}</h2>
        <ul class="list" data-reveal style="--i:1">{lead}</ul>
      </div>
    </div>
  </section>

  <section class="sec">
    <div class="wrap">
      <h2 class="h3" data-reveal>{esc(t["stack_h"])}</h2>
      <div class="stack" data-reveal style="--i:1">{stack}</div>
    </div>
  </section>

  <section class="sec sec--contact" id="contact">
    <div class="wrap">
      <p class="kicker" data-reveal>{esc(t["contact_kicker"])}</p>
      <h2 class="contact__h" data-reveal style="--i:1">{esc(t["contact_h"])}</h2>
      <p class="lede" data-reveal style="--i:2">{esc(t["contact_p"])}</p>
      <a class="mail" href="mailto:ahmedgoucodj@gmail.com" data-reveal style="--i:3">ahmedgoucodj@gmail.com</a>
      <div class="links" data-reveal style="--i:4">{contact}</div>
      <figure class="qr" data-reveal style="--i:5">
        <img src="{prefix}assets/img/qr-site.svg" width="132" height="132" alt="{esc(t["qr_cap"])}">
        <figcaption>{esc(t["qr_cap"])}</figcaption>
      </figure>
    </div>
  </section>
</main>

<footer class="foot">
  <div class="wrap foot__in">
    <p>{esc(t["foot"])}</p>
    <p class="foot__note">{esc(t["foot_note"])}</p>
    <a class="lang" href="{other}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}">{esc(t["other_label"])}</a>
  </div>
</footer>
<script src="{prefix}assets/js/main.js" defer></script>
</body>
</html>
'''


def main() -> int:
    projects = sorted(json.loads((DATA / "projects.json").read_text(encoding="utf-8")),
                      key=lambda p: p["order"])
    certs_data = json.loads((DATA / "certs.json").read_text(encoding="utf-8"))
    (ROOT / "index.html").write_text(build("en", projects, certs_data), encoding="utf-8")
    (ROOT / "ar").mkdir(exist_ok=True)
    (ROOT / "ar" / "index.html").write_text(build("ar", projects, certs_data), encoding="utf-8")
    print(f"built index.html and ar/index.html — {len(projects)} projects, {len(certs_data)} credentials")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
