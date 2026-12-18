(() => {
  // Material saves the palette by position. Inserting Auto before Light and
  // Dark shifts both old positions by one. The media query identifies old data.
  let language;
  try {
    const palette = __md_get("__palette");
    if ((palette?.index === 0 && palette.color?.media === "(prefers-color-scheme: light)") ||
        (palette?.index === 1 && palette.color?.media === "(prefers-color-scheme: dark)")) {
      __md_set("__palette", { ...palette, index: palette.index + 1 });
    }
    language = __md_get("language");
  } catch {
    // Browser storage may be unavailable.
  }

  // Only a choice in the language menu should change the preferred language.
  document.addEventListener("click", event => {
    const link = event.target.closest("a.md-select__link[hreflang]");
    if (link) {
      try {
        __md_set("language", link.hreflang);
      } catch {
        // The link still works without storage.
      }
    }
  });

  // Leave localized URLs and direct links to English chapters untouched.
  const url = new URL(location.href);
  const root = __md_scope.pathname;
  if (url.pathname !== root && url.pathname !== root + "index.html") return;

  const supported = new Set(Array.from(
    document.querySelectorAll('link[rel="alternate"][hreflang]'),
    link => link.hreflang
  ));

  function matchLanguage(tag) {
    let locale;
    try {
      locale = new Intl.Locale(tag);
    } catch {
      return;
    }
    if (supported.has(locale.baseName)) return locale.baseName;
    switch (locale.language) {
      case "zh": return "zh-" + locale.maximize().script;
      case "sr": return "sr-Latn-RS";
      case "no": return "nb";
      default: return locale.language;
    }
  }

  const requested = url.searchParams.get("lang");
  const preferred = navigator.languages?.length ? navigator.languages : [navigator.language];
  const target = [requested, language, ...preferred.map(matchLanguage)]
    .find(locale => supported.has(locale));
  if (target && target !== "en") {
    url.pathname = root + target + "/";
    location.replace(url);
  }
})();
