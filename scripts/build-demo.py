#!/usr/bin/env python3
"""Builds the static showcase pages in demo/ from demo/index.html.

The home page is the source for the shared header, footer and offer popup;
every other page is that shell with its own <main>. Run from the repo root:

    python3 scripts/build-demo.py
"""
import re
from pathlib import Path

DEMO = Path(__file__).resolve().parent.parent / "demo"
A = "../assets/"

PRODUCTS = [
    # image, title, vendor, price, compare, badges
    ("demo-product-1.jpg", "Sienna Wrap Dress", "Maison Sol", 48, 69, ["-30%"]),
    ("demo-product-2.jpg", "Cloud Cable Knit", "Nord & Fable", 54, None, ["new"]),
    ("demo-product-3.jpg", "Weekend Denim Jacket", "Blue Harbor", 63, 79, ["-20%", "hot"]),
    ("demo-product-4.jpg", "Rosé Two-Piece Suit", "Atelier Rue", 74, 148, ["-50%"]),
    ("demo-product-5.jpg", "Sage Satin Slip Skirt", "Maison Sol", 39, None, []),
    ("demo-product-6.jpg", "Riviera Linen Set", "Nord & Fable", 66, 88, ["-25%"]),
    ("demo-product-7.jpg", "Nightfall Biker Jacket", "Atelier Rue", 119, None, ["hot"]),
    ("demo-product-8.jpg", "Marigold Puff Blouse", "Blue Harbor", 34, 40, ["-15%", "new"]),
    ("demo-cat-coats.jpg", "Classic Trench Coat", "Atelier Rue", 96, 120, ["-20%"]),
    ("demo-cat-jeans.jpg", "Everyday Denim Shirt", "Blue Harbor", 42, None, ["new"]),
    ("demo-cat-jumpsuits.jpg", "Checked Belted Blazer", "Nord & Fable", 84, 105, ["-20%"]),
    ("demo-cat-playsuits.jpg", "Navy Blazer", "Maison Sol", 72, 120, ["-40%", "hot"]),
]


def esc(text):
    return text.replace("&", "&amp;")


def card(p):
    image, title, vendor, price, compare, badges = p
    tags = ""
    for b in badges:
        kind = "sale" if b.startswith("-") else b
        label = b if b.startswith("-") else b.capitalize()
        tags += f'<span class="badge badge--{kind}">{label}</span>'
    if tags:
        tags = f'<span class="badges">{tags}</span>'
    sale = ' price--sale' if compare else ''
    was = f' <s>${compare:.2f}</s>' if compare else ''
    return f'''        <article class="card" data-reveal data-price="{price}" data-title="{esc(title)}">
          <div class="card__top"><a class="card__media" href="product.html">{tags}<img src="{A}{image}" alt="{esc(title)}" loading="lazy" width="1050" height="1400"></a><div class="card__actions"><button class="card__add" data-add data-name="{esc(title)}">Add to bag</button></div></div>
          <div class="card__body"><p class="card__vendor">{esc(vendor)}</p><h3 class="card__title"><a href="product.html">{esc(title)}</a></h3><p class="price{sale}">${price:.2f}{was}</p></div>
        </article>
'''


def head(title, crumb):
    return f'''  <div class="page-head">
    <div class="wrap">
      <h1>{title}</h1>
      <p class="crumbs"><a href="index.html">Home</a> / {crumb}</p>
    </div>
  </div>
'''


STARS = '<span class="stars">' + '<svg><use href="#i-star"/></svg>' * 5 + '</span>'
FEATURES = '''  <section class="section section--tight">
    <div class="wrap features" data-reveal-group>
      <div class="feature" data-reveal><span class="feature__icon" style="--tint:var(--peach)"><svg><use href="#i-truck"/></svg></span><div><div class="feature__title">Free Delivery</div><div class="feature__text">On order above $25</div></div></div>
      <div class="feature" data-reveal><span class="feature__icon" style="--tint:var(--pink)"><svg><use href="#i-return"/></svg></span><div><div class="feature__title">Easy Returns</div><div class="feature__text">7 Day free returns</div></div></div>
      <div class="feature" data-reveal><span class="feature__icon" style="--tint:var(--peach)"><svg><use href="#i-medal"/></svg></span><div><div class="feature__title">High Quality</div><div class="feature__text">Premium quality products</div></div></div>
      <div class="feature" data-reveal><span class="feature__icon" style="--tint:var(--blue)"><svg><use href="#i-thumb"/></svg></span><div><div class="feature__title">Security Guarantee</div><div class="feature__text">100% Secured shopping experience</div></div></div>
    </div>
  </section>
'''

PAGES = {}

PAGES["collection.html"] = ("Shop All", "shop", head("Shop All", "Shop") + '''  <section class="section section--tight">
    <div class="wrap">
      <div class="toolbar">
        <span>12 products</span>
        <label><span class="visually-hidden">Sort by</span>
          <select id="SortBy">
            <option value="featured">Featured</option>
            <option value="price-asc">Price, low to high</option>
            <option value="price-desc">Price, high to low</option>
            <option value="title">Alphabetically, A–Z</option>
          </select>
        </label>
      </div>
      <div class="grid-products" id="ProductGrid" data-reveal-group>
''' + "".join(card(p) for p in PRODUCTS) + '''      </div>
      <nav class="pagination" aria-label="Pagination"><span class="current">1</span><a href="collection.html">2</a><a href="collection.html">3</a></nav>
    </div>
  </section>
  <script>
    (function () {
      var grid = document.getElementById('ProductGrid');
      var cards = Array.prototype.slice.call(grid.children);
      document.getElementById('SortBy').addEventListener('change', function () {
        var v = this.value, list = cards.slice();
        if (v === 'price-asc') list.sort(function (a, b) { return a.dataset.price - b.dataset.price; });
        if (v === 'price-desc') list.sort(function (a, b) { return b.dataset.price - a.dataset.price; });
        if (v === 'title') list.sort(function (a, b) { return a.dataset.title.localeCompare(b.dataset.title); });
        list.forEach(function (c) { grid.appendChild(c); });
      });
    })();
  </script>
''')

PAGES["product.html"] = ("Sienna Wrap Dress", "product", '''  <section class="section section--tight">
    <div class="wrap">
      <p class="crumbs" style="margin-bottom:18px"><a href="index.html">Home</a> / <a href="collection.html">Shop</a> / Sienna Wrap Dress</p>
      <div class="product">
        <div class="product__gallery">
          <div class="product__main">
            <span class="badges"><span class="badge badge--sale">-30%</span></span>
            <img src="''' + A + '''demo-product-1.jpg" alt="Sienna Wrap Dress in terracotta" width="1050" height="1400" fetchpriority="high">
          </div>
        </div>
        <div class="product__info">
          <p class="card__vendor">Maison Sol</p>
          <h1 class="product__title">Sienna Wrap Dress</h1>
          <div class="rating">''' + STARS + ''' <span>Sample rating — connect your reviews app</span></div>
          <div class="product__price price price--sale">$48.00 <s>$69.00</s><span class="badge badge--sale">Save 30%</span></div>
          <form onsubmit="event.preventDefault()">
            <fieldset class="option" style="border:0;padding:0;margin:0 0 16px">
              <legend>Size</legend>
              <div class="chips">
                <input type="radio" name="size" id="size-xs" value="XS"><label for="size-xs">XS</label>
                <input type="radio" name="size" id="size-s" value="S" checked><label for="size-s">S</label>
                <input type="radio" name="size" id="size-m" value="M"><label for="size-m">M</label>
                <input type="radio" name="size" id="size-l" value="L"><label for="size-l">L</label>
                <input type="radio" name="size" id="size-xl" value="XL"><label for="size-xl">XL</label>
              </div>
            </fieldset>
            <fieldset class="option" style="border:0;padding:0;margin:0">
              <legend>Colour</legend>
              <div class="chips">
                <input type="radio" name="colour" id="col-1" value="Terracotta" checked><label for="col-1">Terracotta</label>
                <input type="radio" name="colour" id="col-2" value="Sage"><label for="col-2">Sage</label>
                <input type="radio" name="colour" id="col-3" value="Ink"><label for="col-3">Ink</label>
              </div>
            </fieldset>
            <div class="buy-row">
              <div class="qty option" style="margin:0"><label class="visually-hidden" for="qty">Quantity</label><input id="qty" type="number" value="1" min="1"></div>
              <button class="btn btn--full" type="button" data-add data-name="Sienna Wrap Dress">Add to bag</button>
            </div>
            <a class="btn btn--ghost btn--full" href="cart.html">Buy it now</a>
          </form>
          <ul class="perks">
            <li><svg><use href="#i-check"/></svg>Free delivery on orders above $25</li>
            <li><svg><use href="#i-check"/></svg>Easy 7-day returns</li>
            <li><svg><use href="#i-check"/></svg>Secure checkout</li>
          </ul>
          <div class="product__desc rte" style="margin-left:0">
            <p>A fluid wrap dress in washed terracotta, cut with flutter sleeves and an asymmetric hem that moves when you do. The tie waist adjusts for an easy fit.</p>
            <ul><li>Lightweight woven fabric, fully lined</li><li>Adjustable wrap front with inner tie</li><li>Model is 5'9" and wears size S</li><li>Machine wash cold, hang to dry</li></ul>
          </div>
        </div>
      </div>
    </div>
  </section>
  <section class="section" style="padding-top:0">
    <div class="wrap">
      <div class="heading"><p class="heading__eyebrow">You may also like</p><h2 class="heading__title">More To Love</h2></div>
      <div class="grid-products" data-reveal-group>
''' + "".join(card(p) for p in (PRODUCTS[5], PRODUCTS[4], PRODUCTS[3], PRODUCTS[7])) + '''      </div>
    </div>
  </section>
''')

PAGES["cart.html"] = ("Your Bag", "cart", head("Your Bag", "Bag") + '''  <section class="section section--tight">
    <div class="wrap">
      <table class="cart-table">
        <thead><tr><th>Product</th><th>Price</th><th>Quantity</th><th style="text-align:right">Total</th></tr></thead>
        <tbody id="CartRows">
          <tr data-price="48">
            <td><div class="cart-item"><img src="''' + A + '''demo-product-1.jpg" alt="" width="84" height="112"><div><a class="card__title" href="product.html">Sienna Wrap Dress</a><div class="crumbs">S / Terracotta</div><button class="offer__skip" type="button" data-remove>Remove</button></div></div></td>
            <td>$48.00</td>
            <td><label class="visually-hidden" for="q1">Quantity</label><input id="q1" type="number" value="1" min="1"></td>
            <td style="text-align:right" class="price" data-line>$48.00</td>
          </tr>
          <tr data-price="66">
            <td><div class="cart-item"><img src="''' + A + '''demo-product-6.jpg" alt="" width="84" height="112"><div><a class="card__title" href="product.html">Riviera Linen Set</a><div class="crumbs">M / White</div><button class="offer__skip" type="button" data-remove>Remove</button></div></div></td>
            <td>$66.00</td>
            <td><label class="visually-hidden" for="q2">Quantity</label><input id="q2" type="number" value="1" min="1"></td>
            <td style="text-align:right" class="price" data-line>$66.00</td>
          </tr>
        </tbody>
      </table>
      <div class="cart-foot">
        <div class="cart-foot__box">
          <form class="coupon" id="Coupon">
            <label class="visually-hidden" for="code">Discount code</label>
            <input id="code" type="text" placeholder="Discount code" autocomplete="off">
            <button class="btn btn--ghost" type="submit">Apply</button>
          </form>
          <div class="totals" style="width:100%;margin-top:0">
            <div><span>Subtotal</span><span id="Subtotal">$114.00</span></div>
            <div id="DiscountRow" hidden><span>Discount (VELORA20)</span><span id="Discount">-$0.00</span></div>
            <div><span>Total</span><span id="Total">$114.00</span></div>
          </div>
          <p class="crumbs" style="margin:10px 0 16px">Taxes and shipping are calculated at checkout.</p>
          <button class="btn btn--full" type="button" id="Checkout">Check out</button>
          <p style="text-align:center;margin-top:12px"><a class="offer__skip" href="collection.html">Continue shopping</a></p>
        </div>
      </div>
    </div>
  </section>
  <script>
    (function () {
      var off = 0;
      var money = function (n) { return '$' + n.toFixed(2); };
      function update() {
        var sub = 0, count = 0;
        document.querySelectorAll('#CartRows tr').forEach(function (row) {
          var q = Math.max(1, parseInt(row.querySelector('input').value, 10) || 1);
          var line = q * Number(row.dataset.price);
          row.querySelector('[data-line]').textContent = money(line);
          sub += line; count += q;
        });
        document.getElementById('Subtotal').textContent = money(sub);
        document.getElementById('DiscountRow').hidden = !off;
        document.getElementById('Discount').textContent = '-' + money(sub * off);
        document.getElementById('Total').textContent = money(sub * (1 - off));
        document.querySelectorAll('[data-cart-count]').forEach(function (el) { el.textContent = count; });
      }
      document.getElementById('CartRows').addEventListener('input', update);
      document.getElementById('CartRows').addEventListener('click', function (e) {
        if (e.target.matches('[data-remove]')) { e.target.closest('tr').remove(); update(); }
      });
      document.getElementById('Coupon').addEventListener('submit', function (e) {
        e.preventDefault();
        var input = document.getElementById('code');
        off = input.value.trim().toUpperCase() === 'VELORA20' ? 0.2 : 0;
        input.setAttribute('aria-invalid', off ? 'false' : 'true');
        input.placeholder = off ? 'Discount code' : 'Try VELORA20';
        if (!off) input.value = '';
        update();
      });
      document.getElementById('Checkout').addEventListener('click', function () {
        this.textContent = 'Checkout opens on the live store';
      });
      update();
    })();
  </script>
''')

PAGES["about.html"] = ("About Us", "pages", head("About Us", "About") + '''  <section class="section">
    <div class="wrap split" data-reveal-group>
      <div class="split__media" data-reveal><img src="''' + A + '''demo-banner-summer.jpg" alt="Model in a camel coat and green beret" loading="lazy" width="1200" height="1200"></div>
      <div data-reveal>
        <p class="promo__script" style="color:var(--sale)">Our story</p>
        <h2 class="split__title">Clothes made to be worn, not saved for best</h2>
        <div class="split__text"><p>Velora started with a simple brief: pieces you reach for on a Tuesday morning and still feel good in on a Friday night. Easy tailoring, honest fabrics and colours that work together.</p><p>Every collection is small on purpose, so each piece gets the fitting and finishing it deserves.</p></div>
        <a class="btn" href="collection.html">Shop the collection</a>
      </div>
    </div>
  </section>
  <section class="section" style="padding-top:0">
    <div class="wrap split split--flip" data-reveal-group>
      <div class="split__media" data-reveal><img src="''' + A + '''demo-banner-tall.jpg" alt="Model in a white blouse and blush trousers" loading="lazy" width="1200" height="2133"></div>
      <div data-reveal>
        <p class="promo__script" style="color:var(--sale)">How we work</p>
        <h2 class="split__title">Fewer pieces, made properly</h2>
        <div class="split__text"><p>We fit every style on real bodies across the size range before it goes into production, and we keep the same makers season after season.</p><p>If something isn't right, send it back within seven days — returns are free.</p></div>
      </div>
    </div>
  </section>
''' + FEATURES)

PAGES["contact.html"] = ("Contact Us", "pages", head("Contact Us", "Contact") + '''  <section class="section section--tight">
    <div class="wrap contact">
      <div class="contact__card">
        <h2>Get in touch</h2>
        <p style="margin-bottom:14px">Questions about sizing, an order or a return? Send a note and we'll reply within one working day.</p>
        <div class="contact__item"><b>Email</b><span>hello@yourstore.com</span></div>
        <div class="contact__item"><b>Hours</b><span>Monday to Friday, 9am – 6pm</span></div>
        <div class="contact__item"><b>Returns</b><span>Free within 7 days of delivery</span></div>
      </div>
      <form class="form" id="ContactForm">
        <div class="note" role="status" hidden>Thanks — your message is on its way. We'll reply soon.</div>
        <div class="form__row">
          <div><label for="c-name">Name</label><input id="c-name" type="text" autocomplete="name"></div>
          <div><label for="c-email">Email address</label><input id="c-email" type="email" autocomplete="email" required></div>
        </div>
        <div><label for="c-phone">Phone</label><input id="c-phone" type="tel" autocomplete="tel"></div>
        <div><label for="c-body">Message</label><textarea id="c-body" required></textarea></div>
        <div><button class="btn" type="submit">Send message</button></div>
      </form>
    </div>
  </section>
  <script>
    document.getElementById('ContactForm').addEventListener('submit', function (e) {
      e.preventDefault(); this.querySelector('.note').hidden = false; this.reset();
    });
  </script>
''')

PAGES["login.html"] = ("Sign In", "account", '''  <section class="section">
    <div class="wrap auth">
      <div id="recover">
        <h2>Reset your password</h2>
        <p class="auth__lead">Enter your email and we'll send you a reset link.</p>
        <form class="form" onsubmit="event.preventDefault();this.querySelector('.note').hidden=false">
          <div class="note" role="status" hidden>We've sent you an email with a link to reset your password.</div>
          <div><label for="r-email">Email address</label><input id="r-email" type="email" autocomplete="email" required></div>
          <button class="btn btn--full" type="submit">Send reset link</button>
          <div class="form__links"><a href="#login">Back to sign in</a></div>
        </form>
      </div>
      <div id="login">
        <h1>Sign in</h1>
        <p class="auth__lead">Welcome back. Sign in to see your orders and saved addresses.</p>
        <form class="form" onsubmit="event.preventDefault();this.querySelector('.note').hidden=false">
          <div class="note" role="status" hidden>This is a preview — accounts work on the live store.</div>
          <div><label for="l-email">Email address</label><input id="l-email" type="email" autocomplete="email" required></div>
          <div><label for="l-pass">Password</label><input id="l-pass" type="password" autocomplete="current-password" required></div>
          <button class="btn btn--full" type="submit">Sign in</button>
          <div class="form__links"><a href="#recover">Forgot your password?</a><a href="login.html">Create account</a></div>
        </form>
      </div>
    </div>
  </section>
''')

PAGES["404.html"] = ("Page Not Found", "none", '''  <section class="section">
    <div class="wrap empty">
      <div class="slide__big" style="font-size:clamp(80px,14vw,160px)">404</div>
      <h1 style="margin:10px 0 16px">We can't find that page</h1>
      <a class="btn" href="index.html">Continue shopping</a>
    </div>
  </section>
''')

NAV = [("home", "index.html", "Home", ""), ("shop", "collection.html", "Shop", '<span class="nav__badge">Sale</span>'),
       ("product", "product.html", "Products", ""), ("offers", "index.html#offers", "Offers", ""), ("pages", "about.html", "Pages", "")]


def nav(active):
    out = '    <nav class="nav" aria-label="Main">\n'
    for key, href, label, badge in NAV:
        cls = "nav__link is-active" if key == active else "nav__link"
        out += f'      <a class="{cls}" href="{href}">{badge}{label} <svg><use href="#i-caret"/></svg></a>\n'
    return out + "    </nav>"


def shell(src):
    """Point the shared header, drawer and footer at the real pages."""
    src = re.sub(r'    <nav class="nav".*?</nav>', lambda m: nav("home"), src, flags=re.S)
    src = re.sub(r'(<div class="drawer__top">.*?</div>\n).*?(\n  </div>\n</div>)',
                 lambda m: m.group(1) + "\n".join(
                     f'    <a href="{h}">{l}</a>' for h, l in
                     [("index.html", "Home"), ("collection.html", "Shop"), ("product.html", "Products"), ("index.html#offers", "Offers"),
                      ("about.html", "About"), ("contact.html", "Contact"), ("login.html", "Sign in"), ("cart.html", "Bag")]) + m.group(2),
                 src, flags=re.S)
    for label, href in [("Search", "collection.html"), ("Account", "login.html"), ("Bag", "cart.html")]:
        src = re.sub(rf'<a class="tool" href="[^"]*" aria-label="{label}">', f'<a class="tool" href="{href}" aria-label="{label}">', src)
    src = re.sub(r'<a class="logo" href="[^"]*">', '<a class="logo" href="index.html">', src)
    footer = '''      <div><h4>Shop</h4><ul><li><a href="collection.html">New arrivals</a></li><li><a href="collection.html">Dresses</a></li><li><a href="collection.html">Coats &amp; jackets</a></li><li><a href="index.html#offers">Sale</a></li></ul></div>
      <div><h4>Help</h4><ul><li><a href="contact.html">Contact us</a></li><li><a href="contact.html">Shipping</a></li><li><a href="contact.html">Returns</a></li><li><a href="login.html">My account</a></li></ul></div>
      <div><h4>Company</h4><ul><li><a href="about.html">Our story</a></li><li><a href="about.html">How we work</a></li><li><a href="cart.html">Your bag</a></li><li><a href="404.html">404 page</a></li></ul></div>'''
    src = re.sub(r'      <div><h4>Shop</h4>.*?<div><h4>Company</h4>.*?</div>', lambda m: footer, src, flags=re.S)
    # home page content links
    src = re.sub(r'(<a class="(?:tile-link|cat|promo[^"]*|btn)" href=")#collection"', r'\1collection.html"', src)
    src = src.replace('<a class="card__media" href="#">', '<a class="card__media" href="product.html">')
    src = src.replace('<h3 class="card__title"><a href="#">', '<h3 class="card__title"><a href="product.html">')
    src = src.replace('<a href="#collection">Shop now</a>', '<a href="collection.html">Shop now</a>')
    return src


def main():
    index = DEMO / "index.html"
    home = shell(index.read_text())
    index.write_text(home)

    top, rest = home.split("<main>", 1)
    bottom = rest.split("</main>", 1)[1]
    for name, (title, active, body) in PAGES.items():
        page_top = re.sub(r"<title>.*?</title>", f"<title>{title} — Velora theme demo</title>", top)
        page_top = re.sub(r'    <nav class="nav".*?</nav>', lambda m: nav(active), page_top, flags=re.S)
        page_bottom = bottom
        if name == "cart.html":  # the theme hides the offer popup on the cart page too
            page_bottom = re.sub(r"<!-- Offer popup -->.*?(?=<script src)", "", page_bottom, flags=re.S)
        (DEMO / name).write_text(page_top + "<main>\n" + body + "</main>" + page_bottom)
        print("built", name)


if __name__ == "__main__":
    main()
