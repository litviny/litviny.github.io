import re,html
h=open('../index.html').read()
head=h[:h.find('<body>')]
parts=re.split(r'(?=<div class="lang-block")',h[h.find('<body>')+6:h.find('</script>',h.find('</main>'))])
tail_js=h[h.find('<script>',h.rfind('</main>')):]
blocks={}
for b in re.findall(r'<div class="lang-block" data-lang="(\w+)"( hidden)?>',h): pass
L={
'ru':dict(title='Школа «Путь к себе»',back='← На главную',eyebrow='Для работников, волонтёров и консультантов',
 lead='Не отдельные лекции, а система подготовки тех, кто помогает людям с наркотической и алкогольной зависимостью.',
 facts='32 учебных часа · 11 дней или трёхдневный интенсив',pdf='Скачать программу (PDF)',
 what='Что такое школа',what_p='Учебный курс по книге «Природа залежності й шлях її подолання». Он объединяет четыре направления подготовки:',
 dirs=['духовное и нравственное восстановление личности','психологическое понимание природы зависимости','практические инструменты поддержки людей с зависимостями','развитие навыков наставничества и служения'],
 fmt='На занятиях: лекции, разбор практических ситуаций, групповая работа, вопросы и ответы.',
 who='Для кого',who_p='Для волонтёров, наставников и консультантов, которые работают с людьми, зависимыми от наркотиков и алкоголя.',
 steps_h='Девятиступенчатая программа восстановления',steps=['Признание бессилия','Природа Бога','Понимание причин зависимости','Незаменимость молитвы и изучения Библии','Как раскрыть в себе Царство Божье?','Незаменимость откровенности с самим собой','Как ходить в силе духа?','Мудрость в отношениях с людьми','Секрет волонтерства или служения'],
 c11='Курс на 11 дней',c11_p='Для тех, кому трудно выделить три полных дня подряд. По 3 часа в день, в 10-й день 2 часа. В дни 1–9 каждый раз тема и очередная ступень программы.',day='День',
 days=['Введение в программу','Понимание природы зависимости','Пути восстановления личности','Личностная деградация и духовные основы восстановления','Биохимические процессы зависимости и внутреннее примирение','Сохранение трезвости и честность перед собой','Бесы и зависимость. Духовная сила','Уязвимость в стрессе и мудрость в отношениях','Роль наставника и служение','Поддержка и практические рекомендации по работе с клиентами','Практические рекомендации по работе с клиентами'],
 c3='Трёхдневный интенсив',c3_p='Та же программа за три полных дня.',
 int=[('Основы восстановления, ступени 1–3','08:00–20:25, из них 10 часов занятий'),('Духовная практика, трезвость, ступени 4–7','07:45–21:20, из них 11 часов занятий'),('Отношения, служение и сопровождение, ступени 8–9','08:30–21:45, из них 11 часов занятий')],
 get='Что получает участник',get_p=['системное понимание природы зависимости','основы духовной и психологической поддержки','методы помощи людям, страдающим зависимостью','базовые навыки наставничества и консультирования','подготовку к волонтёрской и социальной работе в сфере реабилитации'],
 after='После обучения',after_p='Онлайн-встречи, супервизии и поддержка руководителей.',
 org='Как провести школу у себя',org_p='Начинаем с консультации: знакомимся с вашей церковью или центром и определяем потребности. Затем обучаем команду и помогаем дальше на практике.',
 org_p2='Участникам понадобится книга. Для интенсива важно заранее продумать питание, воду и тихое место для отдыха.'),
'uk':dict(title='Школа «Шлях до себе»',back='← На головну',eyebrow='Для працівників, волонтерів і консультантів',
 lead='Не окремі лекції, а система підготовки тих, хто допомагає людям із наркотичною та алкогольною залежністю.',
 facts='32 навчальні години · 11 днів або триденний інтенсив',pdf='Завантажити програму (PDF, російською)',
 what='Що таке школа',what_p='Навчальний курс за книгою «Природа залежності й шлях її подолання». Він охоплює чотири напрями підготовки:',
 dirs=['духовне й моральне відновлення особистості','розуміння психологічної природи залежності','практичні засоби підтримки людей із залежністю','розвиток навичок наставництва й служіння'],
 fmt='На заняттях: лекції, розбір практичних ситуацій, групова робота, запитання та відповіді.',
 who='Для кого',who_p='Для волонтерів, наставників і консультантів, які працюють із людьми, залежними від наркотиків і алкоголю.',
 steps_h='Дев’ятиступенева програма відновлення',steps=['Визнання безсилля','Природа Бога','Розуміння причин залежності','Незамінність молитви й вивчення Біблії','Як розкрити в собі Боже Царство?','Незамінність відвертості із самим собою','Як ходити в силі духу?','Мудрість у стосунках із людьми','Секрет волонтерства або служіння'],
 c11='Курс на 11 днів',c11_p='Для тих, кому важко виділити три повні дні поспіль. По 3 години на день, у 10-й день 2 години. У дні 1–9 щоразу тема й черговий крок програми.',day='День',
 days=['Вступ до програми','Розуміння природи залежності','Шляхи відновлення особистості','Деградація особистості й духовні основи відновлення','Біохімічні процеси залежності й внутрішнє примирення','Збереження тверезості й чесність перед собою','Біси й залежність. Духовна сила','Вразливість у стресі й мудрість у стосунках','Роль наставника й служіння','Підтримка та практичні рекомендації щодо роботи з клієнтами','Практичні рекомендації щодо роботи з клієнтами'],
 c3='Триденний інтенсив',c3_p='Та сама програма за три повні дні.',
 int=[('Основи відновлення, кроки 1–3','08:00–20:25, з них 10 годин занять'),('Духовна практика, тверезість, кроки 4–7','07:45–21:20, з них 11 годин занять'),('Стосунки, служіння та супровід, кроки 8–9','08:30–21:45, з них 11 годин занять')],
 get='Що отримує учасник',get_p=['цілісне розуміння природи залежності','основи духовної та психологічної підтримки','методи допомоги людям із залежністю','базові навички наставництва й консультування','підготовку до волонтерської та соціальної роботи у сфері реабілітації'],
 after='Після навчання',after_p='Онлайн-зустрічі, супервізії та підтримка керівників.',
 org='Як провести школу у себе',org_p='Починаємо з консультації: знайомимося з вашою церквою чи центром і визначаємо потреби. Потім навчаємо команду й допомагаємо далі на практиці.',
 org_p2='Учасникам знадобиться книга. Для інтенсиву важливо заздалегідь подбати про харчування, воду й тихе місце для відпочинку.'),
'en':dict(title='Path to Yourself School',back='← Home',eyebrow='For staff, volunteers and counselors',
 lead='Training for those who help people with drug and alcohol addiction, built as a system, not a set of separate lectures.',
 facts='32 teaching hours · 11 days or a three-day intensive',pdf='Download the program (PDF, in Russian)',
 what='About the school',what_p='A course based on the book «Природа залежності й шлях її подолання». It brings together four areas of training:',
 dirs=['spiritual and moral restoration of the person','a psychological understanding of addiction','practical tools for supporting people with addictions','mentoring and ministry skills'],
 fmt='Classes include lectures, practical case discussions, group work, and questions and answers.',
 who='Who it is for',who_p='Volunteers, mentors and counselors who work with people addicted to drugs and alcohol.',
 steps_h='The nine-step recovery program',steps=['Admitting powerlessness','The nature of God','Understanding the causes of addiction','Why prayer and Bible study cannot be replaced','How to discover the Kingdom of God within you','Why honesty with yourself cannot be replaced','How to walk in the power of the spirit','Wisdom in relationships with people','The secret of volunteering and ministry'],
 c11='The 11-day course',c11_p='For those who cannot take three full days in a row. 3 hours a day, 2 hours on day 10. Days 1–9 each cover a topic and the next step of the program.',day='Day',
 days=['Introduction to the program','Understanding the nature of addiction','Ways to restore the person','Personal degradation and the spiritual foundations of recovery','The biochemistry of addiction and inner reconciliation','Staying sober and being honest with yourself','Demons and addiction. Spiritual strength','Vulnerability under stress and wisdom in relationships','The role of the mentor and ministry','Aftercare and practical guidance for working with clients','Practical guidance for working with clients'],
 c3='The three-day intensive',c3_p='The same program over three full days.',
 int=[('Foundations of recovery, steps 1–3','08:00–20:25, including 10 hours of classes'),('Spiritual practice, sobriety, steps 4–7','07:45–21:20, including 11 hours of classes'),('Relationships, ministry and aftercare, steps 8–9','08:30–21:45, including 11 hours of classes')],
 get='What participants gain',get_p=['a structured understanding of addiction','the basics of spiritual and psychological support','ways to help people struggling with addiction','basic mentoring and counseling skills','preparation for volunteer and social work in rehabilitation'],
 after='After the course',after_p='Online meetings, supervision and support for leaders.',
 org='Hosting the school',org_p='We start with a consultation: we get to know your church or center and assess its needs. Then we train the team and keep helping in practice.',
 org_p2='Participants will need the book. For the intensive, plan meals, water and a quiet place to rest.'),
'es':dict(title='Escuela «Camino hacia ti»',back='← Inicio',eyebrow='Para personal, voluntarios y orientadores',
 lead='No son charlas sueltas, sino un sistema de formación para quienes ayudan a personas con adicción a las drogas y al alcohol.',
 facts='32 horas lectivas · 11 días o un intensivo de tres días',pdf='Descargar el programa (PDF, en ruso)',
 what='Qué es la escuela',what_p='Un curso basado en el libro «Природа залежності й шлях її подолання». Reúne cuatro áreas de formación:',
 dirs=['restauración espiritual y moral de la persona','comprensión psicológica de la adicción','herramientas prácticas para apoyar a personas con adicciones','habilidades de mentoría y servicio'],
 fmt='En las clases: exposiciones, análisis de casos prácticos, trabajo en grupo, preguntas y respuestas.',
 who='Para quién es',who_p='Para voluntarios, mentores y orientadores que trabajan con personas adictas a las drogas y al alcohol.',
 steps_h='El programa de recuperación en nueve pasos',steps=['Reconocer la propia impotencia','La naturaleza de Dios','Comprender las causas de la adicción','La oración y el estudio de la Biblia, insustituibles','¿Cómo descubrir en ti el Reino de Dios?','La sinceridad con uno mismo, insustituible','¿Cómo andar en el poder del espíritu?','Sabiduría en las relaciones con las personas','El secreto del voluntariado y del servicio'],
 c11='El curso de 11 días',c11_p='Para quienes no pueden dedicar tres días completos seguidos. 3 horas al día, 2 horas el día 10. Los días 1–9 tratan un tema y el siguiente paso del programa.',day='Día',
 days=['Introducción al programa','Comprender la naturaleza de la adicción','Caminos para restaurar a la persona','Degradación personal y bases espirituales de la recuperación','La bioquímica de la adicción y la reconciliación interior','Mantener la sobriedad y ser sincero con uno mismo','Los demonios y la adicción. La fuerza espiritual','Vulnerabilidad ante el estrés y sabiduría en las relaciones','El papel del mentor y el servicio','Acompañamiento y recomendaciones prácticas para trabajar con las personas','Recomendaciones prácticas para trabajar con las personas'],
 c3='Intensivo de tres días',c3_p='El mismo programa en tres días completos.',
 int=[('Bases de la recuperación, pasos 1–3','08:00–20:25, con 10 horas de clase'),('Práctica espiritual, sobriedad, pasos 4–7','07:45–21:20, con 11 horas de clase'),('Relaciones, servicio y acompañamiento, pasos 8–9','08:30–21:45, con 11 horas de clase')],
 get='Qué obtiene el participante',get_p=['una comprensión ordenada de la adicción','las bases del apoyo espiritual y psicológico','métodos para ayudar a personas con adicciones','habilidades básicas de mentoría y orientación','preparación para el voluntariado y el trabajo social en rehabilitación'],
 after='Después del curso',after_p='Reuniones en línea, supervisión y apoyo a los líderes.',
 org='Cómo organizar la escuela en tu iglesia o centro',org_p='Empezamos con una consulta: conocemos tu iglesia o centro e identificamos las necesidades. Después formamos al equipo y seguimos ayudando en la práctica.',
 org_p2='Los participantes necesitarán el libro. Para el intensivo conviene prever comida, agua y un lugar tranquilo para descansar.')}
exec(open('themes.py').read())
for k in L: L[k].update(T[k])
ul=lambda xs:'<ul class="sc-list">'+''.join(f'<li>{x}</li>' for x in xs)+'</ul>'
def rows(items): return '<div class="rows">'+''.join('<div class="row">'+(f'<span class="row-num">{n}</span>' if n else '')+f'<div class="file-row-main"><strong class="file-strong">{a}</strong>'+(f'<span class="row-detail">{b}</span>' if b else '')+'</div></div>' for n,a,b in items)+'</div>'
sec=lambda t,body:f'<section class="group"><h2>{t}</h2>{body}</section>'
p=lambda t:f'<p class="para">{t}</p>'
out=head.replace('<link rel="canonical" href="https://litviny.com/">','<link rel="canonical" href="https://litviny.com/school/">')
out=re.sub(r'<title>.*?</title>','<title>Path to Yourself School</title>',out)
out=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Training for staff, volunteers and counselors: 32 teaching hours.">',out)
out=re.sub(r'(property="og:title" content=")[^"]*',r'\1Path to Yourself School',out)
out=out.replace('</style>','.sc-top{display:grid;gap:.8rem;max-width:40rem}.sc-back{color:#2e4b3e;font-size:.9rem;justify-self:start}.sc-facts{font-weight:600;color:#2e4b3e;margin:0}.sc-list{margin:0 0 1rem;padding-inline-start:1.2rem;max-width:40rem}.sc-list li{margin-bottom:4px}.sc-cta{display:flex;flex-wrap:wrap;gap:14px 22px;align-items:flex-start}.sc-pdf{color:#2e4b3e;font-weight:600;padding:.6rem 0}.sc-dir{font:600 1rem/1.4 Inter,system-ui,sans-serif;color:#2e4b3e;margin:1.4rem 0 .4rem;max-width:40rem}.sc-formats{margin-top:1.4rem;font-weight:600;color:#2e4b3e}</style>')+'<body>'
blocksrc=re.split(r'(?=<div class="lang-block" data-lang=")',h[h.find('<body>')+6:h.rfind('</main></div>')+13])
for src in blocksrc:
    if not src: continue
    lang=re.match(r'<div class="lang-block" data-lang="(\w+)"',src).group(1); t=L[lang]
    opening=src[:src.find('<div class="lv-hero">')]  # block, main, page, header, language switcher
    chooser=re.search(r'<details class="lv-chooser"><summary class="lv-cta lv-cta-green">.*?</details>',src,re.S).group(0)
    footer=src[src.find('<div',src.rfind('data-anchor="kontakty"')-200):] if False else None
    k=src.find('data-anchor="kontakty"'); k=src.rfind('<div',0,k)
    w=src.rfind('<section class="group">',0,k)   # "important to know"
    footer=src[w:]
    body=(f'<div class="sc-top"><a class="sc-back" href="/">{t["back"]}</a><p class="lv-eyebrow">{t["eyebrow"]}</p><h1>{t["title"]}</h1>{p(t["lead"])}'
          f'<div class="sc-cta">{chooser}<a class="sc-pdf" href="/school/programma.pdf" download>{t["pdf"]}</a></div></div></div>'
          + sec(t['about'],p(t['about_p']))
          + sec(t['two_h'],'<h3 class="sc-dir">1. '+t['nine_h']+'</h3>'+rows([(f'{i}.',x,'') for i,x in enumerate(t['steps'],1)])
                +'<h3 class="sc-dir">2. '+t['lessons_h']+'</h3>'+rows([(f'{i}.',x,'') for i,x in enumerate(t['lessons'],1)])
                +f'<p class="para sc-formats">{t["formats"]}</p>')
          + sec(t['get'],ul(t['get_p']))
          + sec(t['after'],p(t['after_p']))
          + sec(t['org'],p(t['org_p'])+p(t['org_p2'])+chooser))
    out+=opening+body+footer
out+=tail_js
out=out.replace("path:function(){return '/'+cur()}","path:function(){return '/school/'+cur()}")
titles='const titles={'+','.join(f'"{k}":"{v["title"]}"' for k,v in L.items())+'};'
out,n=re.subn(r'const titles=\{.*?\};',lambda m:titles,out); assert n==1
# the school page is one address with 4 languages: keep in-page switching
out=re.sub(r'<a href="/(\w\w)/" lang="\1" hreflang="\1" aria-label="([^"]+)"( aria-current="page")? class="lv-language" data-set="\1">([^<]+)</a>',
           lambda m:f'<button type="button" lang="{m[1]}" aria-label="{m[2]}"'+(' aria-pressed="true"' if m[3] else '')+f' class="lv-language" data-set="{m[1]}">{m[4]}</button>',out)
out=out.replace('.lv-language[aria-current="page"]','.lv-language[aria-pressed="true"]')
out=re.sub(r'\n<link rel="alternate" hreflang="[^>]*>','',out)
a="if(b){try{localStorage.setItem('lang',b.dataset.set)}catch{}}"; assert a in out
out=out.replace(a,"if(b){setLang(b.dataset.set);try{localStorage.setItem('lang',b.dataset.set)}catch{}}")
open('index.html','w').write(out)
# main page draft with link
txt={'Записаться / задать вопрос':'Подробнее о школе →'}
more=['Подробнее о школе →','Докладніше про школу →','More about the school →','Más sobre la escuela →']
pos=[m.start() for m in re.finditer(r'<div class="lv-school-actions">',h)]; assert len(pos)==4
m2=h
order=[re.search(r'data-lang="(\w+)"',h[h.rfind('<div class="lang-block"',0,x):x]).group(1) for x in pos]
names=dict(zip(['ru','uk','en','es'],more))
for x,lang in reversed(list(zip(pos,order))):
    e=m2.find('</details></div>',x)+len('</details>')
    m2=m2[:e]+f'<a class="sc-more" href="/school/">{names[lang]}</a>'+m2[e:]
m2=m2.replace('</style>','.sc-more{display:block;margin-top:14px;color:#2e4b3e;font-weight:600}</style>')
open('main.html','w').write(m2)
import subprocess,sys
subprocess.run([sys.executable,'../_tools/build_lang.py','main.html','lang','--school'],check=True)
print('ok',len(out))

# brochure (RU)
t=L['ru']
li=lambda xs,tag='ul':f'<{tag}>'+''.join(f'<li>{x}</li>' for x in xs)+f'</{tag}>'
contacts='<div class="box"><b>Записаться или задать вопрос</b><br>Антон и Татьяна Литвин (США): +1 (814) 738-3866, Telegram и WhatsApp<br>Испания, Евгений: +34 666 651 837<br>Украина, Игорь: +380 95 604 92 58 · Сергей: +380 73 253 52 35<br><a href="https://litviny.com/school/">litviny.com/school</a></div>'
css='@page{size:Letter;margin:0}*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}body{margin:0;font:10.5pt/1.45 Inter,sans-serif;color:#3a342b}.pg{width:8.5in;height:11in;padding:.6in .7in;background:#f7f1e3;page-break-after:always;overflow:hidden}h1,h2{font-family:"PT Serif",serif;font-weight:400;color:#2e4b3e;margin:0}h1{font-size:28pt}h2{font-size:14.5pt;margin:16px 0 6px}.eb{color:#9a6b23;font-size:8.5pt;font-weight:600;letter-spacing:.2em;text-transform:uppercase}p{margin:0 0 8px}ul,ol{margin:0 0 8px;padding-left:18px}h3{font-size:10.5pt;color:#2e4b3e;margin:10px 0 4px}.f{font-weight:600;color:#2e4b3e;margin-top:8px}.cols{columns:3;column-gap:20px;font-size:9.5pt;line-height:1.4}.cols ul{padding-left:14px}.st{break-inside:avoid;margin-bottom:8px}.st b{color:#2e4b3e}.st ul{margin:2px 0 0}.box{margin-top:14px;background:#2e4b3e;color:#f7f1e3;border-radius:12px;padding:14px 18px}.box a{color:#f7f1e3}.small{font-size:8.5pt;color:#6d6558;margin-top:10px}'
doc=(f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=PT+Serif&display=swap"><style>{css}</style></head><body>'
 f'<div class="pg"><p class="eb">{t["eyebrow"]}</p><h1>{t["title"]}</h1><p>{t["lead"]}</p><h2>{t["about"]}</h2><p>{t["about_p"]}</p><h2>{t["two_h"]}</h2><h3>1. {t["nine_h"]}</h3>{li(t["steps"],"ol")}<h3>2. {t["lessons_h"]}</h3>{li(t["lessons"],"ol")}<p class="f">{t["formats"]}</p></div>'
 f'<div class="pg"><h2 style="margin-top:0">{t["get"]}</h2>{li(t["get_p"])}<h2>{t["after"]}</h2><p>{t["after_p"]}</p><h2>{t["org"]}</h2><p>{t["org_p"]}</p><p>{t["org_p2"]}</p>{contacts}<p class="small">Мы не врачи и не психиатры. Эти материалы носят просветительский характер.</p></div></body></html>')
open('brochure.html','w').write(doc)
