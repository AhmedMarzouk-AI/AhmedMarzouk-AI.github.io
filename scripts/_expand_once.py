#!/usr/bin/env python3
"""One-off: expand both pages with CV sections, second case study, QR and print header."""
import sys

EN = "index.html"
AR = "ar/index.html"

# ---------- shared snippets ----------

CV_CASE_EN = '''
    <article class="case" id="case-cv">
      <div class="case__kicker">
        <span class="label label--ink">Computer vision · NumPy</span>
        <span class="label">Coursework, extended</span>
        <span class="label">2026</span>
      </div>
      <h3 class="case__title">Four classical vision algorithms, written from scratch, and measured against OpenCV instead of trusted.</h3>

      <div class="case__grid">
        <div>
          <div class="prose">
            <p>Canny, Harris, SIFT and RANSAC in NumPy, without calling the OpenCV function I was comparing against, then wired into the pipeline that actually uses them: detect features, match them, fit a homography, resample the image. The point was never to beat OpenCV. It was to stop treating four algorithms I used every day as black boxes.</p>
            <p>Every number below comes out of a single clean notebook run and is written to <strong>results/metrics.json</strong>. Where my implementation loses, the table says so.</p>
          </div>

          <div class="measured">
            <div>
              <h3>Where it matches</h3>
              <p>99.7% of my Canny edge pixels sit within 1 px of an OpenCV edge. The Harris response correlates 0.999907 with OpenCV&#8217;s, and at a budget of 500 corners the two sets are identical. Sub-pixel refinement recovers 54 of 54 checkerboard corners at a median error of 0.007 px.</p>
            </div>
            <div>
              <h3>Where it does not</h3>
              <p>My Canny is 32&#215; slower (134 ms against 4.2 ms) and strictly more conservative: only 24.7% of OpenCV&#8217;s edges fall within 1 px of one of mine. The gap is a smoothing difference, and the notebook measures it rather than hiding it.</p>
            </div>
          </div>
        </div>

        <dl class="spec">
          <div><dt>Canny</dt><dd>27,935 edge pixels, 99.7% within 1 px of OpenCV</dd></div>
          <div><dt>Harris</dt><dd>0.999907 response correlation, identical 500-corner set</dd></div>
          <div><dt>Sub-pixel</dt><dd>54/54 checkerboard corners, 0.007 px median error</dd></div>
          <div><dt>SIFT</dt><dd>3,046 matches surviving the 0.75 ratio test</dd></div>
          <div><dt>RANSAC</dt><dd>99.2% inliers in 3 iterations, 0.08 px from ground truth</dd></div>
          <div><dt>Warping</dt><dd>bilinear 45.6 dB, bicubic 44.4 dB</dd></div>
          <div><dt>Stereo</dt><dd>disparity matches f&#183;B/z to 0.00 px on the far plane</dd></div>
          <div><dt>Cost</dt><dd>32&#215; slower than OpenCV, measured not estimated</dd></div>
          <div><dt>Code</dt><dd><a href="https://github.com/AhmedMarzouk-AI/cv-classical-pipelines-canny-harris-sift-ransac">Repository and notebook</a></dd></div>
        </dl>
      </div>
    </article>
'''

CV_CASE_AR = '''
    <article class="case" id="case-cv">
      <div class="case__kicker">
        <span class="label label--ink">رؤية حاسوبية · <bdi>NumPy</bdi></span>
        <span class="label">عمل دراسي موسّع</span>
        <span class="label">2026</span>
      </div>
      <h3 class="case__title">أربع خوارزميات كلاسيكية في الرؤية، مكتوبة من الصفر، ومقيسة أمام <bdi>OpenCV</bdi> بدلًا من الثقة بها.</h3>

      <div class="case__grid">
        <div>
          <div class="prose">
            <p><bdi>Canny</bdi> و<bdi>Harris</bdi> و<bdi>SIFT</bdi> و<bdi>RANSAC</bdi> بـ <bdi>NumPy</bdi>، من دون استدعاء دالة <bdi>OpenCV</bdi> التي أقارن بها، ثم موصولة في خط المعالجة الذي يستخدمها فعلًا: كشف الميزات، ومطابقتها، وملاءمة <bdi>homography</bdi>، وإعادة تشكيل الصورة. الهدف لم يكن التغلّب على <bdi>OpenCV</bdi>، بل التوقّف عن التعامل مع أربع خوارزميات أستخدمها كل يوم كصناديق سوداء.</p>
            <p>كل رقم في الجدول يخرج من تشغيل نظيف واحد للدفتر ويُكتب في <strong>results/metrics.json</strong>. وحيث يخسر تطبيقي، يقول الجدول ذلك.</p>
          </div>

          <div class="measured">
            <div>
              <h3>حيث يتطابق</h3>
              <p>99.7% من بكسلات <bdi>Canny</bdi> عندي تقع داخل بكسل واحد من حافة عند <bdi>OpenCV</bdi>. واستجابة <bdi>Harris</bdi> ترتبط بمعامل 0.999907 مع استجابته، وعند ميزانية 500 ركن تكون المجموعتان متطابقتين. والتحسين تحت البكسلي يستعيد 54 ركنًا من 54 في لوح الشطرنج بخطأ وسيط 0.007 بكسل.</p>
            </div>
            <div>
              <h3>وحيث لا يتطابق</h3>
              <p>تطبيقي لـ<bdi>Canny</bdi> أبطأ 32 مرة (134 مللي ثانية أمام 4.2) وأكثر تحفّظًا: 24.7% فقط من حواف <bdi>OpenCV</bdi> تقع داخل بكسل من حوافي. الفرق سببه التمهيد، والدفتر يقيسه بدلًا من إخفائه.</p>
            </div>
          </div>
        </div>

        <dl class="spec">
          <div><dt><bdi>Canny</bdi></dt><dd>27,935 بكسل حافة، 99.7% داخل بكسل من <bdi>OpenCV</bdi></dd></div>
          <div><dt><bdi>Harris</bdi></dt><dd>ارتباط 0.999907، ومجموعة 500 ركن متطابقة</dd></div>
          <div><dt>تحت البكسلي</dt><dd>54 من 54 ركنًا، وخطأ وسيط 0.007 بكسل</dd></div>
          <div><dt><bdi>SIFT</bdi></dt><dd>3,046 مطابقة بعد اختبار النسبة 0.75</dd></div>
          <div><dt><bdi>RANSAC</bdi></dt><dd>99.2% نقاط داخلية في 3 تكرارات، و0.08 بكسل عن المرجع</dd></div>
          <div><dt>إعادة التشكيل</dt><dd>ثنائي الخطية 45.6 dB، وتكعيبي 44.4 dB</dd></div>
          <div><dt>الاستريو</dt><dd>التباين يطابق <bdi>f&#183;B/z</bdi> حتى 0.00 بكسل في المستوى البعيد</dd></div>
          <div><dt>الكلفة</dt><dd>أبطأ 32 مرة من <bdi>OpenCV</bdi>، بالقياس لا بالتقدير</dd></div>
          <div><dt>الشيفرة</dt><dd><a href="https://github.com/AhmedMarzouk-AI/cv-classical-pipelines-canny-harris-sift-ransac">المستودع والدفتر</a></dd></div>
        </dl>
      </div>
    </article>
'''

ROWS_EN = '''
      <div class="index__row" data-project="arabic-nlp-serving">
        <div class="index__name">arabic-nlp-serving</div>
        <div class="index__what">Getting an Arabic model off a notebook and behind an endpoint that stays up, with the boring parts done properly.</div>
        <div class="status status--now"><i aria-hidden="true"></i>Building</div>
      </div>
      <div class="index__row" data-project="arxiv-arabic-digest">
        <div class="index__name">arxiv-arabic-digest</div>
        <div class="index__what">A daily digest of new machine learning papers, summarised in Arabic, because the reading pile is the part that breaks first.</div>
        <div class="status status--now"><i aria-hidden="true"></i>Building</div>
      </div>
'''

ROWS_AR = '''
      <div class="index__row" data-project="arabic-nlp-serving">
        <div class="index__name">arabic-nlp-serving</div>
        <div class="index__what">إخراج نموذج عربي من الدفتر إلى نقطة خدمة تبقى قائمة، مع الأجزاء المملّة مصنوعة كما يجب.</div>
        <div class="status status--now"><i aria-hidden="true"></i>قيد البناء</div>
      </div>
      <div class="index__row" data-project="arxiv-arabic-digest">
        <div class="index__name">arxiv-arabic-digest</div>
        <div class="index__what">خلاصة يومية لأوراق تعلّم الآلة الجديدة، ملخّصة بالعربية، لأن كومة القراءة هي أول ما ينهار.</div>
        <div class="status status--now"><i aria-hidden="true"></i>قيد البناء</div>
      </div>
'''

NEW_EN = '''
  <section class="wrap section" id="education">
    <div class="section__head">
      <span class="num">03</span>
      <h2>Education and credentials</h2>
    </div>
    <p class="section__note">The degree, the certificate behind it, and the training I did around it.</p>
    <div class="about">
      <div class="prose">
        <p>I am in the Faculty of Artificial Intelligence at Menoufia National University, in the Data Science department, expected to graduate in 2027. The coursework that shaped how I work is machine learning, computer vision, and the statistics underneath both.</p>
        <p>Outside the degree I finished the <strong>Huawei Advanced AI Track</strong> and hold the certificate, trained at Creative Tanta. Before that came front-end and back-end training through Maharatak, Coursera and Black Academy, and programming training at Khatwetak El-Oula. The Harvard AI material I went through on my own, so there is no certificate to claim for it and I do not claim one.</p>
      </div>
      <dl class="facts">
        <div><dt>University</dt><dd>Menoufia National University</dd></div>
        <div><dt>Faculty</dt><dd>Artificial Intelligence, Data Science department</dd></div>
        <div><dt>Expected</dt><dd>Graduating 2027</dd></div>
        <div><dt>Certificate</dt><dd>Huawei Advanced AI Track, completed at Creative Tanta</dd></div>
        <div><dt>Also trained</dt><dd>Maharatak, Coursera, Black Academy, Khatwetak El-Oula</dd></div>
        <div><dt>Self-study</dt><dd>Harvard online AI material, no certificate claimed</dd></div>
      </dl>
    </div>
  </section>

  <section class="wrap section" id="speaking">
    <div class="section__head">
      <span class="num">04</span>
      <h2>Speaking</h2>
    </div>
    <p class="section__note">Explaining a model to a room is the fastest way to find out whether I understand it. I have done it at four kinds of event so far.</p>
    <div class="index">
      <div class="index__row">
        <div class="index__name">Khatwetak El-Oula Fel-Barmaga</div>
        <div class="index__what">Speaker on the AI track: a session for people starting from zero, on the concepts and on the paths that lead somewhere.</div>
        <div class="status">AI track</div>
      </div>
      <div class="index__row">
        <div class="index__name">Google Developer Groups</div>
        <div class="index__what">Technical sessions at GDG community events, to developer and student audiences.</div>
        <div class="status">Speaker</div>
      </div>
      <div class="index__row">
        <div class="index__name">Future Eyes Conference</div>
        <div class="index__what">Spoke at the conference on AI and technology topics.</div>
        <div class="status">Speaker</div>
      </div>
      <div class="index__row">
        <div class="index__name">AI conferences and technology events</div>
        <div class="index__what">Multiple AI conferences and university technology events, mostly on where the field is going and how a student gets into it.</div>
        <div class="status">Speaker</div>
      </div>
    </div>
  </section>

  <section class="wrap section" id="leadership">
    <div class="section__head">
      <span class="num">05</span>
      <h2>Leadership</h2>
    </div>
    <p class="section__note">Coordination work, mostly with people rather than code. The largest thing I have run involved up to 400 participants.</p>
    <div class="index">
      <div class="index__row">
        <div class="index__name">Shabab Mostadam</div>
        <div class="index__what">Leadership and coordination at governorate level in Gharbia, then central-level responsibilities in technology and digital transformation. Teams and initiatives involving up to 400 participants.</div>
        <div class="status">Up to 400</div>
      </div>
      <div class="index__row">
        <div class="index__name">Menoufia National University</div>
        <div class="index__what">Head of the Media Committee and Public Relations team leader.</div>
        <div class="status">Committee head</div>
      </div>
      <div class="index__row">
        <div class="index__name">Osret Masr</div>
        <div class="index__what">Head of the Public Relations Committee.</div>
        <div class="status">Committee head</div>
      </div>
      <div class="index__row">
        <div class="index__name">ICBC, Menoufia National University</div>
        <div class="index__what">Co-leader of the student activity.</div>
        <div class="status">Co-leader</div>
      </div>
      <div class="index__row">
        <div class="index__name">Community and volunteering</div>
        <div class="index__what">NASA Space Apps activities, GDG activities and university technology events.</div>
        <div class="status">Volunteer</div>
      </div>
    </div>
  </section>

  <section class="wrap section" id="skills">
    <div class="section__head">
      <span class="num">06</span>
      <h2>What I work with</h2>
    </div>
    <p class="section__note">Tools I have used to finish something, not a list copied from a syllabus.</p>
    <dl class="facts facts--wide">
      <div><dt>Languages</dt><dd>Python, C/C++, JavaScript, HTML, CSS</dd></div>
      <div><dt>Machine learning</dt><dd>PyTorch, TensorFlow, scikit-learn, NumPy</dd></div>
      <div><dt>Computer vision</dt><dd>OpenCV, image processing, feature detection and matching</dd></div>
      <div><dt>Data</dt><dd>pandas, NumPy, Matplotlib, preprocessing and exploratory analysis</dd></div>
      <div><dt>Web</dt><dd>Front-end and back-end fundamentals, Git and GitHub</dd></div>
      <div><dt>Hardware</dt><dd>ESP32, Arduino, PWM, serial links</dd></div>
      <div><dt>Also</dt><dd>Excel, PowerPoint, Word (ICDL)</dd></div>
    </dl>
  </section>

  <section class="wrap section" id="earlier">
    <div class="section__head">
      <span class="num">07</span>
      <h2>Earlier work</h2>
    </div>
    <p class="section__note">Coursework and exploratory projects from before the rover. I keep them because they are where the habits came from, and I label them for what they are.</p>
    <div class="index">
      <div class="index__row">
        <div class="index__name">ViralVision AI</div>
        <div class="index__what">A team project on what correlates with viral growth: content hooks, publishing time, audience engagement, and how video performance moves. I contributed to the analysis, not the whole project.</div>
        <div class="status status--next">Team project</div>
      </div>
      <div class="index__row">
        <div class="index__name">Supermarket sales analysis</div>
        <div class="index__what">A year of supermarket sales in Python: patterns first, then Random Forest and Decision Tree models for prediction.</div>
        <div class="status status--next">Coursework</div>
      </div>
      <div class="index__row">
        <div class="index__name">Customer segmentation</div>
        <div class="index__what">Grouping customers by shared characteristics, and learning what segmentation actually buys you before it buys you anything.</div>
        <div class="status status--next">Coursework</div>
      </div>
      <div class="index__row">
        <div class="index__name">Vision and web exercises</div>
        <div class="index__what">OpenCV exercises and small front-end and back-end builds from training, kept because they are where the practice came from.</div>
        <div class="status status--next">Coursework</div>
      </div>
    </div>
  </section>
'''

NEW_AR = '''
  <section class="wrap section" id="education">
    <div class="section__head">
      <span class="num">03</span>
      <h2>التعلّم والشهادات</h2>
    </div>
    <p class="section__note">الدرجة، والشهادة التي وراءها، والتدريب الذي حولها.</p>
    <div class="about">
      <div class="prose">
        <p>أنا في كلية الذكاء الاصطناعي بجامعة المنوفية الأهلية، قسم علوم البيانات، والتخرّج المتوقّع 2027. أهم ما شكّل طريقتي في العمل: تعلّم الآلة، والرؤية الحاسوبية، والإحصاء الذي يقف خلف الاثنين.</p>
        <p>وخارج الدراسة أكملت <strong>مسار هواوي المتقدّم في الذكاء الاصطناعي</strong> وحصلت على شهادته، والتدريب في <bdi>Creative Tanta</bdi>. وقبله تدريب على الواجهة الأمامية والخلفية عبر مهارتك و<bdi>Coursera</bdi> وأكاديمية <bdi>Black</bdi>، وتدريب برمجة في خطوتك الأولى. أما مادة هارفارد في الذكاء الاصطناعي فدرستها وحدي، فلا شهادة أدّعيها فيها ولا أدّعيها.</p>
      </div>
      <dl class="facts">
        <div><dt>الجامعة</dt><dd>جامعة المنوفية الأهلية</dd></div>
        <div><dt>الكلية</dt><dd>الذكاء الاصطناعي، قسم علوم البيانات</dd></div>
        <div><dt>التخرّج</dt><dd>2027</dd></div>
        <div><dt>الشهادة</dt><dd>مسار هواوي المتقدّم في الذكاء الاصطناعي، مكتمل في <bdi>Creative Tanta</bdi></dd></div>
        <div><dt>تدريب أيضًا</dt><dd>مهارتك، <bdi>Coursera</bdi>، أكاديمية <bdi>Black</bdi>، خطوتك الأولى</dd></div>
        <div><dt>دراسة ذاتية</dt><dd>مادة هارفارد في الذكاء الاصطناعي، بلا شهادة</dd></div>
      </dl>
    </div>
  </section>

  <section class="wrap section" id="speaking">
    <div class="section__head">
      <span class="num">04</span>
      <h2>التحدّث</h2>
    </div>
    <p class="section__note">شرح النموذج أمام قاعة هو أسرع طريقة لأعرف هل فهمته فعلًا. فعلت ذلك في أربعة أنواع من الفعاليات.</p>
    <div class="index">
      <div class="index__row">
        <div class="index__name">خطوتك الأولى في البرمجة</div>
        <div class="index__what">متحدّث في مسار الذكاء الاصطناعي: جلسة لمن يبدأ من الصفر، عن المفاهيم وعن المسارات التي توصل إلى شيء.</div>
        <div class="status">مسار AI</div>
      </div>
      <div class="index__row">
        <div class="index__name"><bdi>Google Developer Groups</bdi></div>
        <div class="index__what">جلسات تقنية في فعاليات المجتمع، أمام مطوّرين وطلاب.</div>
        <div class="status">متحدّث</div>
      </div>
      <div class="index__row">
        <div class="index__name">مؤتمر <bdi>Future Eyes</bdi></div>
        <div class="index__what">مشاركة كمتحدّث في المؤتمر حول الذكاء الاصطناعي والتقنية.</div>
        <div class="status">متحدّث</div>
      </div>
      <div class="index__row">
        <div class="index__name">مؤتمرات وفعاليات تقنية</div>
        <div class="index__what">عدة مؤتمرات للذكاء الاصطناعي وفعاليات تقنية جامعية، أغلبهما عن اتجاه المجال وكيف يدخله طالب.</div>
        <div class="status">متحدّث</div>
      </div>
    </div>
  </section>

  <section class="wrap section" id="leadership">
    <div class="section__head">
      <span class="num">05</span>
      <h2>القيادة</h2>
    </div>
    <p class="section__note">عمل تنسيقي، أغلبه مع الناس لا مع الشيفرة. أكبر ما نسّقته وصل إلى 400 مشارك.</p>
    <div class="index">
      <div class="index__row">
        <div class="index__name">شباب مستقبل</div>
        <div class="index__what">قيادة وتنسيق على مستوى محافظة الغربية، ثم مسؤوليات على المستوى المركزي في التقنية والتحوّل الرقمي. فرق ومبادرات وصلت إلى 400 مشارك.</div>
        <div class="status">حتى 400</div>
      </div>
      <div class="index__row">
        <div class="index__name">جامعة المنوفية الأهلية</div>
        <div class="index__what">رئيس لجنة الإعلام، وقائد فريق العلاقات العامة.</div>
        <div class="status">رئيس لجنة</div>
      </div>
      <div class="index__row">
        <div class="index__name">أسرة مصر</div>
        <div class="index__what">رئيس لجنة العلاقات العامة.</div>
        <div class="status">رئيس لجنة</div>
      </div>
      <div class="index__row">
        <div class="index__name"><bdi>ICBC</bdi>، جامعة المنوفية الأهلية</div>
        <div class="index__what">قائد مشارك في النشاط الطلابي.</div>
        <div class="status">قائد مشارك</div>
      </div>
      <div class="index__row">
        <div class="index__name">مجتمع وتطوّع</div>
        <div class="index__what">فعاليات <bdi>NASA Space Apps</bdi>، وفعاليات <bdi>GDG</bdi>، وفعاليات تقنية جامعية.</div>
        <div class="status">متطوّع</div>
      </div>
    </div>
  </section>

  <section class="wrap section" id="skills">
    <div class="section__head">
      <span class="num">06</span>
      <h2>ما أعمل به</h2>
    </div>
    <p class="section__note">أدوات استخدمتها لإنجاز شيء فعلي، لا قائمة منسوخة من مقرر.</p>
    <dl class="facts facts--wide">
      <div><dt>اللغات</dt><dd><bdi>Python</bdi>، <bdi>C/C++</bdi>، <bdi>JavaScript</bdi>، <bdi>HTML</bdi>، <bdi>CSS</bdi></dd></div>
      <div><dt>تعلّم الآلة</dt><dd><bdi>PyTorch</bdi>، <bdi>TensorFlow</bdi>، <bdi>scikit-learn</bdi>، <bdi>NumPy</bdi></dd></div>
      <div><dt>الرؤية الحاسوبية</dt><dd><bdi>OpenCV</bdi>، معالجة الصور، كشف الميزات ومطابقتها</dd></div>
      <div><dt>البيانات</dt><dd><bdi>pandas</bdi>، <bdi>NumPy</bdi>، <bdi>Matplotlib</bdi>، التهيئة والتحليل الاستكشافي</dd></div>
      <div><dt>الويب</dt><dd>أساسيات الواجهة الأمامية والخلفية، و<bdi>Git</bdi> و<bdi>GitHub</bdi></dd></div>
      <div><dt>العتاد</dt><dd><bdi>ESP32</bdi>، <bdi>Arduino</bdi>، <bdi>PWM</bdi>، روابط تسلسلية</dd></div>
      <div><dt>أيضًا</dt><dd><bdi>Excel</bdi>، <bdi>PowerPoint</bdi>، <bdi>Word</bdi> (<bdi>ICDL</bdi>)</dd></div>
    </dl>
  </section>

  <section class="wrap section" id="earlier">
    <div class="section__head">
      <span class="num">07</span>
      <h2>أعمال أقدم</h2>
    </div>
    <p class="section__note">مشاريع دراسية واستكشافية من قبل الروفر. أتركها لأنها أصل العادة، وأسمّيها بما هي.</p>
    <div class="index">
      <div class="index__row">
        <div class="index__name"><bdi>ViralVision AI</bdi></div>
        <div class="index__what">مشروع فريق عمّا يرتبط بالانتشار: الخطّاف، ووقت النشر، والتفاعل، وكيف يتغيّر أداء الفيديو. شاركت في التحليل، لا في المشروع كله.</div>
        <div class="status status--next">مشروع فريق</div>
      </div>
      <div class="index__row">
        <div class="index__name">تحليل مبيعات سوبر ماركت</div>
        <div class="index__what">سنة كاملة من مبيعات سوبر ماركت بـ<bdi>Python</bdi>: الأنماط أولًا، ثم نموذجا <bdi>Random Forest</bdi> و<bdi>Decision Tree</bdi> للتنبؤ.</div>
        <div class="status status--next">عمل دراسي</div>
      </div>
      <div class="index__row">
        <div class="index__name">تقسيم العملاء</div>
        <div class="index__what">تجميع العملاء بحسب خصائص مشتركة، وتعلّم ما يمنحه التقسيم فعلًا قبل أن يمنحك أي شيء.</div>
        <div class="status status--next">عمل دراسي</div>
      </div>
      <div class="index__row">
        <div class="index__name">تدريبات رؤية وويب</div>
        <div class="index__what">تدريبات <bdi>OpenCV</bdi> وبناءات صغيرة للواجهة والخلفية من التدريب، أتركها لأنها أصل الممارسة.</div>
        <div class="status status--next">عمل دراسي</div>
      </div>
    </div>
  </section>
'''

QR_EN = '''
        <div class="qr">
          <img src="assets/img/qr-site.svg" width="132" height="132" alt="QR code that opens this portfolio site." loading="lazy" decoding="async">
          <span class="label">Scan to open this page</span>
        </div>'''

QR_AR = '''
        <div class="qr">
          <img src="assets/img/qr-site.svg" width="132" height="132" alt="رمز QR يفتح هذه الصفحة." loading="lazy" decoding="async">
          <span class="label">امسح الرمز لفتح الصفحة</span>
        </div>'''

PRINT_EN = '''<div class="print-only print-head">
  <strong>Ahmed Marzouk</strong>
  <span>Tanta, Gharbia, Egypt &#183; ahmedgoucodj@gmail.com &#183; linkedin.com/in/ahmed-marzouk-5ab797406 &#183; github.com/AhmedMarzouk-AI</span>
</div>

'''

PRINT_AR = '''<div class="print-only print-head">
  <strong>أحمد مرزوق</strong>
  <span>طنطا، الغربية، مصر &#183; ahmedgoucodj@gmail.com &#183; linkedin.com/in/ahmed-marzouk-5ab797406 &#183; github.com/AhmedMarzouk-AI</span>
</div>

'''


def apply(path, lang, case, rows, new_sections, qr, print_head):
    s = open(path, encoding="utf-8").read()
    orig = s

    # 1. renumber the existing About and Contact sections to 08 and 09
    assert s.count('<span class="num">03</span>') == 1, (path, "num03")
    assert s.count('<span class="num">04</span>') == 1, (path, "num04")
    s = s.replace('<span class="num">03</span>', '<span class="num">08</span>')
    s = s.replace('<span class="num">04</span>', '<span class="num">09</span>')

    # 2. two more building rows, appended at the end of the index list
    anchor = "\n    <div class=\"index__foot\">"
    assert s.count(anchor) == 1, (path, "index foot")
    s = s.replace(anchor, rows.rstrip("\n") + "\n" + anchor)

    # 3. second case study, after the rover one
    anchor = '  <section class="wrap section" id="index">'
    assert s.count(anchor) == 1, (path, "index section")
    s = s.replace(anchor, case.strip("\n") + "\n\n" + anchor)

    # 4. new sections before About
    anchor = '  <section class="wrap section" id="about">'
    assert s.count(anchor) == 1, (path, "about section")
    s = s.replace(anchor, new_sections.strip("\n") + "\n\n" + anchor)

    # 5. QR under the email address
    anchor = '<a class="contact__mail" href="mailto:ahmedgoucodj@gmail.com">ahmedgoucodj@gmail.com</a>'
    assert s.count(anchor) == 1, (path, "contact mail")
    s = s.replace(anchor, anchor + qr)

    # 6. print-only header before main
    anchor = '<main id="main">'
    assert s.count(anchor) == 1, (path, "main")
    s = s.replace(anchor, print_head + anchor)

    open(path, "w", encoding="utf-8").write(s)
    print("%-14s sections=%d rows=%d bytes %d -> %d" % (path, s.count('class="wrap section"'), s.count('index__row'), len(orig), len(s)))


apply(EN, "en", CV_CASE_EN, ROWS_EN, NEW_EN, QR_EN, PRINT_EN)
apply(AR, "ar", CV_CASE_AR, ROWS_AR, NEW_AR, QR_AR, PRINT_AR)
