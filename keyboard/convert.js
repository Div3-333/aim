// Keys to Roman Aim. Text that is Roman already stays as it is.
function toRoman(s) {
  return s.normalize("NFC").replace(/[\u2018\u2019]/g, "'")
    .replace(/a([iu])([\^_`])/g, "a$2$1")                  // the pitch of ai and au stands on the a
    .replace(/[A-Za-z]'|[A-Z]|[xf^_`]/g, k => KEYS[k] ?? (KEYS[k[0]] ?? k[0]) + k.slice(1))
    .normalize("NFC");
}
