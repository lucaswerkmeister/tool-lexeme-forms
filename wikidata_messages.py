import cachetools
from markupsafe import Markup
import mwapi  # type: ignore
import threading
import toolforge

user_agent = toolforge.set_user_agent('lexeme-forms', email='mail@lucaswerkmeister.de')

@cachetools.cached(cache=cachetools.TTLCache(maxsize=1024, ttl=24 * 60 * 60),
                   lock=threading.RLock())
def hcaptcha_privacy_policy(language_code: str) -> Markup:
    session = mwapi.Session('https://www.wikidata.org', user_agent=user_agent)
    return Markup(session.post(action='parse',
                               # page='MediaWiki:Hcaptcha-privacy-policy' doesn’t work, unfortunately
                               title='MediaWiki:Hcaptcha-privacy-policy',
                               text='{{int:hcaptcha-privacy-policy}}',
                               prop=['text'],
                               wrapoutputclass='',
                               disablelimitreport=True,
                               formatversion=2)['parse']['text'])
