const examples = {
  construction: {
    index: "DIRECTION 01 / 04", brand: "NORTHLINE", suffix: "CONSTRUCTION CO.", location: "NYC & TRI-STATE", stamp: "NORTHLINE / 01", kicker: "BUILT ON GOOD GROUND", headline: "Built for the<br><em>work ahead.</em>", body: "Thoughtful planning, skilled hands, and the kind of follow-through that lasts.", services: ["GENERAL CONTRACTING", "PROJECT MANAGEMENT", "PRECONSTRUCTION"], action: "Request a project conversation", image: "https://files.manuscdn.com/search-media/310519664133167828/dacgbZecjY4NiBSoWEpBDD/4CkT42kbFVRHfu3TjZr8wY.jpg", alt: "Concrete building rising at an active construction site"
  },
  beauty: {
    index: "DIRECTION 02 / 04", brand: "STUDIO MIRA", suffix: "BEAUTY & CARE", location: "BROOKLYN, NY", stamp: "STUDIO MIRA / 02", kicker: "A MOMENT, JUST FOR YOU", headline: "Your time.<br><em>Your kind of glow.</em>", body: "Considered color, gentle care, and an easy appointment from the moment you arrive.", services: ["CUT & STYLE", "COLOR", "CARE RITUALS"], action: "Book your appointment", image: "https://files.manuscdn.com/search-media/310519664133167828/dacgbZecjY4NiBSoWEpBDD/Rk5eWr9qt8Ld8VqqLGYTna.jpg", alt: "Calm, light-filled hair salon interior"
  },
  plumbing: {
    index: "DIRECTION 03 / 04", brand: "CLEARFLOW", suffix: "PLUMBING CO.", location: "NORTH BROOKLYN", stamp: "CLEARFLOW / 03", kicker: "ON TIME. ON IT.", headline: "When it leaks,<br><em>we’re on it.</em>", body: "Reliable plumbing repairs and upgrades, explained clearly and finished with care.", services: ["LEAK REPAIR", "DRAIN SERVICE", "FIXTURE INSTALL"], action: "Request a service visit", image: "https://files.manuscdn.com/search-media/310519664133167828/dacgbZecjY4NiBSoWEpBDD/ixEXiZ3knuBLYqs5n25NiQ.jpg", alt: "Plumber repairing a pipe beneath a kitchen sink"
  },
  roofing: {
    index: "DIRECTION 04 / 04", brand: "RIDGELINE", suffix: "ROOFING & EXTERIORS", location: "HUDSON VALLEY, NY", stamp: "RIDGELINE / 04", kicker: "READY FOR WHAT’S NEXT", headline: "A roof built<br><em>to weather more.</em>", body: "Straight answers, careful installation, and roofs made to protect what matters below.", services: ["ROOF REPLACEMENT", "REPAIRS", "INSPECTIONS"], action: "Request a roof inspection", image: "https://files.manuscdn.com/search-media/310519664133167828/dacgbZecjY4NiBSoWEpBDD/9Tk3DpaRPoKfV7HsZUa63W.jpg", alt: "Roofing professional installing shingles on a home"
  }
};

const preview = document.querySelector("#site-preview");
const buttons = [...document.querySelectorAll(".template-card")];

function selectExample(key) {
  const example = examples[key];
  if (!example || !preview) return;
  preview.dataset.theme = key;
  document.querySelector("#preview-index").textContent = example.index;
  document.querySelector("#preview-brand").innerHTML = `${example.brand} <i>${example.suffix}</i>`;
  document.querySelector("#preview-location").textContent = example.location;
  document.querySelector("#preview-stamp").textContent = example.stamp;
  document.querySelector("#preview-kicker").textContent = example.kicker;
  document.querySelector("#preview-headline").innerHTML = example.headline;
  document.querySelector("#preview-body").textContent = example.body;
  document.querySelector("#preview-image").src = example.image;
  document.querySelector("#preview-image").alt = example.alt;
  document.querySelector("#preview-services").innerHTML = example.services.map((service) => `<span>${service}</span>`).join("");
  document.querySelector("#preview-action").childNodes[0].textContent = `${example.action} `;
  buttons.forEach((button) => {
    const selected = button.dataset.template === key;
    button.classList.toggle("is-active", selected);
    button.setAttribute("aria-pressed", String(selected));
  });
}

buttons.forEach((button) => button.addEventListener("click", () => selectExample(button.dataset.template)));
