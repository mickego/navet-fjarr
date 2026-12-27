// Navet Fjärr remote card. Generated texts first, then the card.
const NF_LANGS = ["sv", "en", "de", "nb", "da", "fi"];
const NF_NAMES = {"up": ["Upp", "Up", "Hoch", "Opp", "Op", "Ylös"], "down": ["Ner", "Down", "Runter", "Ned", "Ned", "Alas"], "left": ["Vänster", "Left", "Links", "Venstre", "Venstre", "Vasen"], "right": ["Höger", "Right", "Rechts", "Høyre", "Højre", "Oikea"], "ok": ["OK", "OK", "OK", "OK", "OK", "OK"], "back": ["Bakåt", "Back", "Zurück", "Tilbake", "Tilbage", "Takaisin"], "home": ["Hem", "Home", "Start", "Hjem", "Hjem", "Koti"], "volume_up": ["Volym +", "Volume +", "Lauter", "Volum +", "Lydstyrke +", "Äänenvoimakkuus +"], "volume_down": ["Volym −", "Volume −", "Leiser", "Volum −", "Lydstyrke −", "Äänenvoimakkuus −"], "mute": ["Tyst", "Mute", "Stumm", "Demp", "Lydløs", "Mykistys"], "youtube": ["YouTube", "YouTube", "YouTube", "YouTube", "YouTube", "YouTube"], "netflix": ["Netflix", "Netflix", "Netflix", "Netflix", "Netflix", "Netflix"], "input": ["Ingång", "Input", "Eingang", "Inngang", "Indgang", "Tulo"], "power": ["Av/på", "Power", "Ein/Aus", "Av/på", "Tænd/sluk", "Virta"], "assistant": ["Assistent", "Assistant", "Assistent", "Assistent", "Assistent", "Avustaja"], "channel_up": ["Kanal +", "Channel +", "Kanal +", "Kanal +", "Kanal +", "Kanava +"], "channel_down": ["Kanal −", "Channel −", "Kanal −", "Kanal −", "Kanal −", "Kanava −"], "red": ["Röd", "Red", "Rot", "Rød", "Rød", "Punainen"], "green": ["Grön", "Green", "Grün", "Grønn", "Grøn", "Vihreä"], "yellow": ["Gul", "Yellow", "Gelb", "Gul", "Gul", "Keltainen"], "blue": ["Blå", "Blue", "Blau", "Blå", "Blå", "Sininen"], "play_pause": ["Spela/pausa", "Play/pause", "Play/Pause", "Spill/pause", "Afspil/pause", "Toista/tauko"], "play": ["Spela", "Play", "Wiedergabe", "Spill", "Afspil", "Toista"], "stop": ["Stopp", "Stop", "Stopp", "Stopp", "Stop", "Pysäytä"], "rewind": ["Spola bakåt", "Rewind", "Zurückspulen", "Spol tilbake", "Spol tilbage", "Kelaa taakse"], "forward": ["Spola framåt", "Forward", "Vorspulen", "Spol frem", "Spol frem", "Kelaa eteen"], "record": ["Spela in", "Record", "Aufnahme", "Ta opp", "Optag", "Tallenna"], "info": ["Info", "Info", "Info", "Info", "Info", "Info"], "guide": ["TV-guide", "TV guide", "Programmführer", "TV-guide", "TV-guide", "Ohjelmaopas"], "menu": ["Meny", "Menu", "Menü", "Meny", "Menu", "Valikko"], "text": ["Text-TV", "Teletext", "Videotext", "Tekst-TV", "Tekst-TV", "Teksti-TV"], "digit_0": ["Siffra 0", "Digit 0", "Ziffer 0", "Siffer 0", "Tal 0", "Numero 0"], "digit_1": ["Siffra 1", "Digit 1", "Ziffer 1", "Siffer 1", "Tal 1", "Numero 1"], "digit_2": ["Siffra 2", "Digit 2", "Ziffer 2", "Siffer 2", "Tal 2", "Numero 2"], "digit_3": ["Siffra 3", "Digit 3", "Ziffer 3", "Siffer 3", "Tal 3", "Numero 3"], "digit_4": ["Siffra 4", "Digit 4", "Ziffer 4", "Siffer 4", "Tal 4", "Numero 4"], "digit_5": ["Siffra 5", "Digit 5", "Ziffer 5", "Siffer 5", "Tal 5", "Numero 5"], "digit_6": ["Siffra 6", "Digit 6", "Ziffer 6", "Siffer 6", "Tal 6", "Numero 6"], "digit_7": ["Siffra 7", "Digit 7", "Ziffer 7", "Siffer 7", "Tal 7", "Numero 7"], "digit_8": ["Siffra 8", "Digit 8", "Ziffer 8", "Siffer 8", "Tal 8", "Numero 8"], "digit_9": ["Siffra 9", "Digit 9", "Ziffer 9", "Siffer 9", "Tal 9", "Numero 9"]};
const NF_UI = {"sv": {"more": "Fler knappar", "less": "Färre knappar", "links": "Kopplingar", "none": "Inga kopplingar ännu", "unset": "Ingen funktion", "code": "Kodinmatning – avsluta med OK", "long": "Lång", "double": "Dubbel", "short": "Kort", "on": "Slå på", "off": "Stäng av", "toggle": "Växla", "run": "Kör", "automation_missing": "Skapa en automation från blueprinten för att koppla knapparna", "choose": "Välj en fjärrkontroll i kortets inställningar", "conn": "Ansluten", "sleep": "Vilar", "hint": "Tryck på en knapp för att se och köra dess funktion", "up_": "Höj volym", "down_": "Sänk volym", "mute_": "Tysta", "title": "Rubrik", "show_numbers": "Visa sifferknappar direkt", "show_list": "Visa listan direkt", "theme": "Utseende", "entity": "Fjärrkontroll"}, "en": {"more": "More buttons", "less": "Fewer buttons", "links": "Assignments", "none": "No assignments yet", "unset": "No function", "code": "Code entry – finish with OK", "long": "Long", "double": "Double", "short": "Short", "on": "Turn on", "off": "Turn off", "toggle": "Toggle", "run": "Run", "automation_missing": "Create an automation from the blueprint to assign buttons", "choose": "Choose a remote in the card settings", "conn": "Connected", "sleep": "Asleep", "hint": "Tap a button to see and run its function", "up_": "Volume up", "down_": "Volume down", "mute_": "Mute", "title": "Title", "show_numbers": "Show number keys", "show_list": "Show the list", "theme": "Appearance", "entity": "Remote"}, "de": {"more": "Mehr Tasten", "less": "Weniger Tasten", "links": "Belegung", "none": "Noch nichts belegt", "unset": "Keine Funktion", "code": "Codeeingabe – mit OK beenden", "long": "Lang", "double": "Doppelt", "short": "Kurz", "on": "Einschalten", "off": "Ausschalten", "toggle": "Umschalten", "run": "Ausführen", "automation_missing": "Erstelle eine Automation aus dem Blueprint, um Tasten zu belegen", "choose": "Fernbedienung in den Karteneinstellungen wählen", "conn": "Verbunden", "sleep": "Ruht", "hint": "Taste antippen, um die Funktion zu sehen und auszuführen", "up_": "Lauter", "down_": "Leiser", "mute_": "Stumm", "title": "Titel", "show_numbers": "Zifferntasten anzeigen", "show_list": "Liste anzeigen", "theme": "Aussehen", "entity": "Fernbedienung"}, "nb": {"more": "Flere knapper", "less": "Færre knapper", "links": "Koblinger", "none": "Ingen koblinger ennå", "unset": "Ingen funksjon", "code": "Kodeinntasting – avslutt med OK", "long": "Lang", "double": "Dobbel", "short": "Kort", "on": "Slå på", "off": "Slå av", "toggle": "Veksle", "run": "Kjør", "automation_missing": "Lag en automasjon fra blueprinten for å koble knappene", "choose": "Velg en fjernkontroll i kortinnstillingene", "conn": "Tilkoblet", "sleep": "Hviler", "hint": "Trykk på en knapp for å se og kjøre funksjonen", "up_": "Volum opp", "down_": "Volum ned", "mute_": "Demp", "title": "Overskrift", "show_numbers": "Vis talltaster", "show_list": "Vis listen", "theme": "Utseende", "entity": "Fjernkontroll"}, "da": {"more": "Flere knapper", "less": "Færre knapper", "links": "Koblinger", "none": "Ingen koblinger endnu", "unset": "Ingen funktion", "code": "Kodeindtastning – afslut med OK", "long": "Lang", "double": "Dobbelt", "short": "Kort", "on": "Tænd", "off": "Sluk", "toggle": "Skift", "run": "Kør", "automation_missing": "Opret en automatisering fra blueprintet for at koble knapperne", "choose": "Vælg en fjernbetjening i kortets indstillinger", "conn": "Forbundet", "sleep": "Hviler", "hint": "Tryk på en knap for at se og køre funktionen", "up_": "Skru op", "down_": "Skru ned", "mute_": "Slå lyden fra", "title": "Overskrift", "show_numbers": "Vis taltaster", "show_list": "Vis listen", "theme": "Udseende", "entity": "Fjernbetjening"}, "fi": {"more": "Lisää painikkeita", "less": "Vähemmän painikkeita", "links": "Määritykset", "none": "Ei vielä määrityksiä", "unset": "Ei toimintoa", "code": "Koodin syöttö – päätä OK:lla", "long": "Pitkä", "double": "Kaksois", "short": "Lyhyt", "on": "Kytke päälle", "off": "Kytke pois", "toggle": "Vaihda", "run": "Suorita", "automation_missing": "Luo automaatio blueprintistä määrittääksesi painikkeet", "choose": "Valitse kaukosäädin kortin asetuksista", "conn": "Yhdistetty", "sleep": "Lepotilassa", "hint": "Paina painiketta nähdäksesi ja suorittaaksesi toiminnon", "up_": "Äänenvoimakkuus ylös", "down_": "Äänenvoimakkuus alas", "mute_": "Mykistä", "title": "Otsikko", "show_numbers": "Näytä numeronäppäimet", "show_list": "Näytä luettelo", "theme": "Ulkoasu", "entity": "Kaukosäädin"}};
const NF_WHY = {"sv": {"card": "Kortets fjärr", "nothing": "Ingen automation för den här fjärren hittades", "error": "Fel", "ok": "hittad", "off": "är avstängd", "layer": "gäller bara läget", "no_actions": "inga åtgärder ifyllda", "unreadable": "åtgärderna kan inte läsas", "other_remote": "har en annan fjärr", "other_blueprint": "bygger inte på knapp-blueprinten"}, "en": {"card": "Card's remote", "nothing": "No automation for this remote was found", "error": "Error", "ok": "found", "off": "is turned off", "layer": "only for layer", "no_actions": "no actions filled in", "unreadable": "actions cannot be read", "other_remote": "uses another remote", "other_blueprint": "not built on the buttons blueprint"}};
const NF_PAGES = 9;

for (const [l, v] of Object.entries({"sv": ["Kod skickad", "Avbruten", "Avbryt", "Slå koden och tryck OK", "Senaste"], "en": ["Code sent", "Cancelled", "Cancel", "Type the code and press OK", "Last"], "de": ["Code gesendet", "Abgebrochen", "Abbrechen", "Code eingeben und OK drücken", "Zuletzt"], "nb": ["Kode sendt", "Avbrutt", "Avbryt", "Tast koden og trykk OK", "Siste"], "da": ["Kode sendt", "Annulleret", "Annuller", "Tast koden og tryk OK", "Seneste"], "fi": ["Koodi lähetetty", "Peruutettu", "Peruuta", "Syötä koodi ja paina OK", "Viimeisin"]})) Object.assign(NF_UI[l], { sent: v[0], cancelled: v[1], cancel: v[2], typed: v[3], last: v[4] });
for (const [l, v] of Object.entries({ sv: "Användarguide (PDF)", en: "User guide (PDF)", de: "Anleitung (PDF)", nb: "Brukerveiledning (PDF)", da: "Brugervejledning (PDF)", fi: "Käyttöohje (PDF)" })) NF_UI[l].guide = v;

const nfLang = (hass) => {
  let l = ((hass && (hass.locale?.language || hass.language)) || "en").split("-")[0];
  if (l === "no" || l === "nn") l = "nb";
  return NF_LANGS.includes(l) ? l : "en";
};

const svg = (d, fill) => `<svg viewBox="0 0 24 24" aria-hidden="true" ${fill ? 'class="fill"' : ""}><path d="${d}"/></svg>`;
const ICON = {
  up: svg("M7 14l5-5 5 5"), down: svg("M7 10l5 5 5-5"), left: svg("M14 7l-5 5 5 5"), right: svg("M10 7l5 5-5 5"),
  back: svg("M19 12H5m6-6l-6 6 6 6"), home: svg("M4 11l8-7 8 7M6 10v10h12V10"),
  assistant: svg("M12 4a3 3 0 013 3v4a3 3 0 01-6 0V7a3 3 0 013-3zM6 11a6 6 0 0012 0M12 17v4"),
  power: svg("M12 3v9M7 6a8 8 0 1010 0"), input: svg("M4 5h16v14H4M3 12h11m-4-4l4 4-4 4"),
  mute: svg("M4 9h4l5-4v14l-5-4H4zM17 9l5 6m0-6l-5 6"),
  volume_up: svg("M12 6v12M6 12h12"), volume_down: svg("M6 12h12"),
  channel_up: svg("M7 14l5-5 5 5"), channel_down: svg("M7 10l5 5 5-5"),
  play_pause: svg("M5 5l8 7-8 7zM16 5v14M20 5v14", true), play: svg("M8 5l11 7-11 7z", true),
  stop: svg("M7 7h10v10H7z", true), rewind: svg("M11 6l-7 6 7 6zM20 6l-7 6 7 6z", true),
  forward: svg("M4 6l7 6-7 6zM13 6l7 6-7 6z", true), record: svg("M12 7a5 5 0 110 10 5 5 0 010-10z", true),
};
const PAD_TEXT = {
  pad_a: "A", pad_b: "B", pad_c: "C", pad_z: "Z", pad_x: "X", pad_y: "Y", pad_lb: "LB", pad_rb: "RB", pad_lt: "LT", pad_rt: "RT",
  pad_select: "⧉", pad_start: "≡", pad_guide: "◉", pad_l3: "L3", pad_r3: "R3",
  lstick_up: "L▲", lstick_down: "L▼", lstick_left: "L◀", lstick_right: "L▶",
  rstick_up: "R▲", rstick_down: "R▼", rstick_left: "R◀", rstick_right: "R▶",
};
const TEXT = { ...PAD_TEXT, ok: "OK", youtube: "YouTube", netflix: "Netflix", info: "i", guide: "EPG", menu: "≡", text: "TXT" };
const REPEATS = ["up", "down", "left", "right", "volume_up", "volume_down", "pad_lt", "pad_rt",
  ...["l", "r"].flatMap((s) => ["up", "down", "left", "right"].map((d) => `${s}stick_${d}`))];

const CSS = `
:host{display:block}
ha-card{padding:16px 12px;overflow:hidden}
.title{font-size:1.1rem;font-weight:600;text-align:center;margin-bottom:10px;color:var(--primary-text-color,#111)}
.remote{--body:linear-gradient(165deg,#3b3f46 0%,#23262b 45%,#17191d 100%);--key:#2d3137;--keyhi:#3a3f47;--ink:#eef0f3;--dim:#8d939d;
  --accent:var(--primary-color,#4da3ff);width:min(100%,264px);box-sizing:border-box;margin:0 auto;padding:18px 20px 24px;border-radius:64px;
  background:var(--body);box-shadow:inset 0 1px 1px #ffffff30,inset 0 -3px 8px #0008,0 18px 34px -14px #0009;color:var(--ink)}
.remote.light{--body:linear-gradient(165deg,#fbfaf8 0%,#ecebe7 55%,#dcdad5 100%);--key:#fff;--keyhi:#f1f0ed;--ink:#24262a;--dim:#73767c;
  box-shadow:inset 0 1px 1px #fff,inset 0 -3px 8px #0001,0 18px 34px -16px #0006}
button{font:inherit;color:inherit;border:0;cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation;user-select:none;-webkit-user-select:none}
.key{position:relative;display:grid;place-items:center;width:58px;height:58px;border-radius:50%;background:var(--key);
  box-shadow:inset 0 1px 0 #ffffff1c,0 3px 7px #0005;transition:transform .08s,background .15s,box-shadow .2s;padding:0;justify-self:center}
.light .key{box-shadow:inset 0 0 0 1px #0000000f,0 3px 7px #0002}
.key:hover{background:var(--keyhi)}
.key:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.key.press{transform:scale(.92);background:var(--keyhi)}
.key.unset svg,.key.unset span{opacity:.45}
.key.set::after{content:"";position:absolute;bottom:6px;left:50%;width:5px;height:5px;margin-left:-2.5px;border-radius:50%;background:var(--accent)}
.key.active{box-shadow:0 0 0 2px var(--accent),0 0 16px var(--accent)}
.key.flash{background:var(--accent);color:#fff}
svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
svg.fill{fill:currentColor;stroke-width:1.5}
.top{display:flex;justify-content:space-between;align-items:center}
.top .key{width:42px;height:42px}
.led{display:flex;align-items:center;gap:6px;font-size:.7rem;color:var(--dim)}
.led i{width:7px;height:7px;border-radius:50%;background:var(--dim)}
.led.on i{background:#42d77d;box-shadow:0 0 8px #42d77d}
.pad{position:relative;width:100%;aspect-ratio:1;margin:14px 0 18px;border-radius:50%;background:var(--key);
  box-shadow:inset 0 1px 0 #ffffff1c,0 6px 14px #0006}
.light .pad{box-shadow:inset 0 0 0 1px #0000000f,0 6px 14px #0002}
.pad .key{position:absolute;background:transparent;box-shadow:none;width:30%;height:30%}
.pad .key.press{background:#8883}
.pad .key.active{box-shadow:0 0 0 2px var(--accent)}
.pad .key.flash{background:var(--accent)}
.pad .up{top:2%;left:35%}.pad .down{bottom:2%;left:35%}.pad .left{left:2%;top:35%}.pad .right{right:2%;top:35%}
.pad .ok{left:28%;top:28%;width:44%;height:44%;background:var(--body);box-shadow:inset 0 1px 1px #ffffff25,0 0 0 1px #0004;font-weight:700;letter-spacing:.06em}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px 8px}
.remote.gamepad{width:min(100%,340px);border-radius:44px;padding:16px 14px 22px}
.gamepad .two{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.gamepad .pad{margin:8px 0}
.gamepad .pad .key{font-size:.8rem;font-weight:700}
.gamepad .pad .ok{font-size:.75rem}
.gamepad .pad.face .key{background:var(--body);width:32%;height:32%;box-shadow:0 2px 5px #0006;font-size:1rem}
.gamepad .pad.face .key.set::after{bottom:3px}
.gamepad .pad.face .key.flash{background:var(--accent)}
.gamepad .pad.face .up{left:34%}.gamepad .pad.face .down{left:34%}.gamepad .pad.face .left{top:34%}.gamepad .pad.face .right{top:34%}
.gamepad .prow{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:8px;margin:6px 0}
.gamepad .prow .key{width:100%;height:36px;border-radius:18px;font-size:.8rem;font-weight:700}
.pill{width:100%;height:40px;border-radius:22px;font-size:.82rem;font-weight:700}
.apps{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}
.apps .key{width:100%;height:40px;border-radius:22px;font-size:.85rem;font-weight:700}
.apps .key.set::after{bottom:3px}
.low{display:grid;grid-template-columns:58px 1fr 58px;gap:8px;align-items:center;margin-top:14px}
.rocker{display:flex;justify-content:space-between;background:var(--key);border-radius:30px;box-shadow:0 3px 7px #0004}
.rocker .key,.light .rocker .key{box-shadow:none;background:transparent;width:50%;height:52px;border-radius:30px}
.extra{display:none;margin-top:16px}
.extra.open{display:block}
.extra .key{width:48px;height:48px;font-weight:600}
.colors{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:14px 0}
.colors .key{width:100%;height:18px;border-radius:9px}
.colors .red{background:#e5534b}.colors .green{background:#3fb56b}.colors .yellow{background:#e8bc3b}.colors .blue{background:#3f86e5}
.colors .key.set::after{bottom:6px;background:#fff}
.toggle{display:block;margin:14px auto 0;background:none;font-size:.75rem;color:var(--dim)}
.detail{margin:14px auto 0;min-height:2.6em;max-width:320px;text-align:center;font-size:.85rem;color:var(--secondary-text-color,#666);white-space:pre-line}
.detail b{display:block;color:var(--primary-text-color,#111)}
.detail.code b{color:var(--primary-color,#4da3ff)}
.listbtn{display:block;margin:6px auto 0;background:none;color:var(--primary-color,#4da3ff);font-weight:600;font-size:.85rem}
.list{display:none;margin-top:8px;border-top:1px solid var(--divider-color,#ddd)}
.list.open{display:block}
.why{display:block;color:var(--secondary-text-color,#666);overflow-wrap:anywhere}
.guide{display:block;margin:10px auto 0;background:none;text-align:center;font-size:.75rem;color:var(--secondary-text-color,#666);text-decoration:none}
.row{display:flex;justify-content:space-between;gap:12px;padding:8px 4px;border-bottom:1px solid var(--divider-color,#ddd);font-size:.85rem;color:var(--primary-text-color,#111)}
.row span:last-child{text-align:right;color:var(--secondary-text-color,#666)}
.layers{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:0 0 10px}
.layers:empty{display:none}
.chip{padding:6px 11px;border-radius:16px;background:var(--secondary-background-color,#eee);color:var(--primary-text-color,#111);font-size:.8rem;font-weight:600}
.chip.on{background:var(--primary-color,#4da3ff);color:var(--text-primary-color,#fff)}
.learned{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}
.learned:empty{display:none}
.learned .key{width:100%;height:40px;border-radius:22px;font-size:.8rem;overflow:hidden;white-space:nowrap}
.mini{display:flex;align-items:center;gap:10px;font-size:.8rem;color:var(--primary-text-color,#111);--dim:var(--secondary-text-color,#666)}
.mini .last{margin-left:auto;text-align:right}
.mini + .layers{margin:10px 0 0}
.dpad .pad{margin-top:0}
.dpad .low{grid-template-columns:58px 1fr}
.mini>*{white-space:nowrap}
.mini .last{min-width:0;overflow:hidden;text-overflow:ellipsis}
.dots{display:flex;justify-content:center;align-items:center;gap:8px;height:28px;margin-bottom:10px}
.dots i{width:12px;height:12px;border-radius:50%;background:var(--ink)}
.status{text-align:center;font-size:.75rem;color:var(--dim);margin-bottom:12px;min-height:1.2em}
`;

class NavetFjarrCard extends HTMLElement {
  static getConfigForm() {
    const lang = nfLang(document.querySelector("home-assistant")?.hass);
    const t = NF_UI[lang];
    const labels = { entity: t.entity, title: t.title, show_numbers: t.show_numbers, show_list: t.show_list, theme: t.theme };
    return {
      schema: [
        { name: "entity", required: true, selector: { entity: { filter: { integration: "navet_fjarr", domain: "event" } } } },
        { name: "title", selector: { text: {} } },
        { name: "theme", selector: { select: { mode: "dropdown", options: [{ value: "dark", label: "Graphite" }, { value: "light", label: "Snow" }] } } },
        { name: "show_numbers", selector: { boolean: {} } },
        { name: "show_list", selector: { boolean: {} } },
      ],
      computeLabel: (s) => labels[s.name],
    };
  }

  static getStubConfig(hass) {
    const found = Object.values(hass.entities || {}).find((e) => e.platform === "navet_fjarr" && e.entity_id.startsWith("event."));
    return { entity: found ? found.entity_id : "" };
  }

  setConfig(config) {
    this._config = { theme: "dark", ...config };
    this._more = !!config.show_numbers;
    this._list = !!config.show_list;
    this._mapping = null;
    this._sig = null;
    this._lastState = undefined;
    this._built = false;
    if (this._hass) this.hass = this._hass;
  }

  getCardSize() { return 11; }
  getGridOptions() { return { columns: 12, min_columns: 6 }; }

  set hass(hass) {
    const oldLang = this._lang;
    this._hass = hass;
    this._lang = nfLang(hass);
    if (!this._config) return;
    if (!this._built || oldLang !== this._lang) this._build();

    // Refetch when an automation is added, removed, reloaded or switched
    const device = hass.entities?.[this._config.entity]?.device_id;
    const sig = this._config.entity + hass.states[this._config.entity]?.state + Object.keys(hass.states)
      .filter((id) => id.startsWith("automation.") || (id.startsWith("select.") && hass.entities?.[id]?.device_id === device))
      .map((id) => id + hass.states[id].last_changed + hass.states[id].state).join();
    if (sig !== this._sig) {
      this._sig = sig;
      this._fetch();
    }
    this._update();
  }

  get _t() { return NF_UI[this._lang]; }

  _name(button) {
    const own = this._mapping?.names?.[button] || this._mapping?.learned?.[button];
    if (own) return own;
    const n = NF_NAMES[button];
    return n ? n[NF_LANGS.indexOf(this._lang)] : PAD_TEXT[button] || nfKeyLabel(button, this._lang) || button;
  }

  async _fetch() {
    const entity = this._config.entity;
    if (!entity) return;
    try {
      const result = await this._hass.callWS({ type: "navet_fjarr/mapping", entity_id: entity });
      if (entity !== this._config.entity) return;
      this._mapping = result;
      this._error = "";
    } catch (err) {
      this._mapping = null;
      this._error = err?.message || String(err);
    }
    this._update();
  }

  _key(button, cls = "") {
    const inner = ICON[button] || `<span>${button.startsWith("digit_") ? button.slice(6) : TEXT[button] || ""}</span>`;
    return `<button class="key ${button} ${cls}" data-b="${button}">${inner}</button>`;
  }

  _build() {
    this._built = true;
    const root = this.shadowRoot || this.attachShadow({ mode: "open" });
    root.innerHTML = `<style>${CSS}</style><ha-card><div class="title"></div>${this._template()}</ha-card>`;
    this._learnedSig = null;
    root.querySelectorAll(".key[data-b]").forEach((el) => this._bind(el));
    root.querySelector(".more")?.addEventListener("click", () => { this._more = !this._more; this._update(); });
    root.querySelector(".guide")?.addEventListener("click", () => this._openGuide());
    root.querySelector(".listbtn")?.addEventListener("click", () => { this._list = !this._list; this._update(); });
  }

  get _skin() { return this._config.theme === "light" ? "light" : ""; }

  _template() {
    const k = (b, c) => this._key(b, c);
    const digits = [1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => k(`digit_${i}`)).join("");
    return `<div class="layers"></div>
      <div class="remote ${this._skin}">
        <div class="top">${k("power")}<div class="led"><i></i><span></span></div>${k("input")}</div>
        <div class="pad">${k("up")}${k("left")}${k("ok")}${k("right")}${k("down")}</div>
        <div class="grid">${k("back")}${k("assistant")}${k("home")}</div>
        <div class="apps">${k("youtube")}${k("netflix")}</div>
        <div class="low">${k("mute")}<div class="rocker">${k("volume_down")}${k("volume_up")}</div>${k("play_pause")}</div>
        <div class="learned"></div>
        <div class="extra">
          <div class="grid">${digits}${k("info")}${k("digit_0")}${k("guide")}</div>
          <div class="colors">${k("red")}${k("green")}${k("yellow")}${k("blue")}</div>
          <div class="grid">${k("rewind")}${k("play")}${k("forward")}${k("record")}${k("stop")}${k("menu")}${k("channel_down")}${k("text")}${k("channel_up")}</div>
        </div>
        <button class="toggle more"></button>
      </div>
      <div class="detail" aria-live="polite"></div>
      <button class="listbtn"></button>
      <div class="list"></div>
      <button class="guide"></button>`;
  }

  _slot(button, press) { return this._mapping?.slots?.[`${button}_${press}`]; }

  _bind(el) {
    const button = el.dataset.b;
    let hold, repeat, held = false, long = false;
    const stop = () => {
      clearTimeout(hold); clearInterval(repeat);
      held = false; el.classList.remove("press");
    };
    el.addEventListener("contextmenu", (e) => e.preventDefault());
    el.addEventListener("pointerdown", (e) => {
      if (e.button) return;
      stop(); held = true; long = false; el.classList.add("press");
      hold = setTimeout(() => {
        long = true;
        this._send(button, "long");
        if (REPEATS.includes(button)) {
          let n = 0;
          repeat = setInterval(() => (++n > 25 ? clearInterval(repeat) : this._send(button, "repeat")), 400);
        }
      }, 600);
    });
    el.addEventListener("pointerup", () => {
      const click = held && !long;
      stop();
      if (click) this._click(button);
    });
    el.addEventListener("pointercancel", stop);
    el.addEventListener("pointerleave", stop);
    el.addEventListener("click", (e) => { if (e.detail === 0) this._click(button); }); // keyboard
  }

  _click(button) {
    const wantsDouble = this._mapping?.double?.includes(button) && !this._codeActive();
    if (this._pending?.button === button) {
      clearTimeout(this._pending.timer); this._pending = null;
      this._send(button, "double");
      return;
    }
    if (this._pending) { // keep the order when another button follows quickly
      clearTimeout(this._pending.timer); this._send(this._pending.button, "short"); this._pending = null;
    }
    if (!wantsDouble) return this._send(button, "short");
    this._pending = { button, timer: setTimeout(() => { this._pending = null; this._send(button, "short"); }, 350) };
  }

  _codeActive() {
    const type = this._hass.states[this._config.entity]?.attributes.event_type;
    return type === "code_started" || type === "code_typing" || !!this._coding;
  }

  _send(button, press) {
    if (!this._config.entity) return;
    if (navigator.vibrate && press !== "repeat") navigator.vibrate(12);
    this._shown = { button, press };
    this._hass.callService("navet_fjarr", "press", { button, press }, { entity_id: this._config.entity });
    this._update();
  }

  _describe(items) {
    if (!items?.length) return this._t.unset;
    const t = this._t;
    const verbs = { toggle: t.toggle, turn_on: t.on, turn_off: t.off, volume_up: t.up_, volume_down: t.down_, volume_mute: t.mute_, start_code: t.code.split(" – ")[0] };
    return items.map((i) => {
      if (i.alias) return i.alias;
      const action = i.service.split(".")[1];
      const who = [...i.entities.map((id) => this._hass.states[id]?.attributes.friendly_name || id), ...i.names];
      if (action === "start_code") return verbs.start_code;
      return `${verbs[action] || (i.entities[0]?.startsWith("scene.") ? t.run : i.service)} ${who.join(", ")}`.trim();
    }).join(" · ");
  }

  _isOn(button) {
    return (this._slot(button, "short") || []).some((i) =>
      !i.service.startsWith("media_player.volume") &&
      i.entities.some((id) => ["on", "playing", "open", "unlocked"].includes(this._hass.states[id]?.state)));
  }

  _update() {
    const root = this.shadowRoot;
    if (!root || !this._built) return;
    const t = this._t;
    const state = this._hass.states[this._config.entity];
    const device = this._hass.entities?.[this._config.entity]?.device_id;
    const connected = Object.values(this._hass.entities || {}).some(
      (e) => e.device_id === device && e.entity_id.startsWith("binary_sensor.") && this._hass.states[e.entity_id]?.state === "on");

    const title = root.querySelector(".title");
    title.textContent = this._config.title || "";
    title.style.display = this._config.title ? "" : "none";
    const led = root.querySelector(".led");
    if (led) {
      led.classList.toggle("on", connected);
      led.querySelector("span").textContent = connected ? t.conn : t.sleep;
    }
    this._renderLayers(device);
    this._renderLearned();

    root.querySelectorAll(".key[data-b]").forEach((el) => {
      const b = el.dataset.b;
      const set = ["short", "double", "long"].some((p) => this._slot(b, p));
      el.classList.toggle("set", set);
      el.classList.toggle("unset", !set && !!this._mapping);
      el.classList.toggle("active", this._isOn(b));
      el.setAttribute("aria-label", this._name(b));
      el.title = this._name(b);
    });

    // Flash the key when the physical remote (or another screen) is used
    const attr = state?.attributes || {};
    if (this._lastState !== undefined && state && state.state !== this._lastState) {
      if (attr.event_type?.startsWith("code_")) this._coding = attr.event_type === "code_started" || attr.event_type === "code_typing";
      else if (attr.button) {
        this._shown = { button: attr.button, press: attr.event_type.slice(attr.button.length + 1) };
        const el = root.querySelector(`.key[data-b="${CSS_ESCAPE(attr.button)}"]`);
        if (el) { el.classList.add("flash"); setTimeout(() => el.classList.remove("flash"), 220); }
      }
    }
    this._lastState = state ? state.state : undefined;

    this._extra(state, device, connected);
  }

  _renderLayers() {
    const box = this.shadowRoot.querySelector(".layers");
    if (!box) return;
    const id = Object.keys(this._hass.states).find((e) => e.startsWith("select.")
      && this._hass.entities?.[e]?.device_id === this._hass.entities?.[this._config.entity]?.device_id
      && this._hass.entities?.[e]?.platform === "navet_fjarr");
    const state = id && this._hass.states[id];
    const options = state?.attributes.options || [];
    const sig = options.join("\n") + "|" + state?.state;
    if (box.dataset.sig === sig) return;
    box.dataset.sig = sig;
    box.replaceChildren(...options.map((option) => {
      const chip = document.createElement("button");
      chip.className = "chip" + (option === state.state ? " on" : "");
      chip.textContent = option;
      chip.addEventListener("click", () => this._hass.callService("select", "select_option", { option }, { entity_id: id }));
      return chip;
    }));
  }

  _renderLearned() {
    const box = this.shadowRoot.querySelector(".learned");
    if (!box) return;
    // learned and self-named buttons that have no key of their own on the card
    const onCard = new Set([...this.shadowRoot.querySelectorAll(".remote .key[data-b]")]
      .filter((el) => !el.closest(".learned")).map((el) => el.dataset.b));
    const learned = Object.fromEntries(Object.entries({ ...this._mapping?.learned, ...this._mapping?.names })
      .filter(([id]) => !onCard.has(id)));
    const sig = JSON.stringify(learned);
    if (this._learnedSig === sig) return;
    this._learnedSig = sig;
    box.replaceChildren(...Object.entries(learned).map(([id, name]) => {
      const key = document.createElement("button");
      key.className = "key";
      key.dataset.b = CSS_ESCAPE(id);
      const label = document.createElement("span");
      label.textContent = name;
      key.append(label);
      this._bind(key);
      return key;
    }));
  }

  _extra(state) {
    const root = this.shadowRoot;
    const t = this._t;
    const info = root.querySelector(".detail");
    const head = document.createElement("b");
    let body = t.hint;
    info.classList.toggle("code", !!this._codeActive());
    if (!this._config.entity || !state) { head.textContent = t.choose; body = ""; }
    else if (this._codeActive()) { head.textContent = t.code; body = ""; }
    else if (this._shown) {
      const { button, press } = this._shown;
      const p = press === "repeat" ? "long" : press;
      head.textContent = `${this._name(button)} · ${t[p] || p}`;
      body = this._describe(this._slot(button, press) || (press === "repeat" ? this._slot(button, "long") : null));
    } else if (this._mapping && !this._mapping.automations.length) body = t.automation_missing;
    info.replaceChildren(head, document.createTextNode(body));

    if (!root.querySelector(".list")) return;
    root.querySelector(".extra").classList.toggle("open", this._more);
    root.querySelector(".more").textContent = this._more ? `▴ ${t.less}` : `▾ ${t.more}`;
    root.querySelector(".listbtn").textContent = `${t.links} ${this._list ? "▴" : "▾"}`;
    root.querySelector(".guide").textContent = `📖 ${t.guide}`;
    const list = root.querySelector(".list");
    list.classList.toggle("open", this._list);
    const rows = Object.entries(this._mapping?.slots || {}).map(([slot, items]) => {
      const m = slot.match(/^(.+)_(short|double|long|repeat)$/);
      const row = document.createElement("div");
      row.className = "row";
      const a = document.createElement("span"), b = document.createElement("span");
      a.textContent = m ? `${this._name(m[1])} · ${t[m[2] === "repeat" ? "long" : m[2]]}${m[2] === "repeat" ? " ↻" : ""}` : slot;
      b.textContent = this._describe(items);
      row.append(a, b);
      return row;
    });
    if (!rows.length) {
      const row = document.createElement("div");
      row.className = "row"; row.textContent = t.none;
      rows.push(row, ...this._why().map((text) => {
        const line = document.createElement("div");
        line.className = "row why"; line.textContent = text;
        return line;
      }));
    }
    list.replaceChildren(...rows);
  }

  _why() {
    const w = NF_WHY[this._lang] || NF_WHY.en;
    if (this._error) return [`${w.error}: ${this._error}`];
    const checked = this._mapping?.checked || [];
    const lines = checked.map((c) => `${c.name}: ${w[c.reason]}${c.detail ? ` (${c.detail})` : ""}`);
    return [`${w.card}: ${this._config.entity}`, ...(lines.length ? lines : [w.nothing])];
  }

  _openGuide() {
    const base = "/navet_fjarr_static/guide";
    const box = document.createElement("div");
    box.style.cssText = "position:fixed;inset:0;z-index:9999;background:#0b0d18f2;overflow:auto;padding:56px 8px 24px;touch-action:pan-x pan-y pinch-zoom";
    const close = document.createElement("button");
    close.textContent = "✕";
    close.setAttribute("aria-label", "Close");
    close.style.cssText = "position:fixed;top:10px;right:12px;width:40px;height:40px;border:0;border-radius:50%;background:#fff;color:#111;font-size:18px;cursor:pointer";
    close.addEventListener("click", () => box.remove());
    box.append(close);
    for (let i = 1; i <= NF_PAGES; i++) {
      const img = document.createElement("img");
      img.src = `${base}/${i}.jpg`;
      img.alt = `Page ${i}`;
      img.style.cssText = "display:block;width:100%;max-width:1100px;margin:0 auto 10px;border-radius:8px";
      box.append(img);
    }
    const pdf = document.createElement("a");
    pdf.href = "/navet_fjarr_static/guide.pdf";
    pdf.download = "Navet Fjarr User Guide.pdf";
    pdf.textContent = "⬇ PDF";
    pdf.style.cssText = "display:block;text-align:center;color:#fff;font-size:16px;padding:12px";
    box.append(pdf);
    document.body.append(box);
  }
}

function CSS_ESCAPE(v) { return String(v).replace(/[^a-z0-9_]/g, ""); }

if (!customElements.get("navet-fjarr-card")) {
  customElements.define("navet-fjarr-card", NavetFjarrCard);
  window.customCards = window.customCards || [];
  window.customCards.push({
    type: "navet-fjarr-mini-card", name: "Navet Fjärr Mini", description: "Connection, battery and last press", preview: true,
  }, {
    type: "navet-fjarr-dpad-card", name: "Navet Fjärr D-pad", description: "Arrows, OK, Back, Home and volume", preview: true,
  }, {
    type: "navet-fjarr-keypad-card", name: "Navet Fjärr Keypad", description: "Type button codes on the dashboard", preview: true,
  }, {
    type: "navet-fjarr-card",
    name: "Navet Fjärr Remote",
    description: "Google TV remote with your button assignments",
    preview: true,
  });
}

// ---- small cards ----
class NavetFjarrSmallCard extends NavetFjarrCard {
  static getConfigForm() {
    const form = NavetFjarrCard.getConfigForm();
    return { ...form, schema: form.schema.filter((f) => !f.name.startsWith("show_")) };
  }
}

class NavetFjarrMiniCard extends NavetFjarrSmallCard {
  getCardSize() { return 2; }
  getGridOptions() { return { columns: 12, min_columns: 6 }; }
  _template() {
    return `<div class="mini"><div class="led"><i></i><span></span></div><span class="bat"></span><span class="last"></span></div><div class="layers"></div>`;
  }
  _extra(state, device) {
    const battery = Object.keys(this._hass.entities || {}).find((id) => id.startsWith("sensor.")
      && this._hass.entities[id].device_id === device
      && this._hass.states[id]?.attributes.device_class === "battery");
    const level = battery && this._hass.states[battery].state;
    this.shadowRoot.querySelector(".bat").textContent = level && !isNaN(level) ? `🔋 ${level} %` : "";
    const attr = state?.attributes || {};
    let text = state ? "–" : this._t.choose;
    if (attr.button) {
      const press = attr.event_type.slice(attr.button.length + 1);
      const time = new Date(state.state).toLocaleTimeString(this._lang, { hour: "2-digit", minute: "2-digit" });
      text = `${this._name(attr.button)} · ${this._t[press === "repeat" ? "long" : press] || press} · ${time}`;
    } else if (this._codeActive()) text = this._t.code.split(" – ")[0];
    this.shadowRoot.querySelector(".last").textContent = text;
  }
}

class NavetFjarrDpadCard extends NavetFjarrSmallCard {
  getCardSize() { return 7; }
  _template() {
    const k = (b) => this._key(b);
    return `<div class="layers"></div><div class="remote dpad ${this._skin}">
        <div class="pad">${k("up")}${k("left")}${k("ok")}${k("right")}${k("down")}</div>
        <div class="apps">${k("back")}${k("home")}</div>
        <div class="low">${k("mute")}<div class="rocker">${k("volume_down")}${k("volume_up")}</div></div>
      </div><div class="detail" aria-live="polite"></div>`;
  }
  _extra(state) {
    const detail = this.shadowRoot.querySelector(".detail");
    const head = document.createElement("b");
    let body = "";
    if (!state) head.textContent = this._t.choose;
    else if (this._codeActive()) head.textContent = this._t.code;
    else if (this._shown) {
      const { button, press } = this._shown;
      head.textContent = this._name(button);
      body = this._describe(this._slot(button, press));
    }
    detail.replaceChildren(head, document.createTextNode(body));
  }
}

class NavetFjarrKeypadCard extends NavetFjarrSmallCard {
  getCardSize() { return 7; }
  _template() {
    const key = (k, label) => `<button class="key" data-k="${k}"><span>${label}</span></button>`;
    return `<div class="remote ${this._skin}"><div class="dots"></div><div class="status" aria-live="polite"></div>
      <div class="grid">${[1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => key(`digit_${i}`, i)).join("")}${key("back", "⌫")}${key("digit_0", 0)}${key("ok", "OK")}</div>
      <button class="toggle cancel"></button></div>`;
  }
  _build() {
    super._build();
    this.shadowRoot.querySelectorAll("[data-k]").forEach((el) => el.addEventListener("click", () => this._type(el.dataset.k)));
    this.shadowRoot.querySelector(".cancel").addEventListener("click", () => this._type("cancel"));
  }
  _type(key) {
    const target = { entity_id: this._config.entity };
    if (!target.entity_id) return;
    if (navigator.vibrate) navigator.vibrate(12);
    // one call at a time, so that the digits arrive in order
    this._queue = (this._queue || Promise.resolve()).then(async () => {
      if (!this._codeActive()) {
        if (!key.startsWith("digit_")) return;
        await this._hass.callService("navet_fjarr", "start_code", {}, target);
        this._coding = true;
      }
      const data = key === "cancel" ? { button: "back", press: "long" } : { button: key, press: "short" };
      await this._hass.callService("navet_fjarr", "press", data, target);
      if (key === "cancel" || key === "ok") this._coding = false;
    }).catch(() => {});
  }
  _extra(state) {
    const attr = state?.attributes || {};
    const active = this._codeActive();
    const dots = this.shadowRoot.querySelector(".dots");
    const count = active ? Math.min(attr.count || 0, 16) : 0;
    dots.replaceChildren(...Array.from({ length: count }, () => document.createElement("i")));
    const t = this._t;
    this.shadowRoot.querySelector(".status").textContent = !state ? t.choose
      : attr.event_type === "code_entered" && !active ? t.sent
      : attr.event_type === "code_cancelled" && !active ? t.cancelled : t.typed;
    this.shadowRoot.querySelector(".cancel").textContent = t.cancel;
  }
}

// ---- gamepads: generic layouts, any controller sends the same button names ----
class NavetFjarrGamepadCard extends NavetFjarrDpadCard {
  getCardSize() { return 8; }
  _pk(button, place = "", label = PAD_TEXT[button] || ICON[button]) {
    return `<button class="key ${place}" data-b="${button}" aria-label="${button}"><span>${label}</span></button>`;
  }
  _cross(prefix, centre) { // a D-pad (prefix "") or a stick with its click in the middle
    const arrows = { up: "▲", left: "◀", right: "▶", down: "▼" };
    return `<div class="pad">${Object.entries(arrows).map(([d, a]) => this._pk(prefix + d, d, a)).join("")}${centre ? this._pk(centre, "ok") : ""}</div>`;
  }
  _face([top, right, bottom, left]) {
    return `<div class="pad face">${this._pk(top[0], "up", top[1])}${this._pk(left[0], "left", left[1])}${this._pk(right[0], "right", right[1])}${this._pk(bottom[0], "down", bottom[1])}</div>`;
  }
  _row(...buttons) { return `<div class="prow">${buttons.map((b) => this._pk(b)).join("")}</div>`; }
  _shell(body) {
    return `<div class="layers"></div><div class="remote gamepad ${this._skin}">${body}<div class="learned"></div></div>
      <div class="detail" aria-live="polite"></div>`;
  }
}

class NavetFjarrXboxCard extends NavetFjarrGamepadCard {
  _template() {
    return this._shell(`${this._row("pad_lt", "pad_lb", "pad_rb", "pad_rt")}
      <div class="two">${this._cross("lstick_", "pad_l3")}${this._face([["pad_y", "Y"], ["pad_b", "B"], ["pad_a", "A"], ["pad_x", "X"]])}</div>
      ${this._row("pad_select", "pad_guide", "pad_start")}${this._row("back", "home")}
      <div class="two">${this._cross("")}${this._cross("rstick_", "pad_r3")}</div>`);
  }
}

class NavetFjarrPlaystationCard extends NavetFjarrGamepadCard {
  _template() {
    // the kernel reports triangle as 307 (pad_x) and square as 308 (pad_y)
    return this._shell(`${this._row("pad_lt", "pad_lb", "pad_rb", "pad_rt")}
      <div class="two">${this._cross("")}${this._face([["pad_x", "△"], ["pad_b", "○"], ["pad_a", "✕"], ["pad_y", "□"]])}</div>
      ${this._row("pad_select", "pad_guide", "pad_start")}
      <div class="two">${this._cross("lstick_", "pad_l3")}${this._cross("rstick_", "pad_r3")}</div>`);
  }
}

class NavetFjarrOnehandCard extends NavetFjarrGamepadCard {
  _template() {
    return this._shell(`${this._row("pad_lt", "pad_rt")}${this._cross("lstick_", "pad_l3")}
      ${this._row("pad_a", "pad_b")}${this._row("pad_c", "pad_x")}${this._row("pad_y", "back")}${this._row("pad_select", "pad_start")}`);
  }
}

for (const [tag, cls, name] of [["xbox", NavetFjarrXboxCard, "Gamepad, Xbox-style"],
  ["playstation", NavetFjarrPlaystationCard, "Gamepad, PlayStation-style"],
  ["onehand", NavetFjarrOnehandCard, "One-hand (VR) controller"]]) {
  const type = `navet-fjarr-${tag}-card`;
  if (!customElements.get(type)) {
    customElements.define(type, cls);
    (window.customCards = window.customCards || []).push({ type, name: `Navet Fjärr ${name}`, preview: true });
  }
}

for (const [tag, cls] of [["mini", NavetFjarrMiniCard], ["dpad", NavetFjarrDpadCard], ["keypad", NavetFjarrKeypadCard]]) {
  const name = `navet-fjarr-${tag}-card`;
  if (!customElements.get(name)) customElements.define(name, cls);
}

// ---- your own buttons: test, name, choose actions ----
const NF_DYN = {
  sv: { test: "Testa knappar", names: "Namn", actions: "Välj åtgärder", empty: "Inga knappar än. Tryck på Testa knappar.",
    testing: "Tryck på alla knappar på kontrollen. Inga åtgärder körs nu.", done: "Klar", cancel: "Avbryt", save: "Spara",
    double: "Dubbelklick", remove: "Ta bort", found: "hittade", ask: "Testläget är slut. Starta om testet.", saved: "Sparat" },
  en: { test: "Test buttons", names: "Names", actions: "Choose actions", empty: "No buttons yet. Tap Test buttons.",
    testing: "Press every button on the controller. No actions run now.", done: "Done", cancel: "Cancel", save: "Save",
    double: "Double click", remove: "Remove", found: "found", ask: "Test mode ended. Start the test again.", saved: "Saved" },
};
const NF_DYN_CSS = `
.tiles{--accent:var(--primary-color,#4da3ff);display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:8px}
.tiles .key{width:100%;height:auto;min-height:62px;border-radius:14px;padding:8px 6px 14px;align-content:center;gap:2px;
  background:var(--secondary-background-color,#eee);color:var(--primary-text-color,#111);box-shadow:none}
.tiles .key b{font-size:.85rem;overflow-wrap:anywhere}
.tiles .key small{font-size:.68rem;opacity:.7;overflow-wrap:anywhere}
.tiles .key.flash{background:var(--primary-color,#4da3ff);color:#fff}
.tiles .key.active{box-shadow:0 0 0 2px var(--primary-color,#4da3ff)}
.bar{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:12px}
.act{padding:9px 14px;border-radius:18px;background:var(--secondary-background-color,#eee);color:var(--primary-text-color,#111);font-size:.82rem;font-weight:600}
.act.main{background:var(--primary-color,#4da3ff);color:var(--text-primary-color,#fff)}
.msg{text-align:center;font-size:.85rem;color:var(--secondary-text-color,#666);margin:0 0 10px}
.edit{display:grid;grid-template-columns:1fr auto auto;gap:6px 8px;align-items:center;padding:8px 0;border-bottom:1px solid var(--divider-color,#ddd)}
.edit input[type=text]{min-width:0;font:inherit;padding:7px 8px;border-radius:8px;border:1px solid var(--divider-color,#ccc);
  background:var(--card-background-color,#fff);color:var(--primary-text-color,#111)}
.edit code{grid-column:1/-1;font-size:.68rem;color:var(--secondary-text-color,#666)}
.edit label{font-size:.72rem;display:flex;gap:4px;align-items:center;color:var(--primary-text-color,#111)}
.edit .act{padding:6px 10px}
`;
const nfEl = (tag, cls, text) => {
  const el = document.createElement(tag);
  if (cls) el.className = cls;
  if (text !== undefined) el.textContent = text;
  return el;
};

class NavetFjarrButtonsCard extends NavetFjarrSmallCard {
  getCardSize() { return 6; }
  get _d() { return NF_DYN[this._lang] || NF_DYN.en; }
  _template() { return `<style>${NF_DYN_CSS}</style><div class="layers"></div><div class="body"></div>`; }
  _build() {
    this._stopPolling();
    this._mode = "view";
    this._viewSig = null;
    super._build();
  }
  disconnectedCallback() {
    // leaving the page must not leave the remote in test mode
    if (this._mode === "test") {
      this._record("stop").catch(() => {});
      this._mode = "view";
      this._viewSig = null;
    }
    this._stopPolling();
  }
  connectedCallback() { if (this._built && this._hass) this._update(); }
  _stopPolling() { clearInterval(this._poll); this._poll = null; }
  _record(action) {
    return this._hass.callWS({ type: "navet_fjarr/record", entity_id: this._config.entity, action });
  }
  _button(text, click, main) {
    const el = nfEl("button", main ? "act main" : "act", text);
    el.addEventListener("click", click);
    return el;
  }

  _extra(state) {
    if (this._mode !== "view") return; // never redraw while testing or typing
    const body = this.shadowRoot.querySelector(".body");
    if (!state) return body.replaceChildren(nfEl("p", "msg", this._t.choose));
    const buttons = this._mapping?.buttons || [];
    const texts = buttons.map((b) => this._describe(this._slot(b.id, "short") || this._slot(b.id, "long") || this._slot(b.id, "double")));
    const admin = this._hass.user?.is_admin !== false;
    const sig = JSON.stringify([this._lang, buttons, texts, admin]);
    if (sig === this._viewSig) return;
    this._viewSig = sig;
    const tiles = nfEl("div", "tiles");
    buttons.forEach((b, i) => {
      const key = nfEl("button", "key");
      key.dataset.b = CSS_ESCAPE(b.id);
      key.append(nfEl("b", "", b.name), nfEl("small", "", texts[i]));
      this._bind(key);
      tiles.append(key);
    });
    const parts = [buttons.length ? tiles : nfEl("p", "msg", this._d.empty)];
    if (admin) {
      const bar = nfEl("div", "bar");
      bar.append(this._button(this._d.test, () => this._startTest(), !buttons.length));
      if (buttons.length) {
        bar.append(this._button(this._d.names, () => this._edit([])),
          this._button(this._d.actions, () => this._actions(), true));
      }
      parts.push(bar);
    }
    body.replaceChildren(...parts);
    if (buttons.length) queueMicrotask(() => this._update()); // blue dots on the new tiles
  }

  _view() {
    this._stopPolling();
    this._mode = "view";
    this._viewSig = null;
    this._update();
  }

  _fail(err) {
    this.shadowRoot.querySelector(".body").prepend(nfEl("p", "msg", err?.message || String(err)));
  }

  async _startTest() {
    try { await this._record("start"); } catch (err) { return this._fail(err); }
    this._mode = "test";
    const msg = nfEl("p", "msg", this._d.testing), count = nfEl("p", "msg", `0 ${this._d.found}`);
    const tiles = nfEl("div", "tiles"), bar = nfEl("div", "bar");
    let found = [];
    bar.append(
      this._button(this._d.done, async () => {
        this._stopPolling();
        try {
          const result = await this._record("stop");
          this._edit(result.buttons.length ? result.buttons : found);
        } catch (err) { this._fail(err); }
      }, true),
      this._button(this._d.cancel, async () => { await this._record("stop").catch(() => {}); this._view(); }));
    this.shadowRoot.querySelector(".body").replaceChildren(msg, count, tiles, bar);
    this._poll = setInterval(async () => {
      const result = await this._record("status").catch(() => null);
      if (!result || this._mode !== "test") return;
      if (!result.recording) { this._stopPolling(); msg.textContent = this._d.ask; return; }
      found = result.buttons;
      count.textContent = `${found.length} ${this._d.found}`;
      tiles.replaceChildren(...found.map((id) => {
        const tile = nfEl("button", "key");
        tile.append(nfEl("b", "", this._name(id)), nfEl("small", "", id));
        return tile;
      }));
    }, 700);
  }

  _edit(found) {
    this._stopPolling();
    this._mode = "edit";
    const known = this._mapping?.buttons || [];
    const rows = [...known, ...found.filter((id) => !known.some((b) => b.id === id))
      .map((id) => ({ id, name: this._name(id) }))];
    const list = nfEl("div");
    const inputs = rows.map((b) => {
      const row = nfEl("div", "edit"), name = nfEl("input"), label = nfEl("label"), box = nfEl("input");
      name.type = "text"; name.maxLength = 30; name.value = b.name; name.setAttribute("aria-label", b.id);
      box.type = "checkbox"; box.checked = !!this._mapping?.double?.includes(b.id);
      label.append(box, document.createTextNode(this._d.double));
      const entry = { id: b.id, name, box, gone: false };
      const remove = this._button("✕", () => { entry.gone = true; row.remove(); });
      remove.setAttribute("aria-label", this._d.remove);
      row.append(name, label, remove, nfEl("code", "", b.id));
      list.append(row);
      return entry;
    });
    const bar = nfEl("div", "bar");
    bar.append(this._button(this._d.save, async () => {
      const buttons = inputs.filter((i) => !i.gone)
        .map((i) => ({ id: i.id, name: i.name.value.trim() || i.id, double: i.box.checked }));
      try {
        await this._hass.callWS({ type: "navet_fjarr/save_buttons", entity_id: this._config.entity, buttons });
        await this._fetch();
        this._view();
      } catch (err) { this._fail(err); }
    }, true), this._button(this._d.cancel, () => this._view()));
    this.shadowRoot.querySelector(".body").replaceChildren(list, bar);
  }

  async _actions() {
    await this._fetch(); // the automation may have been created or removed since
    const own = this._mapping?.custom;
    if (!own) return;
    let path = "/config/automation/dashboard";
    try {
      if (!own.exists) {
        const id = String(Date.now());
        await this._hass.callApi("POST", `config/automation/config/${id}`, {
          alias: `Navet Fjärr – ${own.name}`, description: "",
          use_blueprint: { path: own.path, input: { remote: this._config.entity } },
        });
        path = `/config/automation/edit/${id}`;
      } else if (own.automation_id) path = `/config/automation/edit/${own.automation_id}`;
    } catch (err) { return this._fail(err); }
    history.pushState(null, "", path);
    window.dispatchEvent(new CustomEvent("location-changed", { detail: { replace: false } }));
  }
}

if (!customElements.get("navet-fjarr-buttons-card")) {
  customElements.define("navet-fjarr-buttons-card", NavetFjarrButtonsCard);
  (window.customCards = window.customCards || []).push({
    type: "navet-fjarr-buttons-card", name: "Navet Fjärr My buttons",
    description: "Test, name and assign every button of any controller", preview: true,
  });
}

// ---- keyboards. The key codes are the same everywhere, only the print differs ----
// each key is "code label width", in rows
const NF_KB_TOP = "1 Esc 1.5|59 F1|60 F2|61 F3|62 F4|63 F5|64 F6|65 F7|66 F8|67 F9|68 F10|87 F11|88 F12|111 Del 1.5";
const NF_KB_END = "29 Ctrl 1.5|125 ⊞ 1.25|56 Alt 1.25|57 ␣ 6|100 AltGr 1.25|127 ☰ 1.25|97 Ctrl 1.5";
const NF_KB_NAV = "110 Ins|102 Home|104 PgUp|107 End|109 PgDn|105 ◀|103 ▲|108 ▼|106 ▶";
const NF_KB_MEDIA = "113 🔇|114 Vol−|115 Vol+|165 ⏮|164 ⏯|163 ⏭";
const NF_KB_NORDIC = {
  sv: ["§", "+", "´", "Å", "¨", "Ö", "Ä", "'"],
  nb: ["|", "+", "\\", "Å", "¨", "Ø", "Æ", "'"],
  da: ["½", "+", "´", "Å", "¨", "Æ", "Ø", "'"],
};
const nfKbRows = (layout, lang) => {
  const digits = "2 1|3 2|4 3|5 4|6 5|7 6|8 7|9 8|10 9|11 0";
  const top = "16 Q|17 W|18 E|19 R|20 T|21 Y|22 U|23 I|24 O|25 P";
  const home = "30 A|31 S|32 D|33 F|34 G|35 H|36 J|37 K|38 L";
  const low = "44 Z|45 X|46 C|47 V|48 B|49 N|50 M";
  if (layout === "en") {
    return [NF_KB_TOP, `41 \`|${digits}|12 -|13 =|14 ⌫ 2`, `15 Tab 1.5|${top}|26 [|27 ]|43 \\ 1.5`,
      `58 Caps 1.75|${home}|39 ;|40 '|28 Enter 2.25`, `42 Shift 2.25|${low}|51 ,|52 .|53 /|54 Shift 2.75`, NF_KB_END];
  }
  const [grave, plus, acute, aa, dots, first, second, star] = NF_KB_NORDIC[lang] || NF_KB_NORDIC.sv;
  return [NF_KB_TOP, `41 ${grave}|${digits}|12 ${plus}|13 ${acute}|14 ⌫ 2`, `15 Tab 1.5|${top}|26 ${aa}|27 ${dots}|28 Enter 1.5`,
    `58 Caps 1.75|${home}|39 ${first}|40 ${second}|43 ${star}|28 ↵ 1.25`, `42 Shift 1.25|86 <|${low}|51 ,|52 .|53 -|54 Shift 2.75`, NF_KB_END];
};
// the names the integration already uses for some of the codes
const NF_KB_ID = { 1: "back", 28: "ok", 102: "home", 103: "up", 105: "left", 106: "right", 108: "down",
  113: "mute", 114: "volume_down", 115: "volume_up", 164: "play_pause",
  ...Object.fromEntries([1, 2, 3, 4, 5, 6, 7, 8, 9, 0].map((d, i) => [i + 2, `digit_${d}`])) };
const nfKbId = (code) => NF_KB_ID[code] || `key_${code}`;

function nfKeyLabel(button, lang) {
  const code = /^key_(\d+)$/.exec(button)?.[1];
  if (!code) return "";
  const rows = [...nfKbRows("nordic", lang), NF_KB_NAV, NF_KB_MEDIA];
  const found = rows.join("|").split("|").map((k) => k.split(" ")).find((k) => k[0] === code);
  return found ? found[1] : "";
}

const NF_KB_CSS = `
.kbwrap{overflow-x:auto;padding-bottom:4px}
.remote.kb{width:100%;min-width:600px;border-radius:18px;padding:10px;margin:0}
.kb .kr{display:flex;gap:4px;margin-bottom:4px}
.kb .kr .key{flex:var(--w) 1 0;width:auto;min-width:0;height:38px;border-radius:7px;font-size:.75rem;font-weight:600;touch-action:pan-x pan-y}
.kb .kr .key.unset span{opacity:.75}
.kb .kr .key.set::after{bottom:3px}
.kb .nav{margin-top:8px}
.kb .learned{grid-template-columns:repeat(4,1fr)}
`;

class NavetFjarrKeyboardCard extends NavetFjarrDpadCard {
  get _layout() { return "nordic"; }
  getCardSize() { return 8; }
  getGridOptions() { return { columns: "full" }; }
  _template() {
    const row = (spec, cls = "") => `<div class="kr ${cls}">${spec.split("|").map((k) => {
      const [code, label, width = 1] = k.split(" ");
      const text = label.replace(/&/g, "&amp;").replace(/</g, "&lt;");
      return `<button class="key" data-b="${nfKbId(+code)}" style="--w:${width}"><span>${text}</span></button>`;
    }).join("")}</div>`;
    return `<style>${NF_KB_CSS}</style><div class="layers"></div><div class="kbwrap"><div class="remote kb ${this._skin}">
      ${nfKbRows(this._layout, this._lang).map((r) => row(r)).join("")}${row(NF_KB_NAV, "nav")}${row(NF_KB_MEDIA)}
      <div class="learned"></div></div></div><div class="detail" aria-live="polite"></div>`;
  }
}

class NavetFjarrKeyboardEnCard extends NavetFjarrKeyboardCard {
  get _layout() { return "en"; }
}

for (const [type, cls, name] of [["navet-fjarr-keyboard-card", NavetFjarrKeyboardCard, "Keyboard, Nordic"],
  ["navet-fjarr-keyboard-en-card", NavetFjarrKeyboardEnCard, "Keyboard, English"]]) {
  if (!customElements.get(type)) {
    customElements.define(type, cls);
    (window.customCards = window.customCards || []).push({ type, name: `Navet Fjärr ${name}`, preview: true });
  }
}
