// The fifth design: butter yellow and green, leaf S logo, shopping home page.
// assets/index-*.js imports this file. See brand/README.md.
import { mark, name, word } from "./identity.js";

export { name };

// Earlier names for this design. Links that use them open it under the current name.
export const oldNames = ["Taylo", "Kambara"];

export const logo = {
  word,
  mark,
  bg: "#ffeb8b",
  ink: "#213b29",
};

// Text for the Identity page, the 3D page and the gallery.
export const story = {
  title: "What goes with this?",
  say: "sah · LAH · ooz",
  motion: "Turn",
  hardware: "Enamel clasp",
  promise: "Many small finds. One look.",
  idea: "Many small finds. One look.",
  origin: `${name} is a stand-in name while the team decides. It starts from salaula, the name Zambians use for secondhand clothes, and ends on a Z. The marketplace is for new pieces too.`,
  story:
    "The trousers came from a Woodlands shop. The shirt belonged to your brother. The bag is the one thing you bought today. Each piece came from somewhere different, and together they are your look.",
  symbol: "Three leaves make an S",
  form: "Three leaves stack into an S, one for each piece of a look. This is a stand-in while the team chooses between three drawings. Use it in one colour, on a plain background.",
  studies: [
    "M9 32.5Q9 7 41 7H91Q91 32.5 59 32.5Z",
    "M9 32.5Q9 7 41 7H91Q91 32.5 59 32.5ZM9 37.5H59Q91 37.5 91 62.5H41Q9 62.5 9 37.5Z",
  ],
  palette: [
    ["Butter yellow", "The main colour. Use it for large areas and behind the logo."],
    ["Leaf green", "For text, buttons and the logo. It stays easy to read on yellow."],
    ["Canvas", "A pale ground that lets the clothes show their own colours.", "#FFFDF4"],
  ],
  type: "Manrope throughout, with rounded bowls and heavy weights for the name, headlines and prices.",
  scene:
    "Warm yellow light, olive cotton and brown leather. Show the pockets and the stitching. Put the price beside the piece.",
  voice: "What goes with this?",
  rule: "Ask the question someone faces at the mirror. Then say what it costs and which shop has it.",
};

// Pieces marked on the main photo: [item number, position on the page].
const pins = [
  [4, "jacket"],
  [17, "trousers"],
  [7, "bag"],
];

const underline =
  '<svg aria-hidden="true" viewBox="0 0 280 20"><path d="M4 13Q140 1 276 11" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>';

// The home page. The argument holds the site's own helpers and demo listings.
export function home({ button, icon, photo, price, items, prices, cards, finds, categories, line, shops }) {
  const filters = ["All", "Under K250", ...categories]
    .map((label, i) => `<button data-a="dig${i}" aria-pressed="${i === 0}">${label}</button>`)
    .join("");
  return `<div class="finds">
  <section class="finds-hero">
    <div class="finds-pitch">
      <small>Lusaka, Zambia &nbsp; / &nbsp; Independent stores</small>
      <h1>What goes with <span>this?${underline}</span></h1>
      <div class="finds-actions">${button("market", `Shop all finds ${icon("arrow-up-right")}`)}${button("line", `Mix a look ${icon("refresh-cw")}`)}</div>
    </div>
    <div class="finds-photo">
      <div class="finds-arch"><img fetchpriority="high" src="./4.webp" alt="Model in an olive utility jacket and wide cargo trousers, holding a brown leather bag"></div>
      ${pins.map(([id, place]) => `<div class="pin-${place}">${button(`detail${id}`, `<i>+</i><span>${price(prices[id])}</span>`, `${items[id]} · ${price(prices[id])}`)}</div>`).join("")}
    </div>
  </section>
  <section class="finds-rail">
    <div class="finds-heading"><h2>Have a dig</h2><div class="dig-filters">${filters}</div></div>
    <div class="found boutique">${cards(finds.slice(0, 8))}</div>
    ${button("market", `Browse all ${finds.length} pieces ${icon("arrow-right")}`)}
  </section>
  <section class="bale finds-line" tabindex="-1">
    <svg aria-hidden="true" width="0" height="0" style="position:absolute"><filter id="linen" color-interpolation-filters="sRGB"><feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 -4 -4 -4 11.65 0"/></filter></svg>
    <small>Mix and match</small><h2>On the line</h2>
    <div class="bale-set" aria-live="polite">${line}</div>
  </section>
  <section class="finds-shops"><h2>Shop around Lusaka</h2>
    <div>${shops.map(({ area, title, item }, i) => button(`visit${i}`, `<span>${area}${icon("arrow-up-right")}</span><b>${title}</b>${photo(item)}`)).join("")}</div>
  </section>
  <footer><span>Demo listings and prices · Lusaka, Zambia</span><a href="#${name}/Identity">About the look ↗</a><a href="#${name}/3D">The logo in 3D ↗</a></footer>
</div>`;
}
