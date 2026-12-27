import asyncio, os, subprocess, textwrap
from pathlib import Path
from unittest.mock import patch
import pytest
from dbus_fast import BusType, Variant
from dbus_fast.aio import MessageBus
from dbus_fast.service import ServiceInterface, method, dbus_property, PropertyAccess
from homeassistant.setup import async_setup_component
from pytest_homeassistant_custom_component.common import async_mock_service
from custom_components.navet_fjarr import bluez, remote as remote_mod
from custom_components.navet_fjarr.const import DOMAIN

ADDR = "AA:BB:CC:DD:EE:FF"

class Ev:
    def __init__(s, code, value): s.type, s.code, s.value = 1, code, value
class FakeDev:
    path = "/dev/input/event9"; name = "Chromecast Remote"; uniq = ADDR.lower()
    def __init__(s): s.q = asyncio.Queue()
    def grab(s): pass
    def close(s): pass
    async def async_read_loop(s):
        while True:
            e = await s.q.get()
            if e is None: raise OSError("gone")
            yield e

@pytest.fixture(autouse=True)
def _enable(enable_custom_integrations): yield

async def tap(dev, code, hold=0.02):
    dev.q.put_nowait(Ev(code, 1)); await asyncio.sleep(hold)
    dev.q.put_nowait(Ev(code, 0)); await asyncio.sleep(0.1)

async def test_flow_events_blueprint(hass, socket_enabled):
    found = [bluez.Remote("/org/bluez/hci0/dev", "/org/bluez/hci0", ADDR, "Chromecast Remote", False)]
    dev = FakeDev(); served = []
    def find(a, n):
        if served: return []
        served.append(1); return [dev]
    probe = lambda a, n: [FakeDev()]
    async def scan(): return found
    async def pair(r, reset=False): pass
    async def batt(a): return 80
    async def forget(a): served.append("forgot")
    assert await async_setup_component(hass, "http", {})
    with patch.object(bluez, "scan", scan), patch.object(bluez, "pair", pair), patch.object(bluez, "battery", batt), \
         patch.object(bluez, "forget", forget), patch.object(remote_mod, "find_devices", find), \
         patch("custom_components.navet_fjarr.config_flow.find_devices", probe):
        r = await hass.config_entries.flow.async_init(DOMAIN, context={"source": "user"})
        assert r["step_id"] == "user"
        r = await hass.config_entries.flow.async_configure(r["flow_id"], {})
        assert r["step_id"] == "pick", r
        r = await hass.config_entries.flow.async_configure(r["flow_id"], {"address": ADDR})
        assert r["type"] == "create_entry", r
        await hass.async_block_till_done(); await asyncio.sleep(0.8)
        states = {s.entity_id: s.state for s in hass.states.async_all()}
        print(states)
        event = next(e for e in states if e.startswith("event."))
        assert states[next(e for e in states if e.startswith("binary_sensor."))] == "on"
        assert states[next(e for e in states if e.startswith("sensor."))] == "80"
        bp = Path(hass.config.path("blueprints/automation/navet_fjarr/knappar.yaml"))
        assert bp.exists()
        lights = async_mock_service(hass, "test", "do")
        vol = async_mock_service(hass, "media_player", "volume_up")
        mute = async_mock_service(hass, "media_player", "volume_mute")
        hass.states.async_set("media_player.x", "playing", {"is_volume_muted": False})
        assert await async_setup_component(hass, "automation", {"automation": {"alias": "t", "use_blueprint": {
            "path": "navet_fjarr/knappar.yaml", "input": {"remote": event, "player": "media_player.x",
              "ok_short": [{"action": "test.do", "data": {"v": "kort"}}],
              "ok_long": [{"action": "test.do", "data": {"v": "{{ 'lang' }}"}}]}}}})
        await hass.async_block_till_done()
        assert hass.states.get("automation.t").state == "on", hass.states.get("automation.t")
        fired = []
        hass.bus.async_listen("navet_fjarr_button", lambda e: fired.append((e.data["button"], e.data["press"])))
        await tap(dev, 353); await hass.async_block_till_done()
        await tap(dev, 353, 0.75); await hass.async_block_till_done()
        await tap(dev, 115); await hass.async_block_till_done()
        await tap(dev, 113); await hass.async_block_till_done()
        await tap(dev, 999); await hass.async_block_till_done()
        print(fired, [c.data for c in lights])
        assert [c.data["v"] for c in lights] == ["kort", "lang"]
        assert len(vol) == 1 and len(mute) == 1 and mute[0].data["is_volume_muted"] is True
        assert ("key_999", "short") in fired
        dev.q.put_nowait(None); await asyncio.sleep(0.2); await hass.async_block_till_done()
        assert hass.states.get(next(e for e in states if e.startswith("binary_sensor."))).state == "off"
        assert hass.states.get(event).state != "unavailable"
        entry = hass.config_entries.async_entries(DOMAIN)[0]
        await hass.config_entries.async_remove(entry.entry_id)
        assert "forgot" in served

# ---- real D-Bus, fake BlueZ ----
log = []
class Battery(ServiceInterface):
    def __init__(s): super().__init__("org.bluez.Battery1")
    @dbus_property(access=PropertyAccess.READ)
    def Percentage(s) -> "y": return 77
class Adapter(ServiceInterface):
    def __init__(s): super().__init__("org.bluez.Adapter1")
    @method()
    def StartDiscovery(s): log.append("start")
    @method()
    def StopDiscovery(s): log.append("stop")
    @method()
    def RemoveDevice(s, d: "o"): log.append("remove")
    @dbus_property(access=PropertyAccess.READWRITE)
    def Powered(s) -> "b": return True
    @Powered.setter
    def Powered(s, v: "b"): log.append("power")
class Manager(ServiceInterface):
    def __init__(s): super().__init__("org.bluez.AgentManager1")
    @method()
    def RegisterAgent(s, p: "o", c: "s"): log.append("agent " + c)
    @method()
    def RequestDefaultAgent(s, p: "o"): log.append("default")
    @method()
    def UnregisterAgent(s, p: "o"): log.append("unreg")
class Device(ServiceInterface):
    def __init__(s): super().__init__("org.bluez.Device1"); s.trust = False
    @method()
    def Pair(s): log.append("pair")
    @method()
    def Connect(s): log.append("connect")
    @dbus_property(access=PropertyAccess.READ)
    def Address(s) -> "s": return ADDR
    @dbus_property(access=PropertyAccess.READ)
    def Name(s) -> "s": return "Chromecast Remote"
    @dbus_property(access=PropertyAccess.READ)
    def Adapter(s) -> "o": return "/org/bluez/hci0"
    @dbus_property(access=PropertyAccess.READ)
    def RSSI(s) -> "n": return -50
    @dbus_property(access=PropertyAccess.READ)
    def Paired(s) -> "b": return False
    @dbus_property(access=PropertyAccess.READWRITE)
    def Trusted(s) -> "b": return s.trust
    @Trusted.setter
    def Trusted(s, v: "b"): s.trust = v; log.append("trust")

async def test_bluez_over_real_dbus(socket_enabled, tmp_path):
    import pytest_socket; pytest_socket._remove_restrictions()
    proc = subprocess.Popen(["dbus-daemon", "--session", "--print-address", "--nofork"], stdout=subprocess.PIPE, text=True)
    try:
        os.environ["DBUS_SYSTEM_BUS_ADDRESS"] = proc.stdout.readline().strip()
        bus = await MessageBus(bus_type=BusType.SYSTEM).connect()
        dp = "/org/bluez/hci0/dev_AA"
        bus.export("/org/bluez/hci0", Adapter())
        bus.export("/org/bluez", Manager()); bus.export(dp, Device()); bus.export(dp, Battery())
        await bus.request_name("org.bluez")
        found = await bluez.scan(0.2)
        assert [r.name for r in found] == ["Chromecast Remote"]
        await bluez.pair(found[0])
        print(log)
        for step in ("agent NoInputNoOutput", "default", "pair", "trust", "connect", "unreg"): assert step in log
        assert await bluez.battery(ADDR) == 77
        await bluez.forget(ADDR); assert "remove" in log
        bus.disconnect()
    finally:
        proc.terminate()

async def test_agent_interface():
    sig = {m.name: m.in_signature for m in bluez.Agent("/x").introspect().methods}
    assert sig["RequestConfirmation"] == "ou" and sig["AuthorizeService"] == "os", sig

async def test_double_and_code(hass, socket_enabled):
    from pytest_homeassistant_custom_component.common import MockConfigEntry
    dev = FakeDev(); served = []
    def find(a, n):
        if served: return []
        served.append(1); return [dev]
    async def batt(a): return 80
    assert await async_setup_component(hass, "http", {})
    with patch.object(remote_mod, "find_devices", find), patch.object(bluez, "battery", batt):
        entry = MockConfigEntry(domain=DOMAIN, unique_id=ADDR, data={"address": ADDR, "name": "R"})
        entry.add_to_hass(hass)
        assert await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done(); await asyncio.sleep(0.8)
        event = next(s.entity_id for s in hass.states.async_all() if s.entity_id.startswith("event."))
        calls = async_mock_service(hass, "test", "do")
        def act(v): return [{"action": "test.do", "data": {"v": v}}]
        assert await async_setup_component(hass, "automation", {"automation": [
          {"alias": "a", "use_blueprint": {"path": "navet_fjarr/knappar.yaml", "input": {"remote": event,
             "ok_short": act("kort"), "ok_double": act("dubbel"), "up_short": act("upp"),
             "home_long": [{"action": "navet_fjarr.start_code", "target": {"entity_id": event}}]}}},
          {"alias": "k", "use_blueprint": {"path": "navet_fjarr/kod.yaml", "input": {"remote": event,
             "code": "Upp, upp  vänster", "actions_to_run": act("KOD")}}}]})
        await hass.async_block_till_done()
        assert all(hass.states.get(f"automation.{x}").state == "on" for x in "ak")
        async def done(): 
            await hass.async_block_till_done()
            got = [c.data["v"] for c in calls]; calls.clear(); return got
        await tap(dev, 353); await asyncio.sleep(0.4); assert await done() == ["kort"]
        await tap(dev, 353); await tap(dev, 353); await asyncio.sleep(0.4); assert await done() == ["dubbel"]
        await tap(dev, 353); await tap(dev, 103); assert await done() == ["kort", "upp"]
        await tap(dev, 353); await tap(dev, 353, 0.75); assert await done() == ["kort"]
        await tap(dev, 172, 0.75); await hass.async_block_till_done()
        assert hass.states.get(event).attributes["event_type"] == "code_started"
        for c in (103, 103, 108, 158, 105, 353): await tap(dev, c); await hass.async_block_till_done()
        assert hass.states.get(event).attributes["code"] == "upp upp vänster"
        assert await done() == ["KOD"]
        await tap(dev, 103); assert await done() == ["upp"]
        entry.runtime_data.code.start(0.2); await asyncio.sleep(0.4); await hass.async_block_till_done()
        assert hass.states.get(event).attributes["event_type"] == "code_cancelled"
        r = await hass.config_entries.options.async_init(entry.entry_id)
        r = await hass.config_entries.options.async_configure(r["flow_id"], {"next_step_id": "settings"})
        r = await hass.config_entries.options.async_configure(r["flow_id"], {"double_buttons": ["up"]})
        assert r["type"] == "create_entry"
        await hass.async_block_till_done()
        await hass.config_entries.async_unload(entry.entry_id)

async def test_digits_and_custom(hass, socket_enabled):
    from pytest_homeassistant_custom_component.common import MockConfigEntry
    dev = FakeDev(); served = []
    def find(a, n):
        if served: return []
        served.append(1); return [dev]
    async def batt(a): return 80
    assert await async_setup_component(hass, "http", {})
    with patch.object(remote_mod, "find_devices", find), patch.object(bluez, "battery", batt):
        entry = MockConfigEntry(domain=DOMAIN, unique_id=ADDR, data={"address": ADDR, "name": "R"})
        entry.add_to_hass(hass)
        assert await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done(); await asyncio.sleep(0.8)
        event = next(s.entity_id for s in hass.states.async_all() if s.entity_id.startswith("event."))
        calls = async_mock_service(hass, "test", "do")
        def act(v): return [{"action": "test.do", "data": {"v": v}}]
        def code(c, v): return {"alias": v, "use_blueprint": {"path": "navet_fjarr/kod.yaml", "input": {"remote": event, "code": c, "actions_to_run": act(v)}}}
        assert await async_setup_component(hass, "automation", {"automation": [
          {"alias": "a", "use_blueprint": {"path": "navet_fjarr/knappar.yaml", "input": {"remote": event,
             "digit_1_short": act("ett"), "custom_1_event": "key_240_short", "custom_1_action": act("egen")}}},
          code("1234", "tat"), code("1 2 3 4", "glest"), code("12", "fel")]})
        await hass.async_block_till_done()
        assert hass.states.get("automation.a").state == "on"
        async def done():
            await hass.async_block_till_done()
            got = sorted(c.data["v"] for c in calls); calls.clear(); return got
        await tap(dev, 2); assert await done() == ["ett"]
        await tap(dev, 240); assert await done() == ["egen"]
        entry.runtime_data.code.start()
        for c in (2, 3, 4, 5, 353): await tap(dev, c); await hass.async_block_till_done()
        assert await done() == ["glest", "tat"]
        await hass.config_entries.async_unload(entry.entry_id)

async def test_mapping_press_en(hass, socket_enabled, hass_ws_client):
    from pytest_homeassistant_custom_component.common import MockConfigEntry
    async def batt(a): return 80
    assert await async_setup_component(hass, "http", {})
    with patch.object(remote_mod, "find_devices", lambda a, n: []), patch.object(bluez, "battery", batt):
        entry = MockConfigEntry(domain=DOMAIN, unique_id=ADDR, data={"address": ADDR, "name": "R"})
        entry.add_to_hass(hass)
        assert await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()
        event = next(s.entity_id for s in hass.states.async_all() if s.entity_id.startswith("event."))
        calls = async_mock_service(hass, "test", "do")
        def act(v): return [{"action": "test.do", "data": {"v": v}, "target": {"entity_id": "light.a"}}]
        assert await async_setup_component(hass, "automation", {"automation": [
          {"alias": "a", "use_blueprint": {"path": "navet_fjarr/knappar.yaml", "input": {"remote": event, "player": "media_player.x",
              "ok_short": [{"choose": [{"conditions": [], "sequence": act("ok")}]}],
              "home_long": [{"action": "navet_fjarr.start_code", "target": {"entity_id": event}}]}}},
          {"alias": "e", "use_blueprint": {"path": "navet_fjarr/buttons_en.yaml", "input": {"remote": event, "netflix_short": act("en")}}},
          {"alias": "k", "use_blueprint": {"path": "navet_fjarr/code_en.yaml", "input": {"remote": event, "code": "up left 1", "actions_to_run": act("code")}}},
          {"alias": "s", "use_blueprint": {"path": "navet_fjarr/kod.yaml", "input": {"remote": event, "code": "Upp vänster 1", "actions_to_run": act("kod")}}}]})
        await hass.async_block_till_done()
        assert {x: hass.states.get(f"automation.{x}").state for x in "aeks"} == dict.fromkeys("aeks", "on")
        ws = await hass_ws_client(hass)
        await ws.send_json_auto_id({"type": "navet_fjarr/mapping", "entity_id": event})
        r = (await ws.receive_json())["result"]
        assert set(r["slots"]) >= {"ok_short", "home_long", "netflix_short", "volume_up_short", "volume_up_long", "mute_short"}, r
        assert r["slots"]["ok_short"][0] == {"service": "test.do", "entities": ["light.a"], "names": [], "alias": None}
        assert sorted(r["automations"]) == ["automation.a", "automation.e"]
        async def press(b, p="short"):
            await hass.services.async_call(DOMAIN, "press", {"entity_id": event, "button": b, "press": p}, blocking=True)
            await hass.async_block_till_done()
        await press("netflix"); assert [c.data["v"] for c in calls] == ["en"]; calls.clear()
        await press("home", "long")
        for b in ("up", "left", "digit_1", "ok"): await press(b)
        assert sorted(c.data["v"] for c in calls) == ["code", "kod"], calls
        await hass.config_entries.async_unload(entry.entry_id)


async def test_layers_learning_and_blueprints(hass, socket_enabled, hass_ws_client):
    from pytest_homeassistant_custom_component.common import MockConfigEntry
    dev = FakeDev(); served = []
    def find(a, n):
        if served: return []
        served.append(1); return [dev]
    async def batt(a): return 80
    assert await async_setup_component(hass, "http", {})
    with patch.object(remote_mod, "find_devices", find), patch.object(bluez, "battery", batt):
        entry = MockConfigEntry(domain=DOMAIN, unique_id=ADDR, data={"address": ADDR, "name": "R"},
                                options={"layers": ["Vardagsrum", "Sovrum"]})
        entry.add_to_hass(hass)
        assert await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done(); await asyncio.sleep(0.8)
        def eid(domain): return next(s.entity_id for s in hass.states.async_all() if s.entity_id.startswith(domain + "."))
        event, layer = eid("event"), eid("select")

        # learn an unknown button through the options flow
        async def flow(step):
            r = await hass.config_entries.options.async_init(entry.entry_id)
            return await hass.config_entries.options.async_configure(r["flow_id"], {"next_step_id": step})
        r = await flow("guide")
        assert "guide/index.html" in r["description_placeholders"]["link"]
        r = await hass.config_entries.options.async_configure(r["flow_id"], {})
        assert r["type"] == "menu"
        r = await flow("learn")
        r = await hass.config_entries.options.async_configure(r["flow_id"], {})
        assert r["errors"] == {"base": "nothing_pressed"}
        await tap(dev, 240)
        r = await hass.config_entries.options.async_configure(r["flow_id"], {})
        assert r["step_id"] == "name", r
        served.clear()
        r = await hass.config_entries.options.async_configure(r["flow_id"], {"name": 'Film "kväll"'})
        assert r["type"] == "create_entry"
        await hass.async_block_till_done(); await asyncio.sleep(0.8)

        calls = async_mock_service(hass, "test", "do")
        def act(v): return [{"action": "test.do", "data": {"v": v}}]
        def bp(alias, path, **inputs):
            return {"alias": alias, "use_blueprint": {"path": "navet_fjarr/" + path, "input": {"remote": event, **inputs}}}
        assert await async_setup_component(hass, "automation", {"automation": [
            bp("g", "knappar.yaml", learn_240_short=act("learned"),
               home_short=[{"action": "select.select_next", "target": {"entity_id": layer}}]),
            bp("v", "knappar.yaml", layer="vardagsrum", ok_short=None or act("vardag"), ok_double=act("x")),
            bp("s", "buttons_en.yaml", layer="Sovrum", ok_short=act("sov"), ok_double=act("x"), learn_240_long=act("en-learned")),
        ]})
        await hass.async_block_till_done()
        assert {x: hass.states.get(f"automation.{x}").state for x in "gvs"} == dict.fromkeys("gvs", "on")
        async def done():
            await asyncio.sleep(0.45); await hass.async_block_till_done()
            got = sorted(c.data["v"] for c in calls); calls.clear(); return got
        await tap(dev, 353); assert await done() == ["vardag"]
        await tap(dev, 240); assert await done() == ["learned"]
        ws = await hass_ws_client(hass)
        async def mapping():
            await ws.send_json_auto_id({"type": "navet_fjarr/mapping", "entity_id": event})
            return (await ws.receive_json())["result"]
        r = await mapping()
        assert r["layer"] == "Vardagsrum" and r["learned"] == {"learn_240": 'Film "kväll"'}
        assert {c["name"]: c["reason"] for c in r["checked"]} == {"g": "ok", "v": "ok", "s": "layer"}
        assert [i["service"] for i in r["slots"]["ok_short"]] == ["test.do"]
        await tap(dev, 172); await done()
        assert hass.states.get(layer).state == "Sovrum"
        await tap(dev, 353); assert await done() == ["sov"]
        await tap(dev, 240, 0.75); assert await done() == ["en-learned"]
        assert (await mapping())["layer"] == "Sovrum"

        entry.runtime_data.code.start()
        await tap(dev, 2); await hass.async_block_till_done()
        state = hass.states.get(event)
        assert state.attributes["event_type"] == "code_typing" and state.attributes["count"] == 1
        assert state.attributes.get("buttons") is None

        r = await flow("settings")
        r = await hass.config_entries.options.async_configure(r["flow_id"], {"layers": [], "forget": ["240"]})
        assert r["type"] == "create_entry", r
        await hass.async_block_till_done()
        assert hass.states.get(layer) is None and entry.options["learned"] == {}
        await hass.config_entries.async_unload(entry.entry_id)


async def test_gamepad_axes_and_blueprint(hass):
    from custom_components.navet_fjarr.blueprint_writer import install_blueprints
    from custom_components.navet_fjarr.axes import Axes
    from custom_components.navet_fjarr.remote import CodeEntry, PressDetector

    seen = []
    detector = PressDetector(lambda b, p, c: seen.append(f"{b}_{p}"))
    # generic Bluetooth pad (Xbox): right stick on Z/RZ, triggers on brake/gas
    pad = Axes(detector.key, {0: (0, 65535), 1: (0, 65535), 2: (0, 65535), 5: (0, 65535),
                              9: (0, 1023), 10: (0, 1023), 16: (-1, 1), 17: (-1, 1)})
    for axis, push, rest in ((0, 0, 32768), (1, 65535, 32768), (2, 65535, 32768), (10, 1023, 0),
                             (16, -1, 0), (17, -1, 0)):
        pad.absolute(axis, push)
        await asyncio.sleep(0)
        pad.absolute(axis, rest)
    assert seen == ["lstick_left_short", "lstick_down_short", "rstick_right_short",
                    "pad_lt_short", "left_short", "up_short"]
    assert pad.analog_triggers
    seen.clear()
    pad.absolute(0, 40000)  # small drift does nothing
    assert seen == []
    # PlayStation: right stick on RX/RY, triggers on Z/RZ
    ps = Axes(detector.key, {a: (0, 255) for a in range(6)})
    for axis in (3, 5):
        ps.absolute(axis, 255)
        await asyncio.sleep(0)
        ps.absolute(axis, 127 if axis == 3 else 0)
    assert seen == ["rstick_right_short", "pad_rt_short"]
    seen.clear()
    pad.relative(0, 40)  # mouse mode
    await asyncio.sleep(0.3)
    assert seen == ["lstick_right_short"]

    done = []
    code = CodeEntry(lambda event, value: done.append((event, value)))
    code.start()
    for button in ("pad_a", "pad_y", "pad_select", "lstick_up", "pad_start"):
        code.press(button, "short")
    assert done[-1] == ("code_entered", "a ls-upp")

    calls = async_mock_service(hass, "test", "do")
    hass.states.async_set("event.pad", "unknown")
    source = Path("custom_components/navet_fjarr/blueprints")
    target = Path(hass.config.path("blueprints/automation/navet_fjarr"))
    await hass.async_add_executor_job(install_blueprints, source, target, {"700": "Extra"})
    assert await async_setup_component(hass, "automation", {"automation": [
        {"alias": f"pad{n}", "use_blueprint": {"path": f"navet_fjarr/{n}", "input": {
            "remote": "event.pad", "lstick_up_short": [{"action": "test.do", "data": {"v": n}}],
            "learn_700_short": [{"action": "test.do", "data": {"v": "extra"}}]}}}
        for n in ("gamepad.yaml", "gamepad_en.yaml")]})
    await hass.async_block_till_done()
    for i, event in enumerate(("lstick_up_short", "learn_700_short")):
        hass.states.async_set("event.pad", f"t{i}", {"event_type": event})
        await hass.async_block_till_done()
    assert sorted(c.data["v"] for c in calls) == ["extra", "extra", "gamepad.yaml", "gamepad_en.yaml"]


async def test_own_buttons(hass, socket_enabled, hass_ws_client, hass_client, tmp_path):
    from pytest_homeassistant_custom_component.common import MockConfigEntry
    dev = FakeDev(); served = []
    def find(a, n):
        if served: return []
        served.append(1); return [dev]
    async def batt(a): return 80
    assert await async_setup_component(hass, "http", {})
    hass.config.config_dir = str(tmp_path)
    (tmp_path / "automations.yaml").write_text("[]")
    (tmp_path / "configuration.yaml").write_text("automation: !include automations.yaml\n")
    with patch.object(remote_mod, "find_devices", find), patch.object(bluez, "battery", batt):
        entry = MockConfigEntry(domain=DOMAIN, unique_id=ADDR, title="VR", data={"address": ADDR, "name": "VR"})
        entry.add_to_hass(hass)
        assert await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done(); await asyncio.sleep(0.8)
        assert await async_setup_component(hass, "automation", {"automation": []})
        assert await async_setup_component(hass, "config", {})
        event = next(s.entity_id for s in hass.states.async_all() if s.entity_id.startswith("event."))
        ws = await hass_ws_client(hass)
        async def call(kind, **data):
            await ws.send_json_auto_id({"type": f"navet_fjarr/{kind}", "entity_id": event, **data})
            r = await ws.receive_json(); assert r["success"], r
            return r["result"]
        before = hass.states.get(event).state
        await call("record", action="start")
        for code in (304, 999, 304, 353): await tap(dev, code)
        assert (await call("record", action="status"))["buttons"] == ["pad_a", "key_999", "ok"]
        assert (await call("record", action="stop"))["recording"] is False
        assert hass.states.get(event).state == before  # nothing ran during the test
        saved = await call("save_buttons", buttons=[
            {"id": "pad_a", "name": 'Lampa "kök": på', "double": True},
            {"id": "key_999", "name": "Fläkt"}])
        r = await call("mapping")
        assert r["names"]["key_999"] == "Fläkt" and r["custom"]["exists"] is False
        assert "pad_a" in r["double"]
        assert r["cards"] == ["remote"]
        hass.config_entries.async_update_entry(entry, options={**entry.options, "double_buttons": ["pad_a", "key_30"]})
        flow = await hass.config_entries.options.async_init(entry.entry_id)
        flow = await hass.config_entries.options.async_configure(flow["flow_id"], {"next_step_id": "settings"})
        served.clear()
        flow = await hass.config_entries.options.async_configure(flow["flow_id"], {"double_buttons": ["pad_a", "key_999", "key_30"], "cards": ["remote"]})
        assert flow["type"] == "create_entry", flow
        served.clear()
        await hass.async_block_till_done(); await asyncio.sleep(0.8)
        flow = await hass.config_entries.options.async_init(entry.entry_id)
        flow = await hass.config_entries.options.async_configure(flow["flow_id"], {"next_step_id": "settings"})
        served.clear()  # the reload opens the fake device again
        flow = await hass.config_entries.options.async_configure(flow["flow_id"], {"double_buttons": ["pad_a", "key_999"], "cards": ["onehand", "buttons"]})
        assert flow["type"] == "create_entry", flow
        await hass.async_block_till_done(); await asyncio.sleep(0.8)
        r = await call("mapping")
        assert r["cards"] == ["onehand", "buttons"] and r["names"]["key_999"] == "Fläkt"
        calls = async_mock_service(hass, "test", "do")
        def act(v): return [{"action": "test.do", "data": {"v": v}}]
        # the same request the card sends
        http = await hass_client()
        resp = await http.post("/api/config/automation/config/123", json={
            "alias": "mine", "description": "", "use_blueprint": {"path": saved["path"], "input": {
                "remote": event, "pad_a_short": act("a"), "pad_a_double": act("aa"), "key_999_short": act("f")}}})
        assert resp.status == 200, await resp.text()
        await hass.async_block_till_done()
        assert hass.states.get("automation.mine").state == "on"
        r = await call("mapping")
        assert r["custom"]["automation_id"] == "123"
        assert set(r["slots"]) == {"pad_a_short", "pad_a_double", "key_999_short"}
        async def done():
            await asyncio.sleep(0.45); await hass.async_block_till_done()
            got = [c.data["v"] for c in calls]; calls.clear(); return got
        await tap(dev, 304); assert await done() == ["a"]
        await tap(dev, 304); await tap(dev, 304); assert await done() == ["aa"]
        await tap(dev, 999); assert await done() == ["f"]
        # renaming keeps the chosen actions
        await call("save_buttons", buttons=[{"id": "pad_a", "name": "Ny"}, {"id": "key_999", "name": "Fläkt"}])
        await hass.async_block_till_done()
        assert hass.states.get("automation.mine").state == "on"
        await tap(dev, 304); assert await done() == ["a"]
        await hass.config_entries.async_unload(entry.entry_id)
