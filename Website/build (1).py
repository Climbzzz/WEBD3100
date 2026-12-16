<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width,initial-scale=1" />
    <title>About Us | Jamals Pizza</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link
      href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&family=Roboto+Mono&display=swap"
      rel="stylesheet"
    />
    <link rel="stylesheet" href="styles.css" />
  </head>
  <body>
    <header>
      <div class="topbar">
        <div class="wrap">
          <span>Restaurant address</span><span>Restaurant phone number</span
          ><span>Opening hours</span>
        </div>
      </div>
      <div class="nav">
        <div class="wrap">
          <a class="logo" href="index.html">Jamals Pizza</a>
          <button class="menu-btn" aria-expanded="false" aria-controls="nav-list">Menu</button>
          <ul id="nav-list">
            <li><a href="index.html">Home</a></li>
            <li><a href="menu.html">Menu</a></li>
            <li><a href="lebanese-menu.html">Lebanese Menu</a></li>
            <li><a href="pizza-deals.html">Pizza Deals</a></li>
            <li><a href="about.html">About Us</a></li>
            <li><a href="reviews.html">Reviews</a></li>
            <li><a href="location.html">Location/Hours</a></li>
            <li><a class="btn btn-call" href="tel:+10000000000">Call To Order</a></li>
          </ul>
        </div>
      </div>
    </header>
    <main>
      <section class="hero">
        <div class="wrap">
          <div>
            <p class="mono kicker">About us</p>
            <h1>More than pizza</h1>
            <p>Pizza, Lebanese favorites, and more for everyone at your table.</p>
            <a class="btn btn-primary" href="tel:+10000000000">Call To Order</a>
          </div>
          <div class="photo" style="background-image: url(images/dough.jpg)">
            Photo: images/dough.jpg
          </div>
        </div>
      </section>
      <section class="block">
        <div class="wrap">
          <p class="mono kicker">Our menu</p>
          <h2>Something for the whole table</h2>
          <p class="lead">
            Start with a pizza to share, explore Lebanese favorites, or find something else on the
            menu.
          </p>
          <div class="grid">
            <a class="card" href="menu.html"
              ><div class="photo" style="background-image: url(images/pizza.jpg)"></div>
              <div class="body">
                <h3>Pizza</h3>
                <p>Classic and gourmet pizzas.</p>
              </div></a
            ><a class="card" href="menu.html"
              ><div class="photo" style="background-image: url(images/donair.jpg)"></div>
              <div class="body">
                <h3>Donairs</h3>
                <p>See the donair menu.</p>
              </div></a
            ><a class="card" href="lebanese-menu.html"
              ><div class="photo" style="background-image: url(images/lebanese.jpg)"></div>
              <div class="body">
                <h3>Lebanese Menu</h3>
                <p>Explore the Lebanese menu.</p>
              </div></a
            >
          </div>
        </div>
      </section>
    </main>
    <footer>
      <div class="wrap">
        <nav aria-label="Footer">
          <a href="about.html">About Us</a><a href="reviews.html">Reviews</a
          ><a href="location.html">Location/Hours</a><a href="lebanese-menu.html">Lebanese Menu</a>
        </nav>
        <a class="btn btn-call" href="tel:+10000000000">Call To Order</a>
      </div>
    </footer>
    <script src="script.js"></script>
  </body>
</html>
