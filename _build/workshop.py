"""Upcoming workshop announcement (banner on every page + section on the home page).

To announce a new workshop, edit the constants below and rebuild. Both blocks hide
themselves automatically once UNTIL has passed.
"""

from core import t, img
from whatsapp import wa_url, WA_ICON

UNTIL = "2027-01-24"   # last day of the workshop (YYYY-MM-DD)

MESSAGE = ("Assalamu Alaikum! I would like to register for the 10 Days Entrepreneur Business Mindset "
           "Workshop for Ulama (14 January to 24 January). Kindly guide me about admission. JazakAllah Khair.")


def _title():
    return t("10-Day Entrepreneur Business Mindset Workshop for Ulama",
             "علمائے کرام کے لیے 10 روزہ انٹرپرینیور بزنس مائنڈ سیٹ ورکشاپ")


def _dates():
    return t("14 January – 24 January 2027", "14 جنوری تا 24 جنوری 2027")


def announcement_bar():
    return f"""
  <div class="announce" data-until="{UNTIL}">
    <div class="container">
      <span class="announce-tag">{t('Admissions Open', 'داخلے جاری ہیں')}</span>
      <a class="announce-text" href="index.html#workshop">{_title()} <span class="announce-date">· {_dates()}</span> <i class="bi bi-arrow-right"></i></a>
    </div>
  </div>"""


def workshop_section():
    return f"""
  <section class="section-sm workshop" id="workshop" data-until="{UNTIL}">
    <div class="container">
      <div class="workshop-box" data-aos="fade-up">
        <div class="workshop-body">
          <span class="workshop-open"><span class="dot"></span>{t('Admissions Open', 'داخلے جاری ہیں')}</span>
          <h2>{_title()}</h2>
          <div class="workshop-meta">
            <span><i class="bi bi-calendar-event"></i> {_dates()}</span>
            <span><i class="bi bi-clock-history"></i> {t('10 Days', '10 دن')}</span>
            <span><i class="bi bi-people"></i> {t('For Ulama', 'علمائے کرام کے لیے')}</span>
          </div>
          <div class="d-flex flex-wrap gap-3 mt-4">
            <a class="btn-wa" href="{wa_url(message=MESSAGE)}" target="_blank" rel="noopener noreferrer" data-wa="workshop-register">{WA_ICON} {t('Register on WhatsApp', 'واٹس ایپ پر رجسٹر کریں')}</a>
            <a class="btn-ubk btn-outline-white" href="contact.html">{t('Ask a question', 'سوال پوچھیں')}</a>
          </div>
        </div>
        <div class="workshop-media">
          <img src="{img('real-classroom.jpg')}" alt="{t('UBK lecture hall', 'UBK لیکچر ہال')}" loading="lazy">
          <div class="workshop-date" aria-hidden="true"><strong dir="ltr">14–24</strong><span>{t('January', 'جنوری')}</span></div>
        </div>
      </div>
    </div>
  </section>
"""
