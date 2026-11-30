# Put both places in the top tab bar of each page, and make the 斬龍山 page the site's front page (index.html).
# Usage (from this folder): python add_tabs.py <zhanlongshan.html> <haoshi.html>
import sys, re
NAV = '<nav class="city-nav" aria-label="Place"><a aria-current="page" id="placeTab" href="#"></a></nav>'
PAGES = [('斬龍山', 'index.html'), ('好室連連', 'pocket-city-haoshi.html')]

def tabs(current):
    out = []
    for name, href in PAGES:
        if name == current: out.append('<a aria-current="page" id="placeTab" href="%s"></a>' % href)
        else: out.append('<a href="%s">%s</a>' % (href, name))
    return '<nav class="city-nav" aria-label="Place">' + ''.join(out) + '</nav>'

def patch(src, current, dst):
    s = open(src, encoding='utf-8').read()
    s = re.sub(r'<nav class="city-nav" aria-label="Place">.*?</nav>', tabs(current), s, count=1, flags=re.S)
    assert 'aria-current="page" id="placeTab"' in s
    open(dst, 'w', encoding='utf-8', newline='\n').write(s)

patch(sys.argv[1], '斬龍山', 'index.html')
patch(sys.argv[1], '斬龍山', 'pocket-city-zhanlongshan.html')   # the old address keeps working
patch(sys.argv[2], '好室連連', 'pocket-city-haoshi.html')
print('tabs added')
