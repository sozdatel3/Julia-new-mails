"""Build Julia's New Year letter and the two static language versions."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://sozdatel3.github.io/Julia-new-mails'
SLUG = 'new-year-2027'
CARD = 'assets/julia-new-year-2027.jpg'

EN = """My dear friends,

From the bottom of my heart, I wish you good health, happiness, love, prosperity, and confidence in the future. And for all of us, I wish for peace on Earth!

But as your insurance advisor, I’d like to go a little deeper.

I care about how you live your life. Do you make time for physical activity and healthy eating? If you smoke, are you trying to quit? Do you go for annual checkups and get your blood work done? Do you see your dentist regularly to avoid costly problems down the road? Do you remember to get mammograms starting at age 40 and to get screened for colorectal cancer starting at age 45?

Do you give your mental health enough attention? Through my work, I’ve come to see more and more clearly how closely our physical health, emotional well-being, and stress are connected. And I sincerely wish you as little stress as possible!

I care about whether your financial future and your children’s financial future are secure. Is your income protected if something unexpected happens? Have you thought about how you’ll live comfortably as you age and get the care you need? Have you taken care of your financial and legal planning?

I’ve been through a lot in my own life, and I feel that I’m right where I belong in my profession. I love my work and our conversations, and I’m grateful for the chance to help so many people.

And my greatest wish for you as your insurance advisor is that you stay healthy and happy, and that you never need to use the insurance you have for life’s most difficult moments!

Thank you for your trust. Take care of yourselves and your loved ones.

Happy New Year 2027!

With warm hugs from cold New York City! ❤️

Yours, Julia"""

RU = """Мои дорогие!

От всей души желаю вам здоровья, счастья, любви, процветания и уверенности в завтрашнем дне. И всем нам — мирного неба над всей планетой!

Но как ваш страховой адвайзер мне хочется пойти немного глубже.

Мне небезразлично, какой образ жизни вы ведёте. Находите ли время для физической активности, здорового питания, стараетесь ли отказаться от курения? Проходите ли ежегодные чекапы, сдаёте ли анализы крови? Регулярно ли посещаете стоматолога, чтобы избежать дорогостоящих проблем в будущем? Не забываете ли о маммограммах с 40 лет и скрининге на рак кишечника с 45 лет?

Достаточно ли внимания вы уделяете своему ментальному здоровью? В силу своей профессии я всё больше понимаю, насколько тесно взаимосвязаны наше физическое здоровье, эмоциональное состояние и стресс. И последнего я вам искренне желаю как можно меньше!

Меня заботит, защищено ли ваше собственное финансовое будущее и будущее ваших детей. Защищён ли ваш доход на случай непредвиденных обстоятельств? Продумали ли вы, как обеспечить себе достойную старость и необходимый уход? Позаботились ли о финансовом и юридическом планировании?

Я сама через многое прошла в жизни и чувствую, что в своей профессии нахожусь на своём месте. Я люблю свою работу, наше общение и благодарна за возможность быть полезной стольким людям.

И моё самое большое пожелание вам как страхового адвайзера — будьте здоровы и счастливы, и пусть ваши страховки на случай серьёзных жизненных испытаний никогда вам не понадобятся!

Спасибо вам за доверие. Берегите себя и своих близких.

С Новым 2027 годом!

С тёплыми объятиями из холодного Нью-Йорка! ❤️

Ваша Юлия"""


def render(language):
    if language == 'en':
        letter, author, other, button = EN, 'Julia Barinova', 'ru', 'Читать на русском'
        alt = 'Happy New Year 2027! Julia Barinova in New York City.'
    else:
        letter, author, other, button = RU, 'Юлия Баринова', 'en', 'Read in English'
        alt = 'С Новым 2027 годом! Юлия Баринова в Нью-Йорке.'
    greeting, *paragraphs, wish, hugs, signature = map(escape, letter.split('\n\n'))
    body = '\n          '.join(f'<p style="margin:0 0 19px;">{p}</p>' for p in paragraphs)
    return f"""<!DOCTYPE html>
<html lang="{language}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="referrer" content="no-referrer">
  <meta name="x-apple-disable-message-reformatting">
  <title>{wish} | {author}</title>
  <style>
    @media screen and (max-width:580px) {{
      .header {{ padding:14px 16px !important; }}
      .letter {{ padding:26px 20px 38px !important; font-size:17px !important; line-height:27px !important; }}
      .author {{ font-size:18px !important; line-height:21px !important; }}
      .language {{ padding:11px 10px !important; font-size:12px !important; }}
    }}
  </style>
</head>
<body style="margin:0; padding:0; background:#ffffff; color:#202331;">
  <div style="display:none; max-height:0; overflow:hidden; opacity:0; mso-hide:all;">{escape(paragraphs[0].split('.')[0])}.</div>
  <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" bgcolor="#ffffff">
    <tr><td align="center">
      <!--[if mso]><table role="presentation" width="560" cellspacing="0" cellpadding="0" border="0"><tr><td><![endif]-->
      <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="width:100%; max-width:560px;">
        <tr><td class="header" style="padding:22px 0 18px;">
          <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr>
            <td class="author" style="font:22px/26px Georgia, 'Times New Roman', serif; color:#171824; padding-right:8px;">{author}</td>
            <td align="right">
              <table role="presentation" cellspacing="0" cellpadding="0" border="0"><tr>
                <td bgcolor="#405dbc" style="border-radius:5px; mso-padding-alt:12px 16px;">
                  <a class="language" lang="{other}" hreflang="{other}" href="{BASE}/{other}/{SLUG}.html" style="display:inline-block; padding:12px 16px; color:#ffffff; font:bold 13px/18px Arial, Helvetica, sans-serif; text-decoration:none; white-space:nowrap;">{button}</a>
                </td>
              </tr></table>
            </td>
          </tr></table>
        </td></tr>
        <tr><td style="font:16px/22px Georgia, serif; color:#202331;">
          <img width="560" src="{BASE}/{CARD}" alt="{alt}" style="display:block; width:100%; max-width:560px; height:auto; border:0;">
        </td></tr>
        <tr><td class="letter" style="padding:32px 8px 52px; font-family:Georgia, 'Times New Roman', serif; font-size:18px; line-height:29px; color:#202331;">
          <h1 style="margin:0 0 18px; font-size:28px; line-height:35px; font-weight:normal;">{greeting}</h1>
          {body}
          <p style="margin:28px 0 12px; font-size:24px; line-height:32px; color:#171824;">{wish}</p>
          <p style="margin:0 0 8px;">{hugs}</p>
          <p style="margin:0; font-size:22px; line-height:30px; font-style:italic;">{signature}</p>
        </td></tr>
      </table>
      <!--[if mso]></td></tr></table><![endif]-->
    </td></tr>
  </table>
</body>
</html>
"""


if __name__ == '__main__':
    for lang in ('en', 'ru'):
        (ROOT / lang / f'{SLUG}.html').write_text(render(lang), encoding='utf-8')
    (ROOT / 'emails' / f'{SLUG}.html').write_text(render('en'), encoding='utf-8')
