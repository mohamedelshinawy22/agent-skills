# Agent Skills

82 skill مجانية بتشتغل على Claude وCodex، كل واحدة بملفاتها ورخصتها. الـ skills دي من عمل أصحابها المكتوبين في الجدول، والمستودع ده بيجمّعها ويسهّل تثبيتها.

Free, open-licensed skills for Claude and Codex, collected in one place. Each belongs to the author listed below and keeps its own license.

## التثبيت

**تطبيق Claude:** حمّل ملف الـ zip من الجدول، وبعدين Customize ثم Skills ثم + ثم Create skill ثم Upload a skill. لازم تشغيل الكود يكون مفعّل من Settings ثم Capabilities.

**Claude Code وCodex، بأمر واحد:** غيّر `social` باسم الـ skill اللي عايزها.

```bash
npx skills add mohamedelshinawy22/agent-skills --skill social -a claude-code -a codex -g
```

النداء: `/social` على Claude Code، و`$social` على Codex.

راجع ملفات أي skill قبل ما تثبّتها. بعضها مكتوب لـ Claude Code أصلًا وممكن يحتاج تعديل على Codex.

## الـ skills

| Skill | بتعمل إيه | التحميل | الرخصة | صاحبها |
| --- | --- | --- | --- | --- |
| [`ai-seo`](skills/ai-seo) | بتخلّي موقعك يتذكر في ردود ChatGPT وPerplexity وAI Overviews. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ai-seo.zip) | MIT | 2025 Corey Haines |
| [`animated-chart`](skills/animated-chart) | بتحوّل أرقامك لرسم بياني متحرك بيلف loop، من غير ما تغيّر أي قيمة. للـ LinkedIn أو الـ newsletter. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/animated-chart.zip) | MIT | 2026 Charlie Hills |
| [`appllama-app-design-skill`](skills/appllama-app-design-skill) | شاشات موبايل بإحساس native بـ Expo وReact Native، ومبنية على دراسة تطبيقات حقيقية. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/appllama-app-design-skill.zip) | MIT | 2026 Antmind Ventures Private Limited (appllama.io) |
| [`arabic-ui-stress`](skills/arabic-ui-stress) | بتختبر أي صفحة أو داشبورد ببيانات عربي صعبة واتجاه RTL، وبتقولك إيه اللي بيكسر وحلّه. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/arabic-ui-stress.zip) | MIT | 2026 mohamedelshinawy22 |
| [`brand-intake`](skills/brand-intake) | خطوة الإعداد لباقي skills الموشن: بتسألك وتاخد صور مرجعية وتطلع brand.md وMOTION.md يمشي عليهم أي فيديو بعد كده. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/brand-intake.zip) | MIT | 2026 Charlie Hills |
| [`competitors`](skills/competitors) | بتعمل صفحات مقارنة وبدائل ("X vs Y") بكلام عادل عن المنافس. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/competitors.zip) | MIT | 2025 Corey Haines |
| [`content-strategy`](skills/content-strategy) | بتخطط المحتوى: مواضيع وأولويات وروزنامة مربوطة بالعملاء والبحث. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/content-strategy.zip) | MIT | 2025 Corey Haines |
| [`copy-editing`](skills/copy-editing) | بتظبط نص موجود وتشدّه من غير ما تعيد كتابته من الأول. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/copy-editing.zip) | MIT | 2025 Corey Haines |
| [`copywriting`](skills/copywriting) | بتكتب كلام الصفحات (رئيسية وlanding وأسعار) بادعاءات ليها دليل. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/copywriting.zip) | MIT | 2025 Corey Haines |
| [`diagram-design`](skills/diagram-design) | بترسم diagrams بهويتك بأنواع كتير (architecture وflowchart وER وGantt وغيرهم) كـ HTML أو SVG أو PNG. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/diagram-design.zip) | MIT | 2025 Cathryn Lavery |
| [`explainer-video`](skills/explainer-video) | فيديوهات شرح بستايلات قنوات YouTube مشهورة بكود Three.js وCanvas، مع صوت وترجمة وتصدير 1080p. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/explainer-video.zip) | MIT | 2026 Crazy Mei (@CrazyKaomei / github.com/kaomei) |
| [`grill-me`](skills/grill-me) | بتستجوبك على خطة أو قرار لحد ما كل نقطة فيه تتحسم. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/grill-me.zip) | MIT | 2026 Matt Pocock (adapted) |
| [`hallmark`](skills/hallmark) | تصميم مواقع وصفحات جديدة شكلها متصمم مش متولّد. للتصميم الجديد مش القديم. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/hallmark.zip) | MIT | 2026 Hallmark contributors |
| [`humanizer`](skills/humanizer) | بتعيد صياغة نص شكله AI عشان يبقى زي كلام صاحبه من غير تغيير المعنى. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/humanizer.zip) | MIT | 2025 Siqi Chen |
| [`hyperframes`](skills/hyperframes) | عمل وتعديل أي فيديو بـ HyperFrames، يعني HTML بيتحوّل لفيديو: إعلانات إطلاق، شروحات، خرايط، captions. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/hyperframes.zip) | Apache-2.0 | في ملف LICENSE |
| [`ig-audit`](skills/ig-audit) | بتحلل اللي نشرته قبل كده على Instagram: إيه اللي نجح وليه، وإيه اللي توقف تعمله. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ig-audit.zip) | MIT | 2026 Jake Schincariol |
| [`ig-caption`](skills/ig-caption) | بتكتب caption الريل أو الـ carousel: سطر يشد قبل "more"، وطلب واحد واضح، وhashtags. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ig-caption.zip) | MIT | 2026 Jake Schincariol |
| [`ig-carousel`](skills/ig-carousel) | بتعمل carousel كامل: غلاف يخلّي الناس تقلب، وكلام كل slide، وملفات 1080×1350. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ig-carousel.zip) | MIT | 2026 Jake Schincariol |
| [`ig-comment`](skills/ig-comment) | بتكتب تعليقات على بوستات غيرك باين إنها من إنسان عنده رأي، مش bot. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ig-comment.zip) | MIT | 2026 Jake Schincariol |
| [`ig-dm`](skills/ig-dm) | بتكتب رسايل DM بتجيب رد: أول رسالة، وعرض التعاون، والمتابعتين. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ig-dm.zip) | MIT | 2026 Jake Schincariol |
| [`ig-human`](skills/ig-human) | بتشيل علامات كتابة الـ AI من أي نص وتقيّمه بخمس اختبارات قبل النشر. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ig-human.zip) | MIT | 2026 Jake Schincariol |
| [`ig-plan`](skills/ig-plan) | بتخطط أسبوعك على Instagram: تنشر إيه وبأي شكل وإمتى، ومع مين تتفاعل. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ig-plan.zip) | MIT | 2026 Jake Schincariol |
| [`ig-profile`](skills/ig-profile) | بتقيّم البروفايل من 100 وتعيد كتابة الأجزاء اللي بتخسّرك نقط: الاسم والـ bio والـ highlights. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ig-profile.zip) | MIT | 2026 Jake Schincariol |
| [`ig-reel`](skills/ig-reel) | بتحوّل فكرة خام لريل: hooks وسكريبت وكلام على الشاشة وتوقيت، ومعاه تقييم قبل التصوير. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ig-reel.zip) | MIT | 2026 Jake Schincariol |
| [`ig-reply`](skills/ig-reply) | بترد على التعليقات اللي عندك، وبترتبها حسب مين يستاهل الرد الأول. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ig-reply.zip) | MIT | 2026 Jake Schincariol |
| [`ig-repurpose`](skills/ig-repurpose) | بتحوّل فيديو أو podcast أو مقال طويل لأسبوع ريلز وcarousels. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ig-repurpose.zip) | MIT | 2026 Jake Schincariol |
| [`ig-story`](skills/ig-story) | بتكتب stories اليوم frame بـ frame، والـ stickers، والـ story اللي بتجيب الناس للـ DM. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ig-story.zip) | MIT | 2026 Jake Schincariol |
| [`ig-viral`](skills/ig-viral) | بتدوّر على الريلز اللي ناجحة دلوقتي في مجالك، وتسمّي معادلة كل hook، وتعمل لك swipe file. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ig-viral.zip) | MIT | 2026 Jake Schincariol |
| [`impeccable`](skills/impeccable) | تصميم ومراجعة وتلميع أي واجهة: مواقع وdashboards وتطبيقات وdesign system. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/impeccable.zip) | Apache-2.0 | في ملف LICENSE |
| [`karpathy-guidelines`](skills/karpathy-guidelines) | قواعد سلوك بتقلل أخطاء الـ AI في الكود: افتراضات واضحة وتعديل محدود ومعيار نجاح يتقاس. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/karpathy-guidelines.zip) | MIT (README only) | multica-ai/andrej-karpathy-skills |
| [`launch`](skills/launch) | بتخطط إطلاق منتج أو feature: الجاهزية والتوقيت وwaitlist وProduct Hunt. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/launch.zip) | MIT | 2025 Corey Haines |
| [`launch-video`](skills/launch-video) | فيديو إطلاق منتج 30 لـ 45 ثانية بشاشات المنتج الحقيقية وحركة كاميرا هادية وCTA واضح. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/launch-video.zip) | MIT | 2026 Charlie Hills |
| [`lead-magnets`](skills/lead-magnets) | بتخطط هدية مجانية مقابل الإيميل: تدّي إيه وتطلب قد إيه. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/lead-magnets.zip) | MIT | 2025 Corey Haines |
| [`learn-my-taste`](skills/learn-my-taste) | بتحوّل ملاحظاتك على الفيديوهات والبوستات والتصميمات لقواعد محفوظة بعد موافقتك، عشان الغلطة ما تتكررش. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/learn-my-taste.zip) | MIT | 2026 mohamedelshinawy22 |
| [`loop-cover`](skills/loop-cover) | بتحوّل غلاف newsletter أو مقال لـ GIF بيلف من غير ما القطع يبان، وعنصر واحد بس هو اللي بيتحرك. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/loop-cover.zip) | MIT | 2026 Charlie Hills |
| [`marketing-ideas`](skills/marketing-ideas) | 139 فكرة تسويق لمنتجات software، للي وقته وميزانيته قليلين. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/marketing-ideas.zip) | MIT | 2025 Corey Haines |
| [`marketing-psychology`](skills/marketing-psychology) | بتطبّق علم النفس في التسويق وتقول لك الأسلوب ده أمين ولا لأ. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/marketing-psychology.zip) | MIT | 2025 Corey Haines |
| [`milestone-reveal`](skills/milestone-reveal) | كليب 12 ثانية بيحتفل برقم وصلت له: نقط بتتجمع لحد ما تكوّن الرقم. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/milestone-reveal.zip) | MIT | 2026 Charlie Hills |
| [`motion-brief-writer`](skills/motion-brief-writer) | بتاخد فكرة موشن مش مترتبة وتطلع منها brief دقيق للتنفيذ، من غير ما تخترع أي رقم. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/motion-brief-writer.zip) | MIT | 2026 Charlie Hills |
| [`motion-effects`](skills/motion-effects) | 16 تأثير موشن جاهز بهويتك (morph، kinetic type، particles) كملف HTML واحد مدته 8 ثواني. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/motion-effects.zip) | MIT | 2026 Charlie Hills |
| [`motion-prompt-writer`](skills/motion-prompt-writer) | بتكتب برومبت Claude Motion كامل من 8 أجزاء من لحظة واحدة توصفها بكلامك. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/motion-prompt-writer.zip) | MIT | 2026 Charlie Hills |
| [`offers`](skills/offers) | بتصمم العرض نفسه: قيمة وضمان وbonuses وتقسيط. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/offers.zip) | MIT | 2025 Corey Haines |
| [`ponytail`](skills/ponytail) | وضع المطوّر الكسلان الشاطر: أصغر تغيير يحل المشكلة كلها ورد قصير. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ponytail.zip) | MIT | 2026 DietrichGebert |
| [`product-marketing`](skills/product-marketing) | بتعمل ملف سياق المنتج (العميل والـ positioning والصوت) اللي باقي skills التسويق بتقرا منه. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/product-marketing.zip) | MIT | 2025 Corey Haines |
| [`reel-export`](skills/reel-export) | بتحوّل فيديو أفقي أو مربع لريل 1080×1920 جاهز للرفع، والكلام جوه الـ safe zone. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/reel-export.zip) | MIT | 2026 Charlie Hills |
| [`reference-to-motion`](skills/reference-to-motion) | بتفكك فيديو أو ستايل عاجبك وتكتب برومبت موشن مشهد بمشهد لموضوعك وهويتك. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/reference-to-motion.zip) | MIT | 2026 Charlie Hills |
| [`sast-analysis`](skills/sast-analysis) | أول خطوة في الفحص: بترسم خريطة المشروع وتطلع sast/architecture.md. شغّلها قبل باقي sast. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-analysis.zip) | MIT | 2026 Utku Sen |
| [`sast-businesslogic`](skills/sast-businesslogic) | بتدوّر على ثغرات منطق الشغل: التلاعب في السعر وتخطي الخطوات والـ race conditions. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-businesslogic.zip) | MIT | 2026 Utku Sen |
| [`sast-fileupload`](skills/sast-fileupload) | بتدوّر على ثغرات رفع الملفات وتخطي فحص الامتداد. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-fileupload.zip) | MIT | 2026 Utku Sen |
| [`sast-graphql`](skills/sast-graphql) | بتدوّر على GraphQL injection. لو المشروع مفيهوش GraphQL بتقف بدري. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-graphql.zip) | MIT | 2026 Utku Sen |
| [`sast-hardcodedsecrets`](skills/sast-hardcodedsecrets) | بتدوّر على مفاتيح وtokens مكتوبة في كود بيوصل للمستخدم. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-hardcodedsecrets.zip) | MIT | 2026 Utku Sen |
| [`sast-idor`](skills/sast-idor) | بتدوّر على IDOR: حد يفتح بيانات حد تاني بتغيير الـ ID. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-idor.zip) | MIT | 2026 Utku Sen |
| [`sast-jwt`](skills/sast-jwt) | بتراجع إصدار الـ JWT والتحقق منه وتدوّر على نقط ضعف. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-jwt.zip) | MIT | 2026 Utku Sen |
| [`sast-missingauth`](skills/sast-missingauth) | بتدوّر على endpoints من غير تسجيل دخول أو صلاحيات ناقصة. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-missingauth.zip) | MIT | 2026 Utku Sen |
| [`sast-pathtraversal`](skills/sast-pathtraversal) | بتدوّر على path traversal، يعني قراية ملفات بره المسموح. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-pathtraversal.zip) | MIT | 2026 Utku Sen |
| [`sast-rce`](skills/sast-rce) | بتدوّر على أماكن ممكن حد يشغّل منها كود أو أوامر على السيرفر. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-rce.zip) | MIT | 2026 Utku Sen |
| [`sast-report`](skills/sast-report) | آخر خطوة: بتجمع كل نتايج sast في تقرير واحد مترتب بالخطورة. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-report.zip) | MIT | 2026 Utku Sen |
| [`sast-sqli`](skills/sast-sqli) | بتدوّر على SQL injection في كل أماكن بناء الاستعلامات. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-sqli.zip) | MIT | 2026 Utku Sen |
| [`sast-ssrf`](skills/sast-ssrf) | بتدوّر على SSRF، يعني السيرفر يتبعت لعنوان المهاجم بيحدده. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-ssrf.zip) | MIT | 2026 Utku Sen |
| [`sast-ssti`](skills/sast-ssti) | بتدوّر على حقن في الـ templates اللي بتتعمل على السيرفر. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-ssti.zip) | MIT | 2026 Utku Sen |
| [`sast-xss`](skills/sast-xss) | بتدوّر على XSS: كلام المستخدم بيتعرض ككود في الصفحة. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-xss.zip) | MIT | 2026 Utku Sen |
| [`sast-xxe`](skills/sast-xxe) | بتدوّر على XXE في أماكن قراية الـ XML. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/sast-xxe.zip) | MIT | 2026 Utku Sen |
| [`security-audit`](skills/security-audit) | مراجعة أمان لكود أو API أو تغيير واحد، ولحد audit كامل لو طلبته صراحة. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/security-audit.zip) | MIT | 2025-2026 Cloudflare, Inc. |
| [`skill-inspector`](skills/skill-inspector) | بتفحص أي skill قبل ما تثبتها: آمنة ولا بتطلب صلاحيات زيادة ولا خبيثة. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/skill-inspector.zip) | Apache-2.0 | في ملف LICENSE |
| [`social`](skills/social) | بوستات وthreads وcarousels وسكريبتات قصيرة لكل منصات السوشيال. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/social.zip) | MIT | 2025 Corey Haines |
| [`taste-copywriting`](skills/taste-copywriting) | بتكتب كلام الواجهات والمواقع بلغة عادية: أزرار وأخطاء وforms وصفحات. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/taste-copywriting.zip) | MIT | 2026 Leonxlnx |
| [`title-sequence-3d`](skills/title-sequence-3d) | مقدمة سينمائية 3D من 8 لـ 15 ثانية بـ Three.js: كاميرا بتتحرك في مشهد وبعدها العنوان ينزل. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/title-sequence-3d.zip) | MIT | 2026 Charlie Hills |
| [`ui-ux-pro-max`](skills/ui-ux-pro-max) | مرجع UI/UX بتبحث فيه: ستايلات وألوان وخطوط وقواعد استخدام لأكتر من stack. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/ui-ux-pro-max.zip) | MIT | 2024 Next Level Builder |
| [`unslop-anything`](skills/unslop-anything) | بتكشف شكل الـ AI والقوالب الجاهزة في التطبيقات والمواقع وتصلحه. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/unslop-anything.zip) | MIT | 2026 Erkam Yaman (https://github.com/erkamyaman) |
| [`vox-explainer`](skills/vox-explainer) | فيديو شرح وثائقي قصير بستايل Vox: ورق مقطّع وhalftone وخط عريض، كله بالكود. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/vox-explainer.zip) | MIT | 2026 Charlie Hills |
| [`watch`](skills/watch) | بتتفرج على فيديو من لينك أو ملف: بتسحب frames والكلام المكتوب وترد على أسئلتك عنه. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/watch.zip) | MIT | 2026 Bradley Bonanno |
| [`yt-audit`](skills/yt-audit) | بتراجع قناتك من الأول للآخر: العناوين والانتظام وأول 15 ثانية، وتقول تصلّح إيه الأول. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/yt-audit.zip) | MIT | 2026 Jake Schincariol |
| [`yt-chapters`](skills/yt-chapters) | بتكتب chapters من الـ transcript وتتأكد إنها ماشية على قواعد YouTube. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/yt-chapters.zip) | MIT | 2026 Jake Schincariol |
| [`yt-comment`](skills/yt-comment) | بتكتب ردود على تعليقات YouTube بأسلوبك وتختار اللي يستاهل الرد. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/yt-comment.zip) | MIT | 2026 Jake Schincariol |
| [`yt-edit`](skills/yt-edit) | بتطلع من الـ transcript قايمة قص بالتوقيت: السكتات والحشو والإعادات. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/yt-edit.zip) | MIT | 2026 Jake Schincariol |
| [`yt-package`](skills/yt-package) | بتكتب العنوان والـ thumbnail كقطعة واحدة وتفحصهم قبل النشر. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/yt-package.zip) | MIT | 2026 Jake Schincariol |
| [`yt-plan`](skills/yt-plan) | بتخطط أسبوع أو شهر رفع على قد طاقتك الحقيقية. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/yt-plan.zip) | MIT | 2026 Jake Schincariol |
| [`yt-retention`](skills/yt-retention) | بتقرا ملف الـ retention وتحدد الناس بتمشي فين بالظبط وتغيّر إيه. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/yt-retention.zip) | MIT | 2026 Jake Schincariol |
| [`yt-script`](skills/yt-script) | بتكتب سكريبت فيديو كامل من فكرة: hooks متقيّمة وعلامات للحظات اللي بتشد المشاهد. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/yt-script.zip) | MIT | 2026 Jake Schincariol |
| [`yt-seo`](skills/yt-seo) | بتكتب الوصف والـ tags على حسب اللي الناس بتكتبه فعلًا في البحث. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/yt-seo.zip) | MIT | 2026 Jake Schincariol |
| [`yt-shorts`](skills/yt-shorts) | بتلاقي الـ Shorts المستخبية جوه فيديو طويل وتكتبها. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/yt-shorts.zip) | MIT | 2026 Jake Schincariol |
| [`yt-viral`](skills/yt-viral) | بتلاقي الفيديوهات اللي عدّت مستوى قناتها في مجالك وتسمّي المعادلة. | [zip](https://github.com/mohamedelshinawy22/agent-skills/raw/main/downloads/yt-viral.zip) | MIT | 2026 Jake Schincariol |

## الرخص

مفيش رخصة واحدة للمستودع كله. كل skill رخصتها في فولدرها، والقايمة في [licenses.csv](licenses.csv). لو إنت صاحب skill وعايز تعديل أو حذف، افتح issue.
