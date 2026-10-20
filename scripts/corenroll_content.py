"""CoreEnroll year-end email content and table-based email layout."""
from html import escape

BASE = 'https://sozdatel3.github.io/Julia-new-mails'
SLUG = 'corenroll-year-end'
SIGNATURE = ('https://cdn.hihello.me/cards/a92d8d05-9744-485f-97db-dd154c2b085b/'
             '7yEDl0iznDaCbowfNEA8KXVj6mo2/signature_qrcode.png?generated=1753138148808')
BLUE = '#405dbc'


def paragraph(text):
    return '<p style="margin:0 0 18px;">' + text + '</p>'


def heading(text):
    return ('<h2 style="margin:28px 0 14px; padding-top:24px; border-top:1px solid #e5e8ef; '
            'font-size:20px; line-height:27px; color:#171824;">' + text + '</h2>')


def bullets(items):
    return ('<ul style="margin:0 0 20px; padding-left:23px;">' + ''.join(
        '<li style="margin:0 0 8px; padding-left:3px;">' + item + '</li>' for item in items) + '</ul>')


def button(label, url):
    return ('<table role="presentation" class="cta-table" cellspacing="0" cellpadding="0" border="0" '
            'style="max-width:100%; margin:0 0 12px;"><tr><td bgcolor="' + BLUE + '" '
            'style="border:0; border-radius:5px; text-align:center; mso-padding-alt:13px 20px;">'
            '<a class="cta-link" href="' + escape(url, quote=True) + '" style="display:block; padding:13px 20px; '
            'border:0; border-radius:5px; color:#ffffff; font-family:Arial, Helvetica, sans-serif; '
            'font-size:15px; line-height:22px; font-weight:bold; text-decoration:none;">' + label + '</a></td></tr></table>')


def body(language):
    if language == 'en':
        sections = [
            paragraph('Thank you for trusting me with your dental and other insurance needs. As we enter the final months of 2026, I’d like to share a few reminders to help you make the most of your coverage.'),
            heading('Use Your Remaining Dental Benefits by December 31'),
            paragraph('Your CoreEnroll Delta Dental or MetLife plan follows a calendar-year schedule, so your annual benefits reset on <strong>January 1, 2027</strong>. Unused benefits generally do not carry over, although certain Delta Dental plans allow limited rollover when specific requirements are met.'),
            paragraph('Now is a good time to review your remaining benefits and schedule any necessary treatment. Dental appointments fill quickly toward year-end, so consider scheduling:'),
            bullets(['A cleaning and routine exam', 'Treatment for cavities or a root canal', 'A crown, bridge, implant-related treatment, or other postponed dental work covered by your plan']),
            heading('Planning an Implant? Now May Be a Great Time to Start'),
            paragraph('<strong>Contact me before having a tooth extracted.</strong> Depending on your situation, adding another insurance plan before extraction may help reduce your costs for an implant and related treatment.'),
            paragraph('The CoreEnroll Delta Dental PPO and MetLife PPO plans offered through me have <strong>no missing-tooth clause</strong>. This means a tooth extracted before your coverage began is not automatically excluded from replacement benefits. Coverage for a bridge or implant still depends on your specific plan—not all plans cover implants. This is a valuable feature that many other dental plans do not offer.'),
            heading('Check Your Benefits and Find a Dentist'),
            paragraph('Review your remaining benefits, claims, and participating dentists online. If you have not yet created your member account, please do so:'),
            button('Delta Dental Member Account', 'https://www.deltadentalct.com/'),
            button('MetLife Member Account', 'https://www.metlife.com/'),
            paragraph('For MetLife registration, when prompted to identify your employer or association, choose <strong>Option 1</strong> and enter <strong>USI Affinity</strong>.'),
            paragraph('Use these directories to find participating dentists:'),
            button('Find a Delta Dental Dentist', 'https://www.deltadentalct.com/fad/search'),
            paragraph('For Delta Dental, select the network listed on your plan.'),
            button('Find a MetLife Dentist', 'https://providers.online.metlife.com/findDentist'),
            paragraph('For MetLife, select your plan’s PDP network.'),
            paragraph('Choosing an in-network dentist can help you access negotiated fees and stretch your benefits further.'),
            heading('Help Friends and Family Get Covered'),
            paragraph('If someone you know needs dental coverage or has been postponing treatment, please share NoWaitDental.com.'),
            button('Explore NoWaitDental.com', 'https://nowaitdental.com/'),
            paragraph('We offer PPO options from Delta Dental, MetLife, Guardian, and Ameritas, with plans available without waiting periods for major procedures. Eligible Ameritas plans can begin as soon as the next day. Benefits and availability vary by plan and state.'),
            paragraph('For extensive dental work, combining more than one plan may provide additional benefits, subject to each plan’s coordination-of-benefits rules.'),
            paragraph('<strong>Enroll by October 20 for a November 1 effective date on eligible plans.</strong> With careful planning, members whose benefits reset in January may be able to use their 2026 benefits and then access a new annual maximum in 2027—potentially saving thousands on covered treatment.'),
            heading('Explore More Benefits Through CoreEnroll'),
            paragraph('Your CoreEnroll membership also gives you access to additional coverage options, including:'),
            bullets(['Medical plan options with access to the Cigna PPO nationwide network', 'Guaranteed-issue life insurance options up to $50,000', 'Simplified-issue life insurance options up to $300,000', 'Guaranteed-issue critical illness coverage up to $30,000', 'Accident insurance', 'Vision coverage']),
            paragraph('Availability, eligibility, and coverage terms vary by product. Log in at CoreEnroll.com to explore your options.'),
            button('Explore Your CoreEnroll Benefits', 'https://www.corenroll.com/'),
            heading('Protection Beyond Dental Insurance'),
            paragraph('I also offer free, personalized consultations to review your financial protection and insurance needs, including:'),
            bullets(['Life insurance with living benefits: eligible benefits for qualifying conditions such as cancer, heart attack, or stroke', 'Critical and chronic illness protection', 'Long-term care insurance: protection against the financial impact of needing care', 'Disability income protection: coverage to help protect your paycheck']),
            paragraph('If you have minor children, I especially encourage you to watch <strong>“Your Children, Your Money, Your Peace of Mind,”</strong> the webinar I presented with Natalia Kabbe, an estate attorney in Naperville, Illinois.'),
            button('Watch the Webinar', 'https://webinar.juliabarinova.com/'),
            button('Schedule a Consultation', 'https://calendly.com/jbarinova'),
            paragraph('Please email me with any questions about your coverage or for help reviewing your options. I’m always happy to help you and your family plan ahead with confidence.'),
            paragraph('Warm regards,'),
            paragraph('<strong>Julia Barinova, MBA</strong><br>Independent Insurance Broker<br><span style="color:#5f6475;">Passion for Protection</span>'),
            button('JuliaBarinova.com', 'https://juliabarinova.com/'),
            button('NoWaitDental.com', 'https://nowaitdental.com/'),
        ]
    else:
        sections = [
            paragraph('Спасибо, что доверяете мне заботу о вашем стоматологическом и другом страховании. В последние месяцы 2026 года я хочу поделиться несколькими напоминаниями, которые помогут вам максимально использовать возможности вашей страховки.'),
            heading('Используйте оставшиеся стоматологические бенефиты до 31 декабря'),
            paragraph('Ваш план CoreEnroll Delta Dental или MetLife действует по календарному году, поэтому годовые бенефиты обновятся <strong>1 января 2027 года</strong>. Неиспользованные бенефиты, как правило, не переносятся на следующий год, хотя некоторые планы Delta Dental допускают ограниченный перенос при выполнении определённых условий.'),
            paragraph('Сейчас подходящее время проверить оставшиеся бенефиты и запланировать необходимое лечение. К концу года свободные места у стоматологов быстро заканчиваются, поэтому стоит заранее записаться на:'),
            bullets(['Профессиональную чистку и профилактический осмотр', 'Лечение кариеса или корневых каналов', 'Установку коронки, моста, лечение, связанное с имплантацией, или другие отложенные процедуры, покрываемые вашим планом']),
            heading('Планируете имплантацию? Возможно, сейчас подходящий момент начать'),
            paragraph('<strong>Свяжитесь со мной до удаления зуба.</strong> В зависимости от вашей ситуации оформление дополнительного страхового плана до удаления может помочь сократить расходы на имплантацию и связанные процедуры.'),
            paragraph('В предлагаемых мной планах CoreEnroll Delta Dental PPO и MetLife PPO <strong>нет условия об исключении ранее отсутствовавшего зуба (missing-tooth clause)</strong>. Это означает, что зуб, удалённый до начала действия страховки, не исключается автоматически из покрытия его замещения. Покрытие моста или импланта по-прежнему зависит от конкретного плана: не все планы покрывают имплантацию. Это важное преимущество, которого нет во многих других стоматологических планах.'),
            heading('Проверьте бенефиты и найдите стоматолога'),
            paragraph('Проверяйте оставшиеся бенефиты, страховые обращения и список участвующих стоматологов онлайн. Если вы ещё не создали личный кабинет, пожалуйста, зарегистрируйтесь:'),
            button('Личный кабинет Delta Dental', 'https://www.deltadentalct.com/'),
            button('Личный кабинет MetLife', 'https://www.metlife.com/'),
            paragraph('При регистрации в MetLife, когда потребуется указать работодателя или ассоциацию, выберите <strong>Option 1</strong> и введите <strong>USI Affinity</strong>.'),
            paragraph('Для поиска стоматологов, участвующих в программе, воспользуйтесь каталогами:'),
            button('Найти стоматолога Delta Dental', 'https://www.deltadentalct.com/fad/search'),
            paragraph('Для Delta Dental выберите сеть, указанную в вашем плане.'),
            button('Найти стоматолога MetLife', 'https://providers.online.metlife.com/findDentist'),
            paragraph('Для MetLife выберите сеть PDP вашего плана.'),
            paragraph('Выбирая стоматолога внутри сети, вы можете воспользоваться согласованными расценками и эффективнее использовать бенефиты.'),
            heading('Помогите друзьям и близким оформить страховку'),
            paragraph('Если кому-то из ваших знакомых нужна стоматологическая страховка или они откладывают лечение, пожалуйста, поделитесь сайтом NoWaitDental.com.'),
            button('Перейти на NoWaitDental.com', 'https://nowaitdental.com/'),
            paragraph('Мы предлагаем PPO-планы Delta Dental, MetLife, Guardian и Ameritas, в том числе варианты без периодов ожидания для серьёзных стоматологических процедур. Подходящие планы Ameritas могут начать действовать уже на следующий день. Бенефиты и доступность зависят от плана и штата.'),
            paragraph('При значительном объёме стоматологического лечения сочетание нескольких планов может предоставить дополнительные бенефиты с учётом правил координации выплат каждого плана.'),
            paragraph('<strong>Оформите подходящий план не позднее 20 октября, чтобы покрытие началось 1 ноября.</strong> При грамотном планировании участники, чьи бенефиты обновляются в январе, могут использовать бенефиты 2026 года, а затем получить доступ к новому годовому максимуму в 2027 году, потенциально сэкономив тысячи долларов на покрываемом лечении.'),
            heading('Другие возможности CoreEnroll'),
            paragraph('Членство в CoreEnroll также открывает доступ к дополнительным вариантам покрытия, включая:'),
            bullets(['Варианты медицинских планов с доступом к общенациональной сети Cigna PPO', 'Варианты страхования жизни с гарантированным принятием на сумму до $50,000', 'Варианты страхования жизни с упрощённым андеррайтингом на сумму до $300,000', 'Покрытие критических заболеваний с гарантированным принятием на сумму до $30,000', 'Страхование от несчастных случаев', 'Страхование зрения']),
            paragraph('Доступность, требования к участникам и условия покрытия зависят от продукта. Войдите на CoreEnroll.com, чтобы изучить варианты.'),
            button('Посмотреть бенефиты CoreEnroll', 'https://www.corenroll.com/'),
            heading('Защита не только для стоматологического лечения'),
            paragraph('Я также предлагаю бесплатные индивидуальные консультации по вопросам финансовой защиты и страхования, включая:'),
            bullets(['Страхование жизни с прижизненными выплатами: предусмотренные планом выплаты при определённых состояниях, таких как рак, инфаркт или инсульт', 'Защиту при критических и хронических заболеваниях', 'Страхование долгосрочного ухода: защиту от финансовых последствий необходимости в уходе', 'Защиту дохода при потере трудоспособности: покрытие, помогающее защитить вашу зарплату']),
            paragraph('Если у вас есть несовершеннолетние дети, особенно рекомендую посмотреть вебинар <strong>«Ваши дети. Ваши деньги. Ваше спокойствие»</strong>, который мы провели вместе с Натальей Каббе, адвокатом по вопросам наследственного планирования из Нейпервилла, штат Иллинойс.'),
            button('Посмотреть вебинар', 'https://webinar.juliabarinova.com/'),
            button('Записаться на консультацию', 'https://calendly.com/jbarinova'),
            paragraph('Пожалуйста, напишите мне, если у вас есть вопросы о вашем покрытии или нужна помощь в выборе вариантов. Я всегда рада помочь вам и вашей семье увереннее планировать будущее.'),
            paragraph('С теплом,'),
            paragraph('<strong>Юлия Баринова, MBA</strong><br>Независимый страховой брокер<br><span style="color:#5f6475;">Passion for Protection</span>'),
            button('JuliaBarinova.com', 'https://juliabarinova.com/'),
            button('NoWaitDental.com', 'https://nowaitdental.com/'),
        ]
    return '\n'.join(sections)


def render(language, greeting='{{greeting_html}}', language_url='{{language_url}}', public=False):
    english = language == 'en'
    title = 'Your year-end CoreEnroll benefits' if english else 'Ваши бенефиты CoreEnroll к концу года'
    preheader = ('Year-end dental reminders, member portals, and more ways to protect your family.' if english
                 else 'Стоматологические бенефиты до конца года, личные кабинеты и защита вашей семьи.')
    language_label = 'Читать на RU' if english else 'EN Version'
    review_label = 'Leave a Google Review' if english else 'Оставить отзыв в Google'
    thanks = 'Thank you for your business!' if english else 'Спасибо за ваше доверие!'
    confidentiality = ('This message (including any attachments) is confidential, may be privileged and is intended solely for the use of the individual or entity to which they are addressed. If the reader of this message is not the intended recipient, any review, dissemination, distribution, or copying of this communication is strictly prohibited. If you have received this communication in error, please destroy it immediately, and notify us by return e-mail.' if english else
                       'Это сообщение (включая приложения, если они есть) является конфиденциальным, может содержать информацию с ограниченным доступом и предназначено исключительно указанному получателю. Если вы не являетесь адресатом, просмотр, распространение, передача или копирование сообщения запрещены. Если вы получили его по ошибке, пожалуйста, немедленно удалите его и уведомите нас ответным письмом.')
    script = '<script src="../assets/corenroll-name.js"></script>' if public else ''
    return f'''<!DOCTYPE html>
<html lang="{language}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="referrer" content="no-referrer">
  <title>{title} | Julia Barinova</title>
  <style>
    @media screen and (max-width:480px) {{
      .email-pad {{ padding-left:20px !important; padding-right:20px !important; }}
      .email-shell {{ padding:0 !important; }}
      .email-title {{ font-size:26px !important; line-height:34px !important; }}
      .cta-table {{ width:100% !important; }}
      .cta-link {{ padding-left:12px !important; padding-right:12px !important; }}
      .language-link {{ padding:10px 12px !important; font-size:12px !important; }}
    }}
  </style>
</head>
<body style="margin:0; padding:0; background-color:#f4f6ff; font-family:Arial, Helvetica, sans-serif; color:#171824;">
  <div style="display:none; max-height:0; overflow:hidden; opacity:0; color:transparent; mso-hide:all;">{preheader}</div>
  <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="width:100%; background-color:#f4f6ff;">
    <tr><td class="email-shell" align="center" style="padding:24px 12px;">
      <!--[if mso]><table role="presentation" width="640" cellspacing="0" cellpadding="0" border="0"><tr><td><![endif]-->
      <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="width:100%; max-width:640px; background-color:#ffffff;">
        <tr><td class="email-pad" style="padding:24px 32px; border-bottom:1px solid #e5e8ef;">
          <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr>
            <td style="font-family:Arial, Helvetica, sans-serif; font-size:14px; line-height:21px; color:#171824; font-weight:bold;">Julia Barinova, MBA<br><span style="font-size:12px; color:#5f6475; font-weight:normal;">Julia Barinova Inc.</span></td>
            <td align="right" style="padding-left:12px;"><a class="language-link" data-language-link href="{escape(language_url, quote=True)}" style="display:inline-block; padding:11px 15px; border:0; border-radius:5px; background-color:#405dbc; color:#ffffff; font-family:Arial, Helvetica, sans-serif; font-size:13px; line-height:18px; font-weight:bold; text-decoration:none; white-space:nowrap;">{language_label}</a></td>
          </tr></table>
        </td></tr>
        <tr><td class="email-pad" style="padding:28px 32px 26px; font-family:Arial, Helvetica, sans-serif; font-size:16px; line-height:26px; color:#171824;">
          <h1 class="email-title" style="margin:0 0 26px; font-size:29px; line-height:37px; color:#171824;">{title}</h1>
          <p data-greeting style="margin:0 0 18px;">{greeting}</p>
          {body(language)}
        </td></tr>
        <tr><td class="email-pad" align="center" style="padding:26px 32px; border-top:1px solid #e5e8ef; text-align:center; font-family:Arial, Helvetica, sans-serif;">
          <p style="margin:0 0 16px; font-size:17px; line-height:24px; font-weight:bold; color:#171824;">Connect with Julia</p>
          <a href="https://hihello.com/hi/jbarinova" style="text-decoration:none;"><img src="{SIGNATURE}" width="360" alt="Julia Barinova, MBA. Digital contact card." style="display:block; width:360px; max-width:100%; height:auto; border:0; margin:0 auto 18px;"></a>
          <table role="presentation" cellspacing="0" cellpadding="0" border="0" style="margin:0 auto 18px;"><tr><td bgcolor="#405dbc" style="border:0; border-radius:5px; text-align:center;"><a href="https://hihello.com/hi/jbarinova" style="display:block; padding:13px 20px; border:0; border-radius:5px; color:#ffffff; font-size:15px; line-height:22px; font-weight:bold; text-decoration:none;">Connect with Julia</a></td></tr></table>
          <p style="margin:0 0 18px; font-size:14px; line-height:22px;"><a href="mailto:julia@juliabarinova.com" style="color:#405dbc; text-decoration:none;">julia@juliabarinova.com</a></p>
          <table role="presentation" cellspacing="0" cellpadding="0" border="0" style="margin:0 auto 18px;"><tr><td bgcolor="#405dbc" style="border:0; border-radius:5px; text-align:center;"><a href="https://g.co/kgs/tVQ522j" style="display:block; padding:13px 20px; border:0; border-radius:5px; color:#ffffff; font-size:15px; line-height:22px; font-weight:bold; text-decoration:none;">{review_label}</a></td></tr></table>
          <p style="margin:0; font-size:14px; line-height:22px; color:#5f6475;">{thanks}</p>
        </td></tr>
        <tr><td class="email-pad" style="padding:22px 32px 28px; border-top:1px solid #e5e8ef; font-size:11px; line-height:17px; color:#777b87;">{confidentiality}</td></tr>
      </table>
      <!--[if mso]></td></tr></table><![endif]-->
    </td></tr>
  </table>
{script}
</body>
</html>
'''
