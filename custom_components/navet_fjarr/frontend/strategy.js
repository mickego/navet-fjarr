// Dashboard strategy: builds one section per remote, always in step with the integration.
const NF_DASH = {
  sv: ["Fjärrkontroll", "Senaste tryck", "Inställningar", "Lägg till fjärrkontroll", "Knappfunktioner", "Automationer"],
  en: ["Remote", "Last press", "Settings", "Add remote", "Button functions", "Automations"],
  de: ["Fernbedienung", "Letzter Druck", "Einstellungen", "Fernbedienung hinzufügen", "Tastenfunktionen", "Automationen"],
  nb: ["Fjernkontroll", "Siste trykk", "Innstillinger", "Legg til fjernkontroll", "Knappefunksjoner", "Automasjoner"],
  da: ["Fjernbetjening", "Seneste tryk", "Indstillinger", "Tilføj fjernbetjening", "Knapfunktioner", "Automatiseringer"],
  fi: ["Kaukosäädin", "Viimeisin painallus", "Asetukset", "Lisää kaukosäädin", "Painiketoiminnot", "Automaatiot"],
};

class NavetFjarrStrategy extends HTMLElement {
  static async generate(config, hass) {
    let lang = (hass.locale?.language || hass.language || "en").split("-")[0];
    if (lang === "no" || lang === "nn") lang = "nb";
    const [remote, last, settings, add, functions, automations] = NF_DASH[lang] || NF_DASH.en;
    const mine = Object.values(hass.entities).filter((e) => e.platform === "navet_fjarr");
    const byDevice = {};
    for (const e of mine) (byDevice[e.device_id] ||= []).push(e.entity_id);

    const sections = await Promise.all(Object.entries(byDevice).map(async ([deviceId, ids]) => {
      const device = hass.devices[deviceId] || {};
      const button = ids.find((id) => id.startsWith("event."));
      const cards = [
        { type: "heading", heading: device.name_by_user || device.name || remote, icon: "mdi:remote" },
      ];
      if (button) {
        // chosen under Configure; the Google TV remote if nothing else is said
        const chosen = await hass.callWS({ type: "navet_fjarr/mapping", entity_id: button })
          .then((result) => result.cards, () => null);
        for (const card of chosen?.length ? chosen : ["remote"]) {
          const type = card === "remote" ? "custom:navet-fjarr-card" : `custom:navet-fjarr-${card}-card`;
          cards.push({ type, entity: button });
        }
        cards.push({ type: "tile", entity: button, name: last, state_content: ["event_type", "last_changed"], grid_options: { columns: "full" } });
      }
      for (const id of ids.filter((i) => i !== button)) cards.push({ type: "tile", entity: id });
      if (button) cards.push({ type: "logbook", entities: [button], hours_to_show: 24 });
      return { type: "grid", cards };
    }));

    const link = (name, icon, path) => ({
      type: "button", name, icon, tap_action: { action: "navigate", navigation_path: path },
    });
    sections.push({
      type: "grid",
      cards: [
        { type: "heading", heading: settings },
        link(add, "mdi:bluetooth-connect", "/config/integrations/integration/navet_fjarr"),
        link(functions, "mdi:gesture-tap-button", "/config/blueprint/dashboard"),
        link(automations, "mdi:robot", "/config/automation/dashboard"),
      ],
    });

    return { views: [{ title: remote, icon: "mdi:remote", type: "sections", sections }] };
  }
}
if (!customElements.get("ll-strategy-dashboard-navet-fjarr")) {
  customElements.define("ll-strategy-dashboard-navet-fjarr", NavetFjarrStrategy);
  window.customStrategies = window.customStrategies || [];
  window.customStrategies.push({
    type: "navet-fjarr",
    strategyType: "dashboard",
    name: "Navet Fjärr",
    description: "Status och senaste knapptryck för dina fjärrkontroller",
  });
}
