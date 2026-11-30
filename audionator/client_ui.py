CLIENT_HTML = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#091018">
  <link rel="icon" type="image/png" href="/PERRRYYYY.png">
  <title>Audionator</title>
  <style>
    :root {
      color-scheme: dark;
      font-family: "Segoe UI", Arial, sans-serif;
      background: #10110f;
      color: #f2f2e9;
      --panel: #191b17;
      --raised: #22241f;
      --border: #30332d;
      --muted: #9a9d92;
      --accent: #69e5e8;
      --accent-strong: #26d3d8;
      --orange: #f48643;
      --danger: #f08a82;
    }
    * { box-sizing: border-box; }
    body {
      min-width: 930px; min-height: 100vh; margin: 0;
      background: radial-gradient(ellipse at 75% -18%, #303a20 0, #10110f 48%);
    }
    button, input { font: inherit; }
    button { cursor: pointer; }
    .app-shell { display: grid; grid-template-columns: 220px minmax(0, 1fr); min-height: 100vh; }
    .sidebar {
      position: sticky; top: 0; height: 100vh; padding: 25px 14px 112px;
      border-right: 1px solid #ffffff0a; background: #141512e8;
      display: flex; flex-direction: column;
    }
    .brand { display: flex; align-items: center; gap: 11px; padding: 0 10px 31px; }
    .brand-mark {
      width: 50px; height: 50px; display: block;
      border: 1px solid #69e5e855; border-radius: 12px;
      overflow: hidden; background: #050a12;
      box-shadow: 0 0 20px #69e5e825;
    }
    .brand-mark img { width: 100%; height: 100%; display: block; object-fit: cover; }
    .brand-name { font-size: 18px; font-weight: 780; letter-spacing: -.5px; }
    .brand-caption { margin-top: 3px; color: var(--muted); font-size: 10px; }
    .nav-label { padding: 0 12px; margin: 0 0 8px; color: #74786d; font-size: 9px; font-weight: 800; letter-spacing: 1.1px; }
    .nav-list { display: grid; gap: 4px; }
    .nav-item {
      min-height: 43px; display: flex; align-items: center; gap: 12px;
      padding: 0 12px; border: 0; border-radius: 9px;
      background: transparent; color: #b6b9af; text-align: left;
      font-size: 12px; font-weight: 620;
    }
    .nav-item:hover { background: #ffffff09; color: #f2f2e9; }
    .nav-item.active { background: #292c24; color: var(--accent); }
    .nav-icon { width: 20px; color: currentColor; text-align: center; font-size: 16px; }
    .nav-count { margin-left: auto; color: #777b71; font-size: 10px; }
    .connection-dot { width: 9px; height: 9px; margin-left: auto; border-radius: 50%; background: var(--danger); box-shadow: 0 0 0 3px #f08a8218; }
    .connection-dot.connected { background: #83e38b; box-shadow: 0 0 0 3px #83e38b1c, 0 0 11px #83e38b77; }
    .connection-dot.connecting { background: #edc46f; box-shadow: 0 0 0 3px #edc46f1c; }
    .sidebar-bottom { margin-top: auto; padding: 14px 12px 0; border-top: 1px solid var(--border); }
    .network-note { color: #85897e; font-size: 10px; line-height: 1.5; }
    .main { min-width: 0; padding: 31px clamp(24px, 4vw, 58px) 140px; }
    .page { display: none; max-width: 1230px; margin: 0 auto; }
    .page.active { display: block; }
    .eyebrow { color: var(--accent); font-size: 9px; font-weight: 800; letter-spacing: 1.3px; }
    .page-title { margin: 7px 0 5px; font-size: 28px; letter-spacing: -.7px; }
    .page-subtitle { max-width: 720px; margin: 0; color: var(--muted); font-size: 12px; line-height: 1.6; }
    .page-head { margin: 0 0 23px; }
    .card { border: 1px solid var(--border); border-radius: 15px; background: #191b17ed; }
    .card-head { display: flex; align-items: center; justify-content: space-between; gap: 16px; padding: 17px 18px; }
    .card-head h2, .card-head h3 { margin: 0; font-size: 14px; }
    .counts { color: var(--muted); font-size: 10px; }
    .music-layout { display: grid; grid-template-columns: minmax(0, 1fr) 230px; gap: 15px; }
    .library-tools { display: flex; align-items: center; justify-content: space-between; padding: 0 18px 12px; gap: 12px; }
    .library-tools .hint { color: var(--muted); font-size: 10px; }
    .search {
      width: min(250px, 45%); height: 34px; padding: 7px 10px;
      border: 1px solid var(--border); border-radius: 8px; outline: none;
      background: #11120f; color: #f2f2e9; font-size: 11px;
    }
    .search:focus, .field input:focus { border-color: #839b44; box-shadow: 0 0 0 3px #d3f36b18; }
    .search:disabled { opacity: .5; }
    .media-list { max-height: 480px; overflow-y: auto; padding: 0 10px 10px; }
    .media-row { min-height: 58px; display: flex; align-items: center; gap: 12px; padding: 8px 8px; border-top: 1px solid #ffffff0b; }
    .media-row:hover { background: #ffffff06; }
    .media-icon {
      width: 38px; height: 38px; flex: 0 0 auto; display: grid; place-items: center;
      border-radius: 9px; background: linear-gradient(140deg, #313a25, #242620);
      color: var(--accent); font-size: 15px;
    }
    .media-meta { min-width: 0; flex: 1; }
    .media-title { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: 12px; }
    .media-detail { margin-top: 4px; color: var(--muted); font-size: 10px; }
    .button {
      min-height: 34px; border: 0; border-radius: 8px; padding: 0 13px;
      font-size: 10px; font-weight: 750; transition: background .15s, transform .15s;
    }
    .button:active { transform: translateY(1px); }
    .button.primary { background: var(--accent); color: #171912; }
    .button.primary:hover { background: #e0fa8a; }
    .button.secondary { background: #30332d; color: #f2f2e9; }
    .button.secondary:hover { background: #3a3e34; }
    .button:disabled { opacity: .48; cursor: default; }
    .music-aside { padding: 18px; overflow: hidden; }
    .music-aside h3 { margin: 0 0 8px; font-size: 13px; }
    .music-aside p { margin: 0; color: var(--muted); font-size: 11px; line-height: 1.6; }
    .mini-visualizer { display: flex; align-items: end; gap: 4px; height: 63px; margin: 18px 0; }
    .mini-visualizer i { width: 7px; height: var(--level); min-height: 8px; border-radius: 8px; background: linear-gradient(180deg, var(--accent), var(--accent-strong)); opacity: .75; transform-origin: bottom; }
    .mini-visualizer.playing i { animation: mini-equalize .7s ease-in-out infinite alternate; animation-delay: var(--delay); }
    @keyframes mini-equalize { from { transform: scaleY(.35); } to { transform: scaleY(1); } }
    .empty-state { padding: 54px 18px; text-align: center; color: var(--muted); font-size: 11px; line-height: 1.6; }
    .empty-state strong { display: block; margin-bottom: 5px; color: #e3e4dc; font-size: 13px; }
    .connect-card { max-width: 760px; padding: 21px; }
    .connect-fields { display: flex; align-items: end; gap: 10px; margin: 18px 0 13px; }
    .field { display: flex; flex-direction: column; gap: 6px; }
    .field.host { flex: 1; }
    .field.port { width: 100px; }
    .field label { color: var(--muted); font-size: 9px; font-weight: 800; letter-spacing: .8px; }
    .field input { height: 38px; padding: 8px 10px; border: 1px solid var(--border); border-radius: 8px; outline: none; background: #11120f; color: #f2f2e9; font-size: 11px; }
    .help-text { margin: 0; color: var(--muted); font-size: 10px; line-height: 1.6; }
    .connection-status { display: flex; align-items: center; gap: 9px; margin-top: 18px; padding: 12px; border: 1px solid var(--border); border-radius: 9px; color: var(--muted); font-size: 11px; }
    .connection-status .connection-dot { margin: 0; }
    .health-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 14px; }
    .health-metric { padding: 12px; border: 1px solid var(--border); border-radius: 9px; background: #11120f; }
    .health-label { color: var(--muted); font-size: 9px; font-weight: 800; letter-spacing: .8px; text-transform: uppercase; }
    .health-value { margin-top: 6px; font-size: 18px; font-weight: 650; letter-spacing: -.4px; }
    .details-toggle { width: 100%; margin-top: 12px; display: flex; align-items: center; justify-content: space-between; border: 1px solid var(--border); border-radius: 8px; background: #11120f; color: var(--muted); min-height: 38px; padding: 0 12px; font-size: 10px; font-weight: 750; }
    .details-toggle:hover { color: var(--accent); border-color: #69e5e855; }
    .details-toggle span:last-child { color: var(--accent); font-size: 14px; }
    .connection-history { margin-top: 10px; }
    .connection-history[hidden] { display: none; }
    .connection-history .graph-windows button { min-width: 52px; }
    .connection-history .graph-windows button[data-metric="latency"] { min-width: 64px; }
    .connection-history .download-chart { max-height: 220px; }
    [hidden] { display: none !important; }
    .field select { height: 38px; padding: 8px 10px; border: 1px solid var(--border); border-radius: 8px; outline: none; background: #11120f; color: #f2f2e9; font-size: 11px; }
    .traffic-controls { display: flex; align-items: end; flex-wrap: wrap; gap: 10px; margin: 18px 0 13px; }
    .traffic-controls .field.count { width: 130px; }
    .traffic-controls .field.target { flex: 1; min-width: 240px; }
    .traffic-actions { display: flex; gap: 10px; }
    #congestion-slider { width: 100%; margin-top: 8px; }
    .video-layout { display: grid; grid-template-columns: minmax(0, 1fr) 285px; align-items: start; gap: 16px; }
    .video-layout.session-member { grid-template-columns: minmax(320px, 560px) minmax(220px, 285px); max-width: 860px; }
    .video-main, .up-next { min-width: 0; }
    .video-stage { position: relative; overflow: hidden; border: 1px solid var(--border); border-radius: 13px; background: #050605; aspect-ratio: 16 / 9; }
    .video-stage video { display: block; width: 100%; height: 100%; object-fit: contain; background: #050605; }
    .video-placeholder { position: absolute; inset: 0; display: grid; place-content: center; justify-items: center; gap: 9px; color: var(--muted); text-align: center; font-size: 11px; }
    .video-placeholder .play-mark { width: 48px; height: 48px; display: grid; place-items: center; border-radius: 50%; background: #d3f36b20; color: var(--accent); font-size: 19px; }
    .video-title { margin: 14px 0 6px; font-size: 17px; line-height: 1.4; overflow-wrap: anywhere; }
    .video-status { color: var(--muted); font-size: 10px; }
    .video-transport { position: absolute; left: 0; right: 0; bottom: 0; z-index: 2; display: flex; align-items: center; gap: 10px; padding: 24px 14px 10px; background: linear-gradient(transparent, #000000cc); color: #f2f2e9; font-size: 10px; transition: opacity .25s; }
    .video-stage.controls-hidden .video-transport { opacity: 0; pointer-events: none; }
    .video-stage.controls-hidden { cursor: none; }
    .video-transport button { flex: 0 0 auto; width: 30px; height: 30px; border: 0; border-radius: 50%; background: #ffffff24; color: #f2f2e9; font-size: 11px; cursor: pointer; }
    .video-transport button:disabled { opacity: .35; cursor: default; }
    .video-timeline { position: relative; flex: 1; height: 16px; display: flex; align-items: center; cursor: pointer; touch-action: none; }
    .video-track { position: relative; width: 100%; height: 4px; border-radius: 2px; background: #ffffff33; overflow: hidden; transition: height .1s ease; }
    .video-timeline:hover .video-track, .video-timeline.scrubbing .video-track { height: 6px; }
    .video-buffered { position: absolute; inset: 0; }
    .video-played { position: absolute; left: 0; top: 0; bottom: 0; }
    .video-buffered i { position: absolute; top: 0; bottom: 0; background: #ffffff80; }
    .video-played { width: 0; background: var(--accent); }
    .video-thumb { position: absolute; top: 50%; left: 0; width: 13px; height: 13px; margin: -6.5px 0 0 -6.5px; border-radius: 50%; background: var(--accent); opacity: 0; transform: scale(.5); transition: opacity .1s, transform .1s; pointer-events: none; }
    .video-timeline:hover .video-thumb, .video-timeline.scrubbing .video-thumb { opacity: 1; transform: scale(1); }
    .video-hover-time { position: absolute; bottom: 20px; left: 0; transform: translateX(-50%); padding: 3px 6px; border-radius: 4px; background: #000000dd; color: #f2f2e9; white-space: nowrap; opacity: 0; pointer-events: none; transition: opacity .1s; }
    .video-timeline:hover .video-hover-time, .video-timeline.scrubbing .video-hover-time { opacity: 1; }
    .video-time { flex: 0 0 auto; min-width: 84px; text-align: right; font-variant-numeric: tabular-nums; }
    .video-controls { display: flex; align-items: center; flex-wrap: wrap; gap: 12px; margin-top: 9px; color: var(--muted); font-size: 10px; }
    .video-controls select { font: inherit; color: inherit; background: #ffffff10; border: 1px solid var(--border); border-radius: 7px; padding: 3px 6px; margin-left: 6px; }
    .download-graph { margin-top: 16px; padding: 14px; border: 1px solid var(--border); border-radius: 11px; background: var(--panel); }
    .graph-head { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
    .graph-windows { display: flex; gap: 4px; }
    .graph-windows button { min-width: 38px; height: 24px; border: 0; border-radius: 6px; background: #ffffff10; color: var(--muted); font-size: 10px; font-weight: 700; cursor: pointer; }
    .graph-windows button.active { background: var(--accent); color: #171912; }
    .download-chart { display: block; width: 100%; height: auto; margin-top: 10px; }
    .chart-grid { stroke: #30332d; stroke-width: 1; }
    .chart-line { fill: none; stroke: var(--accent); stroke-width: 2; stroke-linejoin: round; }
    .chart-label { fill: var(--muted); font-size: 10px; }
    .graph-foot { display: flex; justify-content: space-between; margin-top: 6px; color: var(--muted); font-size: 10px; font-variant-numeric: tabular-nums; }
    .up-next { overflow: hidden; }
    .up-next .card-head { padding-bottom: 11px; }
    .up-next .media-list { max-height: 550px; padding-top: 0; }
    .up-next .media-row { gap: 8px; padding: 8px 5px; }
    .up-next .media-icon { width: 31px; height: 31px; font-size: 12px; }
    .up-next .media-title { font-size: 10px; }
    .up-next .media-detail { font-size: 9px; }
    .up-next .button { min-height: 29px; padding: 0 8px; font-size: 9px; }
    .settings-grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 14px; max-width: 850px; }
    .settings-card { padding: 18px; }
    .settings-card h2 { margin: 0 0 9px; font-size: 13px; }
    .settings-card p { margin: 0; color: var(--muted); font-size: 11px; line-height: 1.6; overflow-wrap: anywhere; }
    .settings-card .button { margin-top: 14px; }
    .macd-card { grid-column: 1 / -1; border-color: #6b302d; }
    .button.macd-button { margin-top: 14px; background: #c93636; color: #fff; }
    .button.macd-button:hover { background: #e14848; }
    .macd-warning { display: none; margin-top: 14px; color: #ffaaa3; font-size: 12px; font-weight: 750; }
    .macd-warning.visible { display: block; }
    .macd-reveal { display: grid; grid-template-columns: minmax(180px, 320px) minmax(200px, 1fr); align-items: center; gap: 18px; margin-top: 16px; }
    .macd-reveal[hidden] { display: none; }
    .macd-photo { display: block; width: 100%; max-height: 320px; object-fit: cover; border: 1px solid var(--border); border-radius: 12px; }
    .macd-reveal h3 { margin: 0 0 7px; font-size: 16px; }
    .macd-reveal p { margin: 0 0 13px; color: var(--muted); font-size: 11px; line-height: 1.6; }
    .macd-file { display: block; max-width: 100%; color: var(--muted); font-size: 10px; }
    .macd-audio { display: block; width: 100%; margin-top: 12px; }
    @media (max-width: 760px) { .macd-reveal { grid-template-columns: 1fr; } }
    .session-layout { display: grid; grid-template-columns: minmax(320px, 1.3fr) minmax(280px, .7fr); gap: 16px; max-width: 980px; }
    .session-player-card { padding: 16px; }
    .session-player-slot { min-height: 180px; }
    .session-player-slot:empty { display: grid; place-items: center; border: 1px solid var(--border); border-radius: 10px; background: #11120f; color: var(--muted); font-size: 11px; }
    .session-player-slot:empty::before { content: "Waiting for the host"; }
    .session-player-slot .video-stage { max-width: 640px; margin: 0 auto; }
    .video-stage.session-mini { max-width: 640px; aspect-ratio: 16 / 9; }
    .session-audio-art { height: 180px; display: grid; place-items: center; border: 1px solid var(--border); border-radius: 10px; background: linear-gradient(145deg, #116276, #153b4d 58%, #10202b); color: var(--accent); font-size: 42px; }
    .session-details { display: grid; align-content: start; gap: 12px; }
    .session-info-card { padding: 16px; }
    .session-info-card h2 { margin: 0 0 8px; font-size: 14px; }
    .session-playback-title { font-size: 18px; line-height: 1.35; overflow-wrap: anywhere; }
    .session-playback-state { margin-top: 6px; color: var(--muted); font-size: 11px; }
    .session-member-lock { margin-top: 12px; color: var(--orange); font-size: 10px; }
    .session-actions { display: flex; gap: 8px; margin-top: 14px; }
    .account-card { max-width: 600px; display: flex; gap: 16px; padding: 22px; }
    .avatar { width: 55px; height: 55px; flex: 0 0 auto; display: grid; place-items: center; border-radius: 50%; background: #153b4d; color: var(--accent); font-size: 21px; font-weight: 800; }
    .account-card h2 { margin: 2px 0 7px; font-size: 15px; }
    .account-card p { margin: 0; color: var(--muted); font-size: 11px; line-height: 1.6; }
    .audio-dock {
      position: fixed; z-index: 5; left: 220px; right: 0; bottom: 0;
      min-height: 88px; border-top: 1px solid var(--border);
      background: #171813f5; backdrop-filter: blur(14px);
    }
    .audio-inner { max-width: 1500px; min-height: 88px; margin: 0 auto; padding: 10px 24px; display: grid; grid-template-columns: minmax(170px, 1fr) minmax(260px, 1.45fr) minmax(120px, 1fr); align-items: center; gap: 18px; }
    .audio-track { display: flex; min-width: 0; align-items: center; gap: 11px; }
    .cover-art { width: 48px; height: 48px; flex: 0 0 auto; display: grid; place-items: center; overflow: hidden; border-radius: 7px; background: linear-gradient(145deg, #116276, #153b4d 58%, #10202b); color: var(--accent); font-size: 19px; box-shadow: inset 0 0 0 1px #69e5e822; }
    .audio-info { min-width: 0; }
    .audio-info strong { display: block; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: 11px; }
    .audio-info span { display: block; margin-top: 4px; color: var(--muted); font-size: 9px; }
    .visualizer { height: 34px; display: flex; align-items: center; justify-content: center; gap: 3px; opacity: .28; }
    .visualizer span { width: 3px; height: var(--level); min-height: 4px; border-radius: 5px; background: var(--accent); transform: scaleY(.35); transform-origin: center; }
    .visualizer.playing { opacity: 1; }
    .visualizer.playing span { animation: equalize .58s ease-in-out infinite alternate; animation-delay: var(--delay); }
    @keyframes equalize { from { transform: scaleY(.25); } to { transform: scaleY(1); } }
    .audio-controls { min-width: 0; display: grid; grid-template-columns: 35px minmax(0, 1fr); align-items: center; gap: 7px 10px; }
    .play-button { width: 33px; height: 33px; grid-row: 1 / span 2; border: 0; border-radius: 50%; background: var(--accent); color: #171912; font-size: 13px; font-weight: 850; }
    .timeline-row { display: flex; align-items: center; gap: 8px; }
    .timeline { width: 100%; margin: 0; accent-color: var(--accent); }
    .volume-control { display: flex; align-items: center; gap: 5px; color: var(--muted); }
    .volume-control span { width: 13px; text-align: center; font-size: 11px; }
    .volume-slider { width: 72px; margin: 0; accent-color: var(--accent); cursor: pointer; }
    .video-volume-slider { width: 64px; }
    .audio-time { min-width: 29px; color: var(--muted); text-align: center; font-size: 9px; }
    .dock-action { justify-self: end; }
    .status-line { min-height: 16px; margin-top: 10px; color: var(--muted); font-size: 10px; }
    .status-line.error { color: var(--danger); }
    .boot-overlay {
      position: fixed; z-index: 1000; inset: 0; display: grid; place-items: center;
      background: #091018; opacity: 1; visibility: visible;
      transition: opacity .55s ease, visibility 0s linear .55s;
    }
    .boot-overlay.done { opacity: 0; visibility: hidden; }
    .boot-mark {
      width: 112px; height: 112px; overflow: hidden;
      border: 1px solid #69e5e855; border-radius: 24px;
      background: #050a12; box-shadow: 0 18px 55px #26d3d833, 0 0 30px #69e5e81c;
      animation: boot-logo 1.15s cubic-bezier(.2,.75,.25,1) both;
    }
    .boot-mark img { width: 100%; height: 100%; display: block; object-fit: cover; }
    @keyframes boot-logo {
      0% { opacity: 0; transform: scale(.82); filter: brightness(.7); }
      38% { opacity: 1; transform: scale(1.04); filter: brightness(1.12); }
      100% { opacity: 1; transform: scale(1); filter: brightness(1); }
    }
    @media (prefers-reduced-motion: reduce) {
      .boot-overlay { transition: opacity .15s ease, visibility 0s linear .15s; }
      .boot-mark { animation: none; }
    }
    @media (max-width: 1100px) {
      .app-shell { grid-template-columns: 190px minmax(0, 1fr); }
      .audio-dock { left: 190px; }
      .sidebar { padding-left: 10px; padding-right: 10px; }
      .music-layout { grid-template-columns: minmax(0, 1fr) 180px; }
      .video-layout { grid-template-columns: minmax(0, 1fr) 250px; }
    }
    @media (max-width: 980px) {
      .app-shell { grid-template-columns: 170px minmax(0, 1fr); }
      .audio-dock { left: 170px; }
      .music-layout { grid-template-columns: 1fr; }
      .music-aside { display: none; }
      .video-layout { grid-template-columns: 1fr; }
      .up-next .media-list { max-height: 220px; }
      .audio-inner { grid-template-columns: minmax(130px, .8fr) minmax(230px, 1.4fr) 30px; gap: 10px; }
      .dock-action { display: none; }
    }
  </style>
</head>
<body>
  <div id="boot-overlay" class="boot-overlay" aria-label="Audionator loading">
    <div class="boot-mark"><img src="/PERRRYYYY.png" alt="Audionator"></div>
  </div>
  <div class="app-shell">
    <aside class="sidebar">
      <div class="brand">
        <div class="brand-mark"><img src="/PERRRYYYY.png" alt="Audionator logo"></div>
        <div><div class="brand-name">Audionator</div><div class="brand-caption">YOUR SHARED SPACE</div></div>
      </div>
      <div class="nav-label">LIBRARY</div>
      <nav class="nav-list" aria-label="Main navigation">
        <button class="nav-item" data-view="music"><span class="nav-icon">♫</span><span>Music</span><span id="music-count" class="nav-count">—</span></button>
        <button class="nav-item" data-view="videos"><span class="nav-icon">▣</span><span>Videos</span><span id="video-count" class="nav-count">—</span></button>
        <button class="nav-item" data-view="session"><span class="nav-icon">◉</span><span>Listening session</span></button>
      </nav>
      <div class="nav-label" style="margin-top:27px">APP</div>
      <nav class="nav-list" aria-label="App navigation">
        <button class="nav-item active" data-view="connect"><span class="nav-icon">⌁</span><span>Connect</span><span id="connection-dot" class="connection-dot" role="img" aria-label="Disconnected"></span></button>
        <button class="nav-item" data-view="settings"><span class="nav-icon">⚙</span><span>Settings</span></button>
        <button class="nav-item" data-view="account"><span class="nav-icon">◉</span><span>Account</span></button>
        <button class="nav-item developer-only" data-view="developer" hidden><span class="nav-icon">{ }</span><span>Developer</span></button>
      </nav>
      <div class="sidebar-bottom">
        <div class="network-note">Media streams directly from your server over your local network.</div>
      </div>
    </aside>

    <main class="main">
      <section id="page-music" class="page">
        <div class="page-head">
          <div class="eyebrow">YOUR MUSIC</div>
          <h1 class="page-title">Listen together</h1>
          <p class="page-subtitle">Choose a track from the shared library. Audionator receives it securely over your local network, then plays it here.</p>
        </div>
        <div class="music-layout">
          <section class="card">
            <div class="card-head"><h2>Shared music</h2><span id="audio-counts" class="counts">Connect to browse</span></div>
            <div class="library-tools">
              <span class="hint">MP3 audio</span>
              <input id="audio-search" class="search" type="search" placeholder="Find a track" aria-label="Search music" disabled>
            </div>
            <div id="audio-list" class="media-list" aria-live="polite">
              <div class="empty-state"><strong>Your music will show up here</strong>Connect to the server to browse its library.</div>
            </div>
          </section>
          <aside class="card music-aside">
            <h3>Now in your room</h3>
            <p id="music-server-note">Connect to a server to see its shared collection.</p>
            <div id="mini-visualizer" class="mini-visualizer" aria-hidden="true"></div>
            <p>Original MP3 files are received without re-encoding. Use the player below to pause or seek.</p>
          </aside>
        </div>
      </section>

      <section id="page-videos" class="page">
        <div class="page-head">
          <div class="eyebrow">WATCH TOGETHER</div>
          <h1 class="page-title">Videos</h1>
          <p class="page-subtitle">Pick a video to watch in the player. It starts after a short buffer and can pause briefly if the connection needs to catch up.</p>
        </div>
        <div class="video-layout">
          <section class="video-main">
            <div id="video-stage" class="video-stage">
              <video id="video-player" playsinline></video>
              <div id="video-placeholder" class="video-placeholder">
                <div class="play-mark">▶</div><strong>Choose a video to start watching</strong>
                <span>Your video plays right here in Audionator.</span>
              </div>
              <div id="video-transport" class="video-transport">
                <button id="video-toggle" type="button" disabled aria-label="Play or pause">▶</button>
                <div id="video-timeline" class="video-timeline">
                  <div class="video-track"><div id="video-buffered" class="video-buffered"></div><div id="video-played" class="video-played"></div></div>
                  <div id="video-thumb" class="video-thumb"></div>
                  <div id="video-hover-time" class="video-hover-time"></div>
                </div>
                <span id="video-time" class="video-time">0:00 / 0:00</span>
                <label class="volume-control" title="Video volume"><span aria-hidden="true">🔊</span><input id="video-volume" class="volume-slider video-volume-slider" type="range" min="0" max="100" value="100" aria-label="Video volume"></label>
                <button id="video-fullscreen" type="button" disabled aria-label="Fullscreen">⛶</button>
              </div>
            </div>
            <div class="section-heading">
              <div><h2 id="video-title" class="video-title">Pick something from Up next</h2><div id="video-status" class="video-status">Videos stream over reliable UDP from your server.</div><div class="video-controls"><label>Quality<select id="video-quality" aria-label="Video quality" disabled><option value="auto">Auto</option></select></label><span id="video-traffic">Traffic: —</span></div></div>
              <button id="close-video" class="button secondary" style="display:none">Close player</button>
            </div>
            <div class="download-graph">
              <div class="graph-head">
                <div class="eyebrow">DOWNLOAD SPEED</div>
                <div id="graph-windows" class="graph-windows" role="group" aria-label="Graph time window">
                  <button type="button" data-seconds="30">30s</button><button type="button" class="active" data-seconds="60">1m</button><button type="button" data-seconds="120">2m</button><button type="button" data-seconds="300">5m</button><button type="button" data-seconds="600">10m</button><button type="button" data-seconds="1800">30m</button><button type="button" data-seconds="3600">1h</button>
                </div>
              </div>
              <svg id="download-chart" class="download-chart" viewBox="0 0 640 170" role="img" aria-label="Download speed over time"></svg>
              <div class="graph-foot"><span id="graph-now">Now: —</span><span id="graph-peak">Peak: —</span></div>
            </div>
          </section>
          <aside class="card up-next">
            <div class="card-head"><h3>Up next</h3><span id="video-counts" class="counts">—</span></div>
            <div class="library-tools"><input id="video-search" class="search" type="search" placeholder="Search videos" aria-label="Search videos" disabled></div>
            <div id="video-list" class="media-list" aria-live="polite">
              <div class="empty-state"><strong>No videos loaded</strong>Connect to browse MP4s on the server.</div>
            </div>
          </aside>
        </div>
      </section>

      <section id="page-connect" class="page active">
        <div class="page-head">
          <div class="eyebrow">YOUR LISTENING ROOM</div>
          <h1 class="page-title">Connect to a server</h1>
          <p class="page-subtitle">Connect to the computer that has the shared music and videos.</p>
        </div>
        <section class="card connect-card">
          <div class="connect-fields">
            <div class="field host"><label for="server-host">SERVER IP ADDRESS</label><input id="server-host" type="text" placeholder="Example: 192.168.1.25" autocomplete="off"></div>
            <div class="field port"><label for="server-port">PORT</label><input id="server-port" type="number" value="5005" min="1" max="65535"></div>
            <button id="connect-button" class="button primary">Connect</button>
          </div>
          <p class="help-text">On the server computer, run <b>ipconfig</b> to find its IPv4 address. Use 127.0.0.1 only when the app and server are on the same computer. Both devices need to be on the same local network.</p>
          <div class="connection-status"><span id="connection-status-dot" class="connection-dot" aria-hidden="true"></span><span id="connection-status-text">Not connected</span></div>
          <div id="status-line" class="status-line">Connect to browse the shared library.</div>
        </section>
        <section class="card connect-card">
          <div class="eyebrow">LISTENING SESSION</div>
          <p id="session-summary" class="help-text">Not in a session. Create one, or join with a code from the host.</p>
          <div class="connect-fields">
            <div class="field host"><label for="session-code">SESSION CODE</label><input id="session-code" type="text" maxlength="8" placeholder="Example: K7QM" autocomplete="off"></div>
            <button id="join-session-button" class="button secondary" disabled>Join</button>
            <button id="create-session-button" class="button primary" disabled>New session</button>
            <button id="leave-session-button" class="button secondary" style="display: none">Leave</button>
          </div>
        </section>
        <section class="card connect-card">
          <div class="eyebrow">CONNECTION HEALTH</div>
          <div class="health-grid">
            <div class="health-metric"><div class="health-label">Average latency</div><div id="health-average" class="health-value">—</div></div>
            <div class="health-metric"><div class="health-label">Maximum latency</div><div id="health-maximum" class="health-value">—</div></div>
            <div class="health-metric"><div class="health-label">Packet loss</div><div id="health-loss" class="health-value">—</div></div>
            <div class="health-metric"><div class="health-label">Latency samples</div><div id="health-samples" class="health-value">—</div></div>
          </div>
          <button id="connection-details-toggle" class="details-toggle" type="button" aria-expanded="false" aria-controls="connection-history"><span>Show more details</span><span aria-hidden="true">+</span></button>
          <div id="connection-history" class="connection-history download-graph" hidden>
            <div class="graph-head">
              <div id="connection-metrics" class="graph-windows" role="group" aria-label="Connection metric">
                <button type="button" class="active" data-metric="latency">Latency</button><button type="button" data-metric="loss">Packet loss</button><button type="button" data-metric="download">Download</button>
              </div>
              <div id="connection-windows" class="graph-windows" role="group" aria-label="Connection history time window">
                <button type="button" data-seconds="30">30s</button><button type="button" class="active" data-seconds="60">1m</button><button type="button" data-seconds="120">2m</button><button type="button" data-seconds="300">5m</button><button type="button" data-seconds="600">10m</button><button type="button" data-seconds="1800">30m</button><button type="button" data-seconds="3600">1h</button>
              </div>
            </div>
            <svg id="connection-chart" class="download-chart" viewBox="0 0 640 170" role="img" aria-label="Connection history over time"></svg>
            <div class="graph-foot"><span id="connection-current">Now: —</span><span id="connection-peak">Peak: —</span></div>
          </div>
        </section>
      </section>

      <section id="page-session" class="page">
        <div class="page-head">
          <div class="eyebrow">SHARED PLAYBACK</div>
          <h1 class="page-title">Listening session</h1>
          <p class="page-subtitle" id="session-page-summary">Create or join a session to mirror the host.</p>
        </div>
        <div class="session-layout">
          <section class="card session-player-card">
            <div id="session-player-slot" class="session-player-slot"></div>
          </section>
          <aside class="session-details">
            <section class="card session-info-card">
              <div class="eyebrow" id="session-role-label">NO SESSION</div>
              <h2 id="session-playback-title" class="session-playback-title">Waiting for media</h2>
              <div id="session-playback-state" class="session-playback-state">The host will choose what plays.</div>
              <div id="session-member-lock" class="session-member-lock" hidden>Member controls are locked to the host.</div>
              <div class="session-actions">
                <button id="session-open-music" class="button secondary" type="button">Open Music</button>
                <button id="session-open-video" class="button secondary" type="button">Open Video</button>
              </div>
            </section>
            <section class="card session-info-card">
              <h2>Session controls</h2>
              <p id="session-page-members" class="help-text">No members connected.</p>
              <button id="session-page-leave" class="button secondary" type="button" hidden>Leave session</button>
            </section>
          </aside>
        </div>
      </section>

      <section id="page-settings" class="page">
        <div class="page-head"><div class="eyebrow">PREFERENCES</div><h1 class="page-title">Settings</h1><p class="page-subtitle">Connection and storage details for this device.</p></div>
        <div class="settings-grid">
          <section class="card settings-card"><h2>Server connection</h2><p id="settings-server">Not connected. Connect to the computer hosting your library.</p><button class="button secondary" data-open-connect>Connection settings</button></section>
          <section class="card settings-card"><h2>Received music</h2><p id="settings-storage">MP3 tracks you receive are stored on this device.</p><button id="settings-open-folder" class="button secondary">Open received folder</button></section>
          <section class="card settings-card"><h2>Video playback</h2><p>Videos play inside this window using your system's WebView2 media support. The local player bridge is only available on this device.</p></section>
          <section class="card settings-card"><h2>Network</h2><p>Audionator uses UDP port 5005 on your local network. For your safety, use it only on a trusted network.</p></section>
          <section class="card settings-card"><h2>Developer mode</h2><p id="settings-developer">Off. Turn on to show developer tools for demos and stress tests.</p><button id="settings-developer-toggle" class="button secondary">Turn on developer mode</button><button id="settings-open-developer" class="button primary" hidden>Open developer tools</button></section>
          <section class="card settings-card macd-card">
            <h2>Mac-D</h2>
            <p>A button with a couple of very clear warnings before it does anything.</p>
            <button id="macd-button" class="button macd-button" type="button">Mac-D</button>
            <div id="macd-warning" class="macd-warning" role="status">I warned you.</div>
            <div id="macd-reveal" class="macd-reveal" hidden>
              <img class="macd-photo" src="/MAC_D.jpg" alt="Mac-D">
              <div>
                <h3>The Mac-D</h3>
                <p>Choose an MP3 you have saved locally to play the rave music. The track is played from your computer and is not included in the app download.</p>
                <input id="macd-audio-file" class="macd-file" type="file" accept=".mp3,audio/mpeg">
                <audio id="macd-audio" class="macd-audio" controls loop></audio>
                <p id="macd-audio-status" class="help-text">Select your local rave track to start the music.</p>
              </div>
            </div>
          </section>
        </div>
      </section>

      <section id="page-account" class="page">
        <div class="page-head"><div class="eyebrow">PROFILE</div><h1 class="page-title">Account</h1><p class="page-subtitle">Your current Audionator profile.</p></div>
        <section class="card account-card">
          <div class="avatar">G</div>
          <div><h2>Guest listener</h2><p>This local-network version does not use online accounts or sign-in. Your connection is made directly to the server you choose.</p></div>
        </section>
      </section>
      <section id="page-developer" class="page">
        <div class="page-head"><div class="eyebrow">DEVELOPER</div><h1 class="page-title">Developer tools</h1><p class="page-subtitle">Tools for demos and stress tests. The traffic simulator sends real network traffic to the server you are connected to.</p></div>
        <section class="card connect-card">
          <div class="eyebrow">TRAFFIC SIMULATOR</div>
          <p class="help-text">Each simulated client is a separate receiver on this computer. Choose idle connections to hold heartbeats only, or a track for every client to download in a loop.</p>
          <div class="traffic-controls">
            <div class="field count"><label for="traffic-count">CLIENTS</label><input id="traffic-count" type="number" min="1" max="50" value="5"></div>
            <div class="field target"><label for="traffic-target">TRAFFIC</label><select id="traffic-target"><option value="">Idle connections (heartbeats only)</option></select></div>
          </div>
          <div class="traffic-actions">
            <button id="traffic-start" class="button primary">Start traffic</button>
            <button id="traffic-stop" class="button secondary" disabled>Stop traffic</button>
          </div>
          <div class="health-grid">
            <div class="health-metric"><div class="health-label">Connected clients</div><div id="traffic-connected" class="health-value">—</div></div>
            <div class="health-metric"><div class="health-label">Completed downloads</div><div id="traffic-completed" class="health-value">—</div></div>
            <div class="health-metric"><div class="health-label">Failed requests</div><div id="traffic-failed" class="health-value">—</div></div>
            <div class="health-metric"><div class="health-label">Throughput</div><div id="traffic-throughput" class="health-value">—</div></div>
          </div>
          <p id="traffic-note" class="help-text" style="margin-top:12px"></p>
        </section>
        <section class="card connect-card">
          <div class="eyebrow">CONGESTION SIMULATOR</div>
          <p class="help-text">Limits video to a share of a simulated 10 Mb/s link. Nothing extra is sent over the network, so the laptop stays light. When the share drops below a level's bitrate, Auto quality steps down.</p>
          <div class="field"><label for="congestion-slider">CONGESTION <span id="congestion-value">0% · 10.0 Mb/s available</span></label><input id="congestion-slider" type="range" min="0" max="95" step="1" value="0" aria-label="Simulated congestion"></div>
          <p class="help-text" style="margin-top:12px">Applies to the video that is playing and to videos opened next. Audio is not limited.</p>
        </section>
      </section>
    </main>
  </div>

  <footer class="audio-dock">
    <div class="audio-inner">
      <div class="audio-track">
        <div class="cover-art">♫</div>
        <div class="audio-info"><strong id="audio-title">Nothing playing</strong><span id="audio-subtitle">Choose a track from Music</span></div>
        <div id="visualizer" class="visualizer" aria-hidden="true">
          <span style="--level:40%;--delay:-.2s"></span><span style="--level:70%;--delay:-.4s"></span><span style="--level:52%;--delay:-.1s"></span><span style="--level:88%;--delay:-.5s"></span><span style="--level:63%;--delay:-.3s"></span><span style="--level:36%;--delay:-.15s"></span><span style="--level:78%;--delay:-.45s"></span><span style="--level:48%;--delay:-.25s"></span><span style="--level:95%;--delay:-.35s"></span><span style="--level:56%;--delay:-.12s"></span><span style="--level:72%;--delay:-.38s"></span><span style="--level:42%;--delay:-.22s"></span>
        </div>
      </div>
      <div class="audio-controls">
        <button id="audio-toggle" class="play-button" title="Play or pause" disabled>▶</button>
        <div class="timeline-row">
          <span id="audio-elapsed" class="audio-time">0:00</span>
          <input id="audio-timeline" class="timeline" type="range" min="0" max="0" value="0" step="0.1" disabled aria-label="Audio position">
          <span id="audio-duration" class="audio-time">0:00</span>
          <label class="volume-control" title="Audio volume"><span aria-hidden="true">🔊</span><input id="audio-volume" class="volume-slider" type="range" min="0" max="100" value="100" aria-label="Audio volume"></label>
        </div>
      </div>
      <div class="dock-action"><button id="open-folder" class="button secondary">Open received folder</button></div>
    </div>
  </footer>

  <script>
    const apiReady = new Promise(resolve => {
      if (window.pywebview && window.pywebview.api) resolve();
      else window.addEventListener("pywebviewready", resolve, { once: true });
    });
    const state = {
      files: { audio: [], video: [] }, view: "connect", connected: false, session: null, sessionPlayback: null, sessionVideoName: "",
      lastMessage: "", listKeys: { audio: "", video: "" }, trafficTargets: "", congestionLinkBps: 0
    };
    const $ = id => document.getElementById(id);
    const formatTime = seconds => {
      const total = Math.max(0, Math.floor(Number(seconds) || 0));
      return `${Math.floor(total / 60)}:${String(total % 60).padStart(2, "0")}`;
    };
    const formatSize = bytes => {
      const size = Number(bytes) || 0;
      return size < 1048576 ? `${Math.round(size / 1024)} KB` : `${(size / 1048576).toFixed(1)} MB`;
    };
    function showStatus(message, isError = false) {
      $("status-line").textContent = message || "";
      $("status-line").classList.toggle("error", isError);
      $("connection-status-text").textContent = message || (state.connected ? "Connected" : "Not connected");
    }
    function navigate(view) {
      state.view = view;
      document.querySelectorAll(".page").forEach(page => page.classList.toggle("active", page.id === `page-${view}`));
      document.querySelectorAll(".nav-item").forEach(button => button.classList.toggle("active", button.dataset.view === view));
      syncSessionVideoPlacement();
    }
    let videoStageHome = null;
    function syncSessionVideoPlacement() {
      const stage = $("video-stage");
      if (!stage) return;
      if (!videoStageHome) videoStageHome = stage.parentElement;
      if (state.view === "session" && state.sessionPlayback && state.sessionPlayback.media === "video") {
        $("session-player-slot").replaceChildren(stage);
        stage.classList.add("session-mini");
      } else {
        stage.classList.remove("session-mini");
        if (videoStageHome && stage.parentElement !== videoStageHome) videoStageHome.appendChild(stage);
      }
    }
    function renderSessionPlayback(session) {
      state.session = session;
      state.sessionPlayback = session.playback || { media: null, name: null, playing: false, position: 0 };
      const playback = state.sessionPlayback;
      const slot = $("session-player-slot");
      const title = $("session-playback-title");
      const status = $("session-playback-state");
      syncSessionVideoPlacement();
      if (!session.code) {
        if (!slot.contains($("video-stage"))) slot.replaceChildren();
        title.textContent = "Waiting for media";
        status.textContent = "Create or join a session to mirror the host.";
      } else if (playback.media === "audio") {
        syncSessionVideoPlacement();
        slot.replaceChildren();
        slot.innerHTML = `<div class="session-audio-art">♫</div>`;
        title.textContent = playback.name || "Shared audio";
        status.textContent = `${playback.playing ? "Playing" : "Paused"} · ${formatTime(playback.position || 0)} elapsed`;
      } else if (playback.media === "video") {
        title.textContent = playback.name || "Shared video";
        status.textContent = playback.playing ? "Host is playing" : "Host is paused";
      } else {
        syncSessionVideoPlacement();
        if (!slot.contains($("video-stage"))) slot.replaceChildren();
        title.textContent = "Waiting for media";
        status.textContent = "The host has not chosen media yet.";
      }
      syncSessionVideoPlacement();
    }
    function setDeveloperMode(enabled) {
      document.querySelectorAll(".developer-only").forEach(element => { element.hidden = !enabled; });
      $("settings-developer").textContent = enabled
        ? "On. Open developer tools below, or from the sidebar."
        : "Off. Turn on to show developer tools for demos and stress tests.";
      $("settings-developer-toggle").textContent = enabled ? "Turn off developer mode" : "Turn on developer mode";
      $("settings-open-developer").hidden = !enabled;
      $("settings-developer-toggle").dataset.enabled = String(enabled);
      if (!enabled && state.view === "developer") navigate("settings");
    }
    function renderTraffic(current) {
      const tracks = current.files.audio;
      const targets = tracks.map(item => item.name).join("\\n");
      if (targets !== state.trafficTargets) {
        state.trafficTargets = targets;
        const select = $("traffic-target");
        const chosen = select.value;
        select.replaceChildren(
          new Option("Idle connections (heartbeats only)", ""),
          ...tracks.map(item => new Option(`Download: ${item.name}`, item.name))
        );
        select.value = tracks.some(item => item.name === chosen) ? chosen : "";
      }
      const traffic = current.traffic;
      const running = Boolean(traffic && traffic.running);
      $("traffic-start").disabled = running || !current.connected;
      $("traffic-stop").disabled = !running;
      $("traffic-connected").textContent = traffic ? `${traffic.connected} of ${traffic.clients}` : "—";
      $("traffic-completed").textContent = traffic ? String(traffic.completed) : "—";
      $("traffic-failed").textContent = traffic ? String(traffic.failed) : "—";
      $("traffic-throughput").textContent = traffic ? `${formatSize(traffic.bytes_per_second)}/s` : "—";
      $("traffic-note").textContent = traffic && traffic.last_error ? `Last problem: ${traffic.last_error}` : "";
    }
    function congestionLabel(percent, linkBps) {
      const available = linkBps * (100 - percent) / 100 / 1000000;
      return `${percent}% · ${available.toFixed(1)} Mb/s available`;
    }
    function renderCongestion(congestion) {
      const slider = $("congestion-slider");
      state.congestionLinkBps = congestion.link_bps;
      if (document.activeElement !== slider) slider.value = String(congestion.percent);
      $("congestion-value").textContent = congestionLabel(Number.parseInt(slider.value, 10), congestion.link_bps);
    }
    function renderList(type) {
      const list = $(type === "audio" ? "audio-list" : "video-list");
      const search = $(type === "audio" ? "audio-search" : "video-search");
      const files = state.files[type] || [];
      const query = search.value.trim().toLowerCase();
      const key = JSON.stringify([state.connected, query, files]);
      if (key === state.listKeys[type]) return;
      state.listKeys[type] = key;
      list.replaceChildren();
      if (!state.connected) {
        list.innerHTML = `<div class="empty-state"><strong>${type === "audio" ? "Your music" : "Your videos"} will show up here</strong>Connect to the server to browse its library.</div>`;
        return;
      }
      const filtered = files.filter(item => item.name.toLowerCase().includes(query));
      if (!filtered.length) {
        const title = files.length ? "No matches" : `No ${type === "audio" ? "MP3 audio" : "MP4 videos"} found`;
        const hint = files.length ? "Try another search." : `Add files to the server's ${type === "audio" ? "music" : "videos"} folder.`;
        list.innerHTML = `<div class="empty-state"><strong>${title}</strong>${hint}</div>`;
        return;
      }
      for (const item of filtered) {
        const row = document.createElement("div");
        row.className = "media-row";
        const icon = document.createElement("div");
        icon.className = "media-icon";
        icon.textContent = type === "audio" ? "♫" : "▶";
        const meta = document.createElement("div");
        meta.className = "media-meta";
        const title = document.createElement("div");
        title.className = "media-title";
        title.textContent = item.name;
        const detail = document.createElement("div");
        detail.className = "media-detail";
        detail.textContent = formatSize(item.size);
        meta.append(title, detail);
        const play = document.createElement("button");
        play.className = "button secondary";
        play.textContent = type === "audio" ? "Play" : "Watch";
        play.addEventListener("click", () => openMedia(item, type));
        row.append(icon, meta, play);
        list.append(row);
      }
    }
    function renderLists() {
      renderList("audio");
      renderList("video");
    }
    async function connect() {
      await apiReady;
      const host = $("server-host").value.trim();
      const port = Number($("server-port").value);
      if (!host) { showStatus("Enter the server computer's IP address.", true); $("server-host").focus(); return; }
      if (!Number.isInteger(port) || port < 1 || port > 65535) { showStatus("Enter a port between 1 and 65535.", true); $("server-port").focus(); return; }
      $("connect-button").disabled = true;
      $("connect-button").textContent = "Connecting…";
      showStatus("Contacting the server…");
      try {
        const result = await window.pywebview.api.connect(host, port);
        if (!result.ok) {
          $("connect-button").disabled = false;
          $("connect-button").textContent = "Try again";
          showStatus(result.message, true);
          return;
        }
      } catch (error) {
        $("connect-button").disabled = false;
        $("connect-button").textContent = "Try again";
        showStatus(`Could not contact the server: ${error.message || error}`, true);
      }
    }
    async function openMedia(item, type) {
      await apiReady;
      if (type === "video") {
        navigate("videos");
        $("video-title").textContent = item.name;
        $("video-status").textContent = "Opening the video…";
        $("video-placeholder").style.display = "none";
        $("close-video").style.display = "";
        try {
          const result = await window.pywebview.api.play_video(item.name);
          if (!result.ok) {
            $("video-status").textContent = result.message;
            $("video-placeholder").style.display = "grid";
            $("close-video").style.display = "none";
            showStatus(result.message, true);
            return;
          }
          await startVideoPlayer();
        } catch (error) {
          $("video-status").textContent = `Could not open video: ${error.message || error}`;
          $("video-placeholder").style.display = "grid";
          $("close-video").style.display = "none";
          showStatus($("video-status").textContent, true);
        }
      } else {
        navigate("music");
        try {
          const result = await window.pywebview.api.receive_audio(item.name);
          if (result.ok) showStatus(`Receiving ${item.name}…`);
          else showStatus(result.message, true);
        } catch (error) {
          showStatus(`Could not request audio: ${error.message || error}`, true);
        }
      }
    }
    async function refreshState() {
      await apiReady;
      try {
        const current = await window.pywebview.api.get_state();
        const wasConnected = state.connected;
        state.connected = current.connected;
        state.files = current.files;
        const dot = $("connection-dot");
        const statusDot = $("connection-status-dot");
        for (const indicator of [dot, statusDot]) {
          indicator.classList.toggle("connected", current.connected);
          indicator.classList.toggle("connecting", current.connecting);
          indicator.setAttribute("aria-label", current.connected ? "Connected" : current.connecting ? "Connecting" : "Disconnected");
        }
        const ping = current.latency.average_ms === null ? "" : ` · Ping ${current.latency.average_ms} ms avg, ${current.latency.max_ms} ms max`;
        const loss = current.loss.percent === null ? "" : ` · Loss ${current.loss.percent}%`;
        $("connection-status-text").textContent = current.connected
          ? `Connected to ${current.server.host}:${current.server.port}${ping}${loss}`
          : current.connecting ? "Contacting server…" : current.message;
        $("connect-button").disabled = current.connecting;
        $("connect-button").textContent = current.connecting ? "Connecting…" : current.connected ? "Refresh library" : "Connect";
        const session = current.session;
        $("session-summary").textContent = session.code
          ? `In session ${session.code} · ${session.members} listening`
          : "Not in a session. Create one, or join with a code from the host.";
        const measured = (value, unit) => current.connected && value !== null ? `${value}${unit}` : "—";
        $("health-average").textContent = measured(current.latency.average_ms, " ms");
        $("health-maximum").textContent = measured(current.latency.max_ms, " ms");
        $("health-loss").textContent = measured(current.loss.percent, "%");
        $("health-samples").textContent = current.connected ? String(current.latency.samples) : "—";
        $("leave-session-button").style.display = session.code ? "" : "none";
        $("session-page-leave").hidden = !session.code;
        $("session-page-summary").textContent = session.code
          ? `Session ${session.code} · ${session.members} listening`
          : "Create or join a session to mirror the host.";
        $("session-role-label").textContent = !session.code ? "NO SESSION" : session.is_host ? "HOST" : "MEMBER";
        $("session-page-members").textContent = session.code ? `${session.members} listening in this session.` : "No members connected.";
        $("session-member-lock").hidden = !(session.code && !session.is_host);
        renderSessionPlayback(session);
        if (session.code && !session.is_host && session.playback && session.playback.media === "video") {
          const name = session.playback.name;
          if (name && state.sessionVideoName !== name) {
            state.sessionVideoName = name;
            window.pywebview.api.play_video(name)
              .then(result => { if (result.ok) startVideoPlayer(); else showStatus(result.message, true); })
              .catch(error => showStatus(error.message || String(error), true));
          }
        }
        $("create-session-button").disabled = !current.connected;
        $("join-session-button").disabled = !current.connected;
        $("audio-search").disabled = !current.connected;
        $("video-search").disabled = !current.connected;
        $("music-count").textContent = current.connected ? String(current.files.audio.length) : "—";
        $("video-count").textContent = current.connected ? String(current.files.video.length) : "—";
        $("audio-counts").textContent = current.connected ? `${current.files.audio.length} tracks` : "Connect to browse";
        $("video-counts").textContent = current.connected ? `${current.files.video.length} videos` : "—";
        $("music-server-note").textContent = current.connected
          ? `Connected to ${current.server.host}. ${current.files.audio.length} tracks are ready to explore.`
          : "Connect to a server to see its shared collection.";
        $("settings-server").textContent = current.connected
          ? `Connected to ${current.server.host}:${current.server.port}.`
          : "Not connected. Connect to the computer hosting your library.";
        $("settings-storage").textContent = current.download_directory;
        setDeveloperMode(current.developer_mode);
        renderTraffic(current);
        renderCongestion(current.congestion);
        $("visualizer").classList.toggle("playing", current.audio.playing);
        $("mini-visualizer").classList.toggle("playing", current.audio.playing);
        $("close-video").style.display = current.video.active ? "" : "none";
        $("audio-title").textContent = current.audio.name || "Nothing playing";
        $("audio-subtitle").textContent = current.audio.subtitle;
        const sessionLocked = Boolean(session.code && !session.is_host);
        $("audio-toggle").disabled = !current.audio.ready || sessionLocked;
        $("audio-toggle").textContent = current.audio.playing ? "Ⅱ" : "▶";
        $("audio-timeline").disabled = !current.audio.seekable || sessionLocked;
        $("video-toggle").disabled = sessionLocked;
        $("video-timeline").setAttribute("aria-disabled", String(sessionLocked));
        $("video-quality").disabled = sessionLocked;
        document.querySelector(".video-layout").classList.toggle("session-member", sessionLocked);
        $("audio-timeline").max = String(current.audio.duration || 0);
        $("audio-timeline").value = String(current.audio.position || 0);
        $("audio-elapsed").textContent = formatTime(current.audio.position);
        $("audio-duration").textContent = formatTime(current.audio.duration);
        if (current.video.status) $("video-status").textContent = current.video.status;
        updateVideoSession(current.video);
        if (current.message !== state.lastMessage) {
          showStatus(current.message, current.error);
          state.lastMessage = current.message;
        }
        if (!wasConnected && current.connected && state.view === "connect") navigate("music");
        renderLists();
      } catch (error) {
        showStatus(`Could not refresh the app: ${error.message || error}`, true);
      }
    }
    document.querySelectorAll(".nav-item").forEach(button => button.addEventListener("click", () => navigate(button.dataset.view)));
    document.querySelectorAll("[data-open-connect]").forEach(button => button.addEventListener("click", () => navigate("connect")));
    $("connect-button").addEventListener("click", connect);
    $("server-host").addEventListener("keydown", event => { if (event.key === "Enter") connect(); });
    async function sessionAction(request) {
      await apiReady;
      try {
        const result = await request();
        if (!result.ok) showStatus(result.message, true);
      } catch (error) {
        showStatus(`Session request failed: ${error.message || error}`, true);
      }
    }
    $("create-session-button").addEventListener("click", () => sessionAction(() => window.pywebview.api.create_session()));
    $("join-session-button").addEventListener("click", () => sessionAction(() => window.pywebview.api.join_session($("session-code").value)));
    $("session-code").addEventListener("keydown", event => { if (event.key === "Enter") sessionAction(() => window.pywebview.api.join_session($("session-code").value)); });
    $("leave-session-button").addEventListener("click", () => sessionAction(() => window.pywebview.api.leave_session()));
    $("server-port").addEventListener("keydown", event => { if (event.key === "Enter") connect(); });
    $("audio-search").addEventListener("input", () => renderList("audio"));
    $("video-search").addEventListener("input", () => renderList("video"));
    $("audio-toggle").addEventListener("click", async () => {
      await apiReady;
      try { await window.pywebview.api.toggle_audio(); }
      catch (error) { showStatus(`Playback control failed: ${error.message || error}`, true); }
    });
    $("audio-timeline").addEventListener("change", async event => {
      await apiReady;
      try { await window.pywebview.api.seek(Number(event.target.value)); }
      catch (error) { showStatus(`Could not seek: ${error.message || error}`, true); }
    });
    $("audio-volume").addEventListener("input", async event => {
      await apiReady;
      const volume = Number(event.target.value) / 100;
      try { await window.pywebview.api.set_audio_volume(volume); }
      catch (error) { showStatus(`Could not change volume: ${error.message || error}`, true); }
    });
    $("open-folder").addEventListener("click", async () => {
      await apiReady;
      try {
        const result = await window.pywebview.api.open_download_folder();
        if (!result.ok) showStatus(result.message, true);
      } catch (error) { showStatus(`Could not open folder: ${error.message || error}`, true); }
    });
    $("settings-open-folder").addEventListener("click", async () => {
      await apiReady;
      try {
        const result = await window.pywebview.api.open_download_folder();
        if (!result.ok) showStatus(result.message, true);
      } catch (error) { showStatus(`Could not open folder: ${error.message || error}`, true); }
    });
    $("macd-button").addEventListener("click", () => {
      if (!window.confirm("Are you sure?")) return;
      if (!window.confirm("Are you absolutely positive you want to click this button?")) return;
      const warning = $("macd-warning");
      warning.classList.add("visible");
      window.setTimeout(() => {
        $("macd-reveal").hidden = false;
        $("macd-reveal").scrollIntoView({ behavior: "smooth", block: "nearest" });
      }, 900);
    });
    let macdAudioUrl = null;
    $("macd-audio-file").addEventListener("change", event => {
      const file = event.target.files && event.target.files[0];
      if (!file) return;
      if (!file.name.toLowerCase().endsWith(".mp3")) {
        $("macd-audio-status").textContent = "Choose an MP3 file.";
        return;
      }
      if (macdAudioUrl) URL.revokeObjectURL(macdAudioUrl);
      macdAudioUrl = URL.createObjectURL(file);
      const audio = $("macd-audio");
      audio.src = macdAudioUrl;
      audio.load();
      audio.play()
        .then(() => { $("macd-audio-status").textContent = `Playing ${file.name}`; })
        .catch(() => { $("macd-audio-status").textContent = `${file.name} is ready. Press Play to start the music.`; });
    });
    window.addEventListener("beforeunload", () => {
      if (macdAudioUrl) URL.revokeObjectURL(macdAudioUrl);
    });
    $("settings-developer-toggle").addEventListener("click", async event => {
      await apiReady;
      const enabled = event.currentTarget.dataset.enabled !== "true";
      try {
        const result = await window.pywebview.api.set_developer_mode(enabled);
        if (!result.ok) showStatus(result.message, true);
      } catch (error) { showStatus(`Could not change developer mode: ${error.message || error}`, true); }
    });
    $("settings-open-developer").addEventListener("click", () => navigate("developer"));
    $("traffic-start").addEventListener("click", async () => {
      await apiReady;
      const count = Number.parseInt($("traffic-count").value, 10);
      try {
        const result = await window.pywebview.api.start_traffic(count, $("traffic-target").value || null);
        if (!result.ok) showStatus(result.message, true);
      } catch (error) { showStatus(`Could not start traffic: ${error.message || error}`, true); }
    });
    $("traffic-stop").addEventListener("click", async () => {
      await apiReady;
      try {
        const result = await window.pywebview.api.stop_traffic();
        if (!result.ok) showStatus(result.message, true);
      } catch (error) { showStatus(`Could not stop traffic: ${error.message || error}`, true); }
    });
    $("congestion-slider").addEventListener("input", event => {
      $("congestion-value").textContent = congestionLabel(Number.parseInt(event.target.value, 10), state.congestionLinkBps);
    });
    $("congestion-slider").addEventListener("change", async event => {
      await apiReady;
      try {
        const result = await window.pywebview.api.set_congestion(Number.parseInt(event.target.value, 10));
        if (!result.ok) showStatus(result.message, true);
      } catch (error) { showStatus(`Could not set congestion: ${error.message || error}`, true); }
    });
    $("close-video").addEventListener("click", async () => {
      stopVideoPlayer();
      const player = $("video-player");
      player.pause();
      player.removeAttribute("src");
      player.load();
      $("video-placeholder").style.display = "grid";
      $("video-title").textContent = "Pick something from Up next";
      $("video-status").textContent = "Videos stream over reliable UDP from your server.";
      setTransportEnabled(false);
      updateVideoTimeline();
      await apiReady;
      try { await window.pywebview.api.close_video(); }
      catch (error) { showStatus(`Could not close the video: ${error.message || error}`, true); }
    });
    const VIDEO_AHEAD_SECONDS = 20;
    const VIDEO_KEEP_BEHIND_SECONDS = 30;
    const videoRun = { id: 0, controller: null, mediaSource: null, sourceBuffer: null, objectUrl: null, info: null, index: 0, level: null, restarting: false, restartAt: -1 };

    function sleep(ms) { return new Promise(resolve => setTimeout(resolve, ms)); }

    function bufferOperation(sourceBuffer, operation) {
      return new Promise((resolve, reject) => {
        const cleanup = () => {
          sourceBuffer.removeEventListener("updateend", done);
          sourceBuffer.removeEventListener("error", failed);
        };
        const done = () => { cleanup(); resolve(); };
        const failed = () => { cleanup(); reject(new Error("The browser rejected part of the video.")); };
        sourceBuffer.addEventListener("updateend", done);
        sourceBuffer.addEventListener("error", failed);
        try { operation(); } catch (error) { cleanup(); reject(error); }
      });
    }

    function whenIdle(sourceBuffer) {
      if (!sourceBuffer.updating) return Promise.resolve();
      return new Promise(resolve => sourceBuffer.addEventListener("updateend", resolve, { once: true }));
    }

    function secondsBufferedAhead(sourceBuffer, time) {
      const ranges = sourceBuffer.buffered;
      if (!ranges.length) return 0;
      return Math.max(0, ranges.end(ranges.length - 1) - time);
    }

    function isTimeBuffered(time) {
      const player = $("video-player");
      for (let i = 0; i < player.buffered.length; i++) {
        if (time >= player.buffered.start(i) - 0.1 && time <= player.buffered.end(i) + 0.1) return true;
      }
      return false;
    }

    function showVideoError(message) {
      $("video-status").textContent = message;
      showStatus(message, true);
    }

    function setVideoQualityOptions(info) {
      const options = ['<option value="auto">Auto</option>'];
      for (const level of info.levels) options.push(`<option value="${level.id}">${level.id}</option>`);
      const select = $("video-quality");
      select.innerHTML = options.join("");
      select.value = info.mode || "auto";
      select.disabled = false;
    }

    function updateVideoSession(video) {
      const info = video.session;
      const select = $("video-quality");
      if (!info || info.status !== "ready") {
        $("video-traffic").textContent = "Traffic: —";
        return;
      }
      if (select.options.length && select.value !== info.mode) select.value = info.mode;
      const mode = info.mode === "auto" ? "Auto" : "Manual";
      const level = info.level ? ` · ${info.level}` : "";
      $("video-traffic").textContent = `Quality ${mode}${level} · Traffic ${(info.traffic_bps / 1000000).toFixed(2)} Mb/s`;
    }

    function stopVideoPlayer() {
      videoRun.id += 1;
      clearInterval(timelineTimer);
      timelineTimer = null;
      pendingSeek = null;
      if (videoRun.controller) videoRun.controller.abort();
      if (videoRun.objectUrl) URL.revokeObjectURL(videoRun.objectUrl);
      Object.assign(videoRun, { controller: null, mediaSource: null, sourceBuffer: null, objectUrl: null, info: null, index: 0, level: null, restarting: false, restartAt: -1 });
    }

    async function waitForVideoManifest(runId) {
      while (runId === videoRun.id) {
        const response = await fetch("/video/manifest", { cache: "no-store" });
        if (!response.ok) throw new Error(await response.text());
        const info = await response.json();
        if (info.status === "ready") return info;
        if (info.status === "error") throw new Error(info.message);
        $("video-status").textContent = info.message || "Preparing the video on the server…";
        await sleep(500);
      }
      throw new Error("The video was closed.");
    }

    async function startVideoPlayer() {
      stopVideoPlayer();
      const runId = videoRun.id;
      const alive = () => runId === videoRun.id;
      const player = $("video-player");
      $("video-quality").disabled = true;
      try {
        const info = await waitForVideoManifest(runId);
        if (!alive()) return;
        const mime = `video/mp4; codecs="${info.codecs}"`;
        if (!window.MediaSource || !MediaSource.isTypeSupported(mime)) {
          throw new Error("This Windows WebView2 build cannot play the video's codecs.");
        }
        const mediaSource = new MediaSource();
        const opened = new Promise(resolve => mediaSource.addEventListener("sourceopen", resolve, { once: true }));
        const objectUrl = URL.createObjectURL(mediaSource);
        Object.assign(videoRun, { mediaSource, objectUrl, info });
        player.src = objectUrl;
        await opened;
        if (!alive()) return;
        mediaSource.duration = info.duration;
        setTransportEnabled(true);
        const sourceBuffer = mediaSource.addSourceBuffer(mime);
        sourceBuffer.mode = "sequence";
        Object.assign(videoRun, { sourceBuffer, controller: new AbortController(), index: 0, level: null });
        setVideoQualityOptions(info);
        $("video-status").textContent = "Buffering…";
        pumpVideoSegments(runId);
        clearInterval(timelineTimer);
        timelineTimer = setInterval(updateVideoTimeline, 250);
        player.play().catch(() => {
          $("video-status").textContent = "Ready. Use the player controls to start playback.";
        });
      } catch (error) {
        if (alive()) showVideoError(`Could not play this video: ${error.message || error}`);
      }
    }

    async function pumpVideoSegments(runId) {
      const alive = () => runId === videoRun.id;
      const player = $("video-player");
      const { info, sourceBuffer, controller, mediaSource } = videoRun;
      try {
        while (alive() && videoRun.index < info.segment_count) {
          if (secondsBufferedAhead(sourceBuffer, player.currentTime) >= VIDEO_AHEAD_SECONDS) {
            await sleep(400);
            continue;
          }
          const keepFrom = player.currentTime - VIDEO_KEEP_BEHIND_SECONDS;
          if (keepFrom > 0 && sourceBuffer.buffered.length && sourceBuffer.buffered.start(0) < keepFrom) {
            await bufferOperation(sourceBuffer, () => sourceBuffer.remove(0, keepFrom));
            if (!alive()) return;
          }
          const index = videoRun.index;
          const ahead = secondsBufferedAhead(sourceBuffer, player.currentTime).toFixed(2);
          const response = await fetch(`/video/segment/${index}?buffer=${ahead}`, { cache: "no-store", signal: controller.signal });
          if (!response.ok) throw new Error(await response.text());
          const level = response.headers.get("X-Video-Level");
          const bytes = await response.arrayBuffer();
          if (!alive()) return;
          if (level !== videoRun.level) {
            const initResponse = await fetch(`/video/init/${level}`, { cache: "no-store", signal: controller.signal });
            if (!initResponse.ok) throw new Error(await initResponse.text());
            const init = await initResponse.arrayBuffer();
            if (!alive()) return;
            await bufferOperation(sourceBuffer, () => sourceBuffer.appendBuffer(init));
            if (!alive()) return;
            videoRun.level = level;
          }
          sourceBuffer.timestampOffset = index * info.segment_seconds;
          await bufferOperation(sourceBuffer, () => sourceBuffer.appendBuffer(bytes));
          if (!alive()) return;
          videoRun.index = index + 1;
        }
        if (alive() && mediaSource.readyState === "open") {
          await whenIdle(sourceBuffer);
          mediaSource.endOfStream();
        }
      } catch (error) {
        if (alive() && error.name !== "AbortError") showVideoError(`Playback stopped: ${error.message || error}`);
      }
    }

    async function restartVideoAt(seconds) {
      const { info, sourceBuffer } = videoRun;
      if (!info || !sourceBuffer) return;
      if (videoRun.controller) videoRun.controller.abort();
      videoRun.id += 1;
      const runId = videoRun.id;
      videoRun.controller = new AbortController();
      videoRun.restarting = true;
      videoRun.restartAt = seconds;
      const player = $("video-player");
      try {
        await whenIdle(sourceBuffer);
        if (sourceBuffer.buffered.length) await bufferOperation(sourceBuffer, () => sourceBuffer.remove(0, Infinity));
        videoRun.index = Math.min(info.segment_count - 1, Math.max(0, Math.floor(seconds / info.segment_seconds)));
        videoRun.level = null;
        player.currentTime = seconds;
      } catch (error) {
        if (runId === videoRun.id) showVideoError(`Could not seek: ${error.message || error}`);
        return;
      } finally {
        videoRun.restarting = false;
      }
      pumpVideoSegments(runId);
    }

    function onVideoSeeking() {
      const player = $("video-player");
      if (!videoRun.sourceBuffer || videoRun.restarting) return;
      if (Math.abs(player.currentTime - videoRun.restartAt) < 0.25) return;
      if (isTimeBuffered(player.currentTime)) return;
      restartVideoAt(player.currentTime);
    }

    let scrubTime = null;
    let pendingSeek = null;
    let controlsTimer = null;
    let timelineTimer = null;

    function setTransportEnabled(enabled) {
      $("video-toggle").disabled = !enabled;
      $("video-fullscreen").disabled = !enabled;
    }

    function showHoverTime(event, time) {
     
      const rect = $("video-timeline").getBoundingClientRect();
      $("video-hover-time").style.left = `${event.clientX - rect.left}px`;
      $("video-hover-time").textContent = formatTime(time);
    }

    function scheduleControlsHide() {
      clearTimeout(controlsTimer);
      controlsTimer = setTimeout(() => {
        if (!$("video-player").paused && scrubTime === null && !$("video-stage").matches(":hover")) {
          $("video-stage").classList.add("controls-hidden");
        }
      }, 2500);
    }

    function wakeControls() {
      $("video-stage").classList.remove("controls-hidden");
      scheduleControlsHide();
    }

    function updateVideoTimeline() {
      const player = $("video-player");
      const duration = videoRun.info && videoRun.info.duration > 0 ? videoRun.info.duration : 0;
      const hasSource = Boolean(player.currentSrc) && duration > 0;
      const shown = hasSource ? Math.min(duration, scrubTime ?? pendingSeek ?? player.currentTime) : 0;
      const percent = value => (duration > 0 ? `${Math.min(100, Math.max(0, 100 * value / duration)).toFixed(2)}%` : "0%");
      let buffered = "";
      if (hasSource) {
        for (let i = 0; i < player.buffered.length; i++) {
          const start = player.buffered.start(i);
          buffered += `<i style="left:${percent(start)};width:${percent(player.buffered.end(i) - start)}"></i>`;
        }
      }
      $("video-buffered").innerHTML = buffered;
      $("video-played").style.width = percent(shown);
      $("video-thumb").style.left = percent(shown);
      $("video-time").textContent = hasSource ? `${formatTime(shown)} / ${formatTime(duration)}` : "0:00 / 0:00";
      $("video-toggle").textContent = player.paused ? "▶" : "❚❚";
      const session = state.session;
      if (session && session.code) {
        const playback = state.sessionPlayback;
        if (!session.is_host && playback && playback.media === "video") {
          if (Math.abs(player.currentTime - (playback.position || 0)) > 2 && player.currentSrc) player.currentTime = playback.position || 0;
          if (playback.playing && player.paused) player.play().catch(() => {});
          if (!playback.playing && !player.paused) player.pause();
        }
      }
    }

    function togglePlayback() {
      const session = state.session;
      if (session && session.code && !session.is_host) return;
      const player = $("video-player");
      if (!player.currentSrc) return;
      if (player.paused) player.play().catch(() => {});
      else player.pause();
      if (session && session.code && session.is_host) {
        window.pywebview.api.set_session_playback({ media: "video", name: videoRun.info ? $("video-title").textContent : "", playing: player.paused ? false : true, position: player.currentTime });
      }
    }

    function timeAtPointer(event) {
      const duration = videoRun.info ? videoRun.info.duration : 0;
      if (!$("video-player").currentSrc || !(duration > 0)) return null;
      const rect = $("video-timeline").getBoundingClientRect();
      const fraction = Math.min(1, Math.max(0, (event.clientX - rect.left) / rect.width));
      return fraction * duration;
    }

    $("video-toggle").addEventListener("click", togglePlayback);
    $("video-player").addEventListener("click", togglePlayback);
    $("video-volume").addEventListener("input", event => {
      $("video-player").volume = Number(event.target.value) / 100;
    });
    $("video-fullscreen").addEventListener("click", () => {
      if (document.fullscreenElement) document.exitFullscreen();
      else document.querySelector(".video-stage").requestFullscreen().catch(() => {});
    });
    $("video-timeline").addEventListener("pointerdown", event => {
      if (state.session && state.session.code && !state.session.is_host) return;
      scrubTime = timeAtPointer(event);
      if (scrubTime === null) return;
      $("video-timeline").setPointerCapture(event.pointerId);
      $("video-timeline").classList.add("scrubbing");
      updateVideoTimeline();
    });
    $("video-timeline").addEventListener("pointermove", event => {
      const time = timeAtPointer(event);
      if (time === null) return;
      showHoverTime(event, time);
      if (scrubTime === null) return;
      scrubTime = time;
      updateVideoTimeline();
    });
    $("video-timeline").addEventListener("pointerup", () => {
      if (scrubTime === null) return;
      const target = scrubTime;
      scrubTime = null;
      $("video-timeline").classList.remove("scrubbing");
      pendingSeek = target;
      $("video-player").currentTime = target;
      const session = state.session;
      if (session && session.code && session.is_host) {
        window.pywebview.api.set_session_playback({ media: "video", name: $("video-title").textContent, playing: !$("video-player").paused, position: target });
      }
      updateVideoTimeline();
    });
    $("video-timeline").addEventListener("pointercancel", () => {
      scrubTime = null;
      $("video-timeline").classList.remove("scrubbing");
      updateVideoTimeline();
    });
    $("video-stage").addEventListener("pointermove", wakeControls);
    $("video-stage").addEventListener("pointerdown", wakeControls);
    $("video-stage").addEventListener("pointerleave", scheduleControlsHide);
    $("video-player").addEventListener("play", wakeControls);
    $("video-player").addEventListener("pause", wakeControls);
    $("video-player").addEventListener("seeked", () => { pendingSeek = null; });
    $("video-player").addEventListener("emptied", () => { pendingSeek = null; });
    for (const eventName of ["loadstart", "progress", "timeupdate", "seeking", "seeked", "emptied", "durationchange", "loadedmetadata", "play", "pause", "ended"]) {
      $("video-player").addEventListener(eventName, () => updateVideoTimeline());
    }
    $("video-player").addEventListener("seeking", onVideoSeeking);
    $("video-quality").addEventListener("change", async event => {
      await apiReady;
      try {
        const result = await window.pywebview.api.set_video_quality(event.target.value);
        if (!result.ok) showStatus(result.message, true);
      } catch (error) {
        showStatus(`Could not change quality: ${error.message || error}`, true);
      }
    });
    window.addEventListener("load", async () => {
      const bootOverlay = $("boot-overlay");
      const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      window.setTimeout(() => bootOverlay.classList.add("done"), reducedMotion ? 150 : 1050);
      window.setTimeout(() => bootOverlay.remove(), reducedMotion ? 300 : 1650);
      const bars = [18, 30, 42, 26, 50, 34, 22, 46, 28, 38, 17, 32, 24];
      bars.forEach((height, index) => {
        const bar = document.createElement("i");
        bar.style.setProperty("--level", `${height}px`);
        bar.style.setProperty("--delay", `${-index * .09}s`);
        $("mini-visualizer").append(bar);
      });
      await apiReady;
      try {
        const saved = await window.pywebview.api.get_saved_connection();
        $("server-host").value = saved.host;
        $("server-port").value = String(saved.port);
        if (saved.host) connect();
      } catch (error) {
        showStatus(`Could not load saved connection: ${error.message || error}`, true);
      }
    });
    const connectionGraph = { seconds: 60, metric: "latency", points: [] };
    function renderConnectionChart() {
      const { width, height, left, right, top, bottom } = graphSize;
      const plotWidth = width - left - right;
      const plotHeight = height - top - bottom;
      const metricConfig = connectionGraph.metric === "latency"
        ? { key: "average_latency", secondKey: "maximum_latency", label: "ms", title: "Latency" }
        : connectionGraph.metric === "loss"
          ? { key: "packet_loss", secondKey: null, label: "%", title: "Packet loss" }
          : { key: "download_mbps", secondKey: null, label: "Mb/s", title: "Download" };
      const values = connectionGraph.points
        .flatMap(point => [point[metricConfig.key], metricConfig.secondKey ? point[metricConfig.secondKey] : null])
        .filter(value => value !== null && Number.isFinite(value));
      const peak = values.reduce((max, value) => Math.max(max, value), 0);
      const yMax = niceCeiling(peak * 1.1);
      const x = ago => left + plotWidth * (1 - ago / connectionGraph.seconds);
      const y = value => top + plotHeight * (1 - value / yMax);
      const grid = [0, 0.5, 1].map(fraction => {
        const value = yMax * fraction;
        const gridY = y(value).toFixed(1);
        return `<line class="chart-grid" x1="${left}" x2="${width - right}" y1="${gridY}" y2="${gridY}"/><text class="chart-label" x="${left - 6}" y="${gridY}" text-anchor="end" dominant-baseline="middle">${value.toFixed(value < 10 ? 1 : 0)} ${metricConfig.label}</text>`;
      }).join("");
      const primary = connectionGraph.points.map(point => `${x(point.seconds_ago).toFixed(1)},${y(point[metricConfig.key] || 0).toFixed(1)}`).join(" ");
      const secondary = metricConfig.secondKey
        ? connectionGraph.points.map(point => `${x(point.seconds_ago).toFixed(1)},${y(point[metricConfig.secondKey] || 0).toFixed(1)}`).join(" ")
        : "";
      $("connection-chart").innerHTML = `${grid}<polyline class="chart-line" points="${primary}"/>${secondary ? `<polyline class="chart-line" style="stroke:var(--orange);stroke-dasharray:5 4" points="${secondary}"/>` : ""}` +
        `<text class="chart-label" x="${left}" y="${height - 6}">${formatWindow(connectionGraph.seconds)} ago</text>` +
        `<text class="chart-label" x="${width - right}" y="${height - 6}" text-anchor="end">now</text>`;
      const latest = connectionGraph.points.length ? connectionGraph.points[connectionGraph.points.length - 1][metricConfig.key] : null;
      $("connection-current").textContent = latest === null ? `Now: — ${metricConfig.label}` : `Now: ${Number(latest).toFixed(metricConfig.label === "%" ? 1 : 2)} ${metricConfig.label}`;
      $("connection-peak").textContent = values.length ? `Peak: ${peak.toFixed(metricConfig.label === "%" ? 1 : 2)} ${metricConfig.label}` : `Peak: — ${metricConfig.label}`;
    }
    function refreshConnectionChart() {
      if ($("connection-history").hidden) return;
      apiReady
        .then(() => window.pywebview.api.get_connection_history(connectionGraph.seconds))
        .then(result => {
          if (!result.ok) return;
          connectionGraph.points = result.points;
          renderConnectionChart();
        })
        .catch(() => {});
    }
    $("connection-details-toggle").addEventListener("click", () => {
      const panel = $("connection-history");
      const button = $("connection-details-toggle");
      const opening = panel.hidden;
      panel.hidden = !opening;
      button.setAttribute("aria-expanded", String(opening));
      button.querySelector("span:first-child").textContent = opening ? "Hide details" : "Show more details";
      button.querySelector("span:last-child").textContent = opening ? "−" : "+";
      if (opening) refreshConnectionChart();
    });
    document.querySelectorAll("#connection-metrics button").forEach(button => {
      button.addEventListener("click", () => {
        connectionGraph.metric = button.dataset.metric;
        document.querySelectorAll("#connection-metrics button").forEach(item => item.classList.toggle("active", item === button));
        renderConnectionChart();
        refreshConnectionChart();
      });
    });
    document.querySelectorAll("#connection-windows button").forEach(button => {
      button.addEventListener("click", () => {
        connectionGraph.seconds = Number(button.dataset.seconds);
        document.querySelectorAll("#connection-windows button").forEach(item => item.classList.toggle("active", item === button));
        refreshConnectionChart();
      });
    });
    const graph = { seconds: 60, points: [] };
    const graphSize = { width: 640, height: 170, left: 62, right: 12, top: 10, bottom: 24 };
    function niceCeiling(value) {
      if (value <= 0) return 1;
      const scale = 10 ** Math.floor(Math.log10(value));
      const fraction = value / scale;
      return (fraction <= 1 ? 1 : fraction <= 2 ? 2 : fraction <= 5 ? 5 : 10) * scale;
    }
    function formatWindow(seconds) {
      return seconds >= 3600 ? "1 hr" : seconds >= 60 ? `${seconds / 60} min` : `${seconds} s`;
    }
    function renderDownloadChart() {
      const { width, height, left, right, top, bottom } = graphSize;
      const plotWidth = width - left - right;
      const plotHeight = height - top - bottom;
      const points = graph.points;
      const peak = points.reduce((max, [, mbps]) => Math.max(max, mbps), 0);
      const yMax = niceCeiling(peak * 1.1);
      const x = ago => left + plotWidth * (1 - ago / graph.seconds);
      const y = mbps => top + plotHeight * (1 - mbps / yMax);
      const grid = [0, 0.5, 1].map(fraction => {
        const value = yMax * fraction;
        const gridY = y(value).toFixed(1);
        return `<line class="chart-grid" x1="${left}" x2="${width - right}" y1="${gridY}" y2="${gridY}"/><text class="chart-label" x="${left - 6}" y="${gridY}" text-anchor="end" dominant-baseline="middle">${value.toFixed(value < 10 ? 1 : 0)} Mb/s</text>`;
      }).join("");
      const line = points.map(([ago, mbps]) => `${x(ago).toFixed(1)},${y(mbps).toFixed(1)}`).join(" ");
      $("download-chart").innerHTML = `${grid}<polyline class="chart-line" points="${line}"/>` +
        `<text class="chart-label" x="${left}" y="${height - 6}">${formatWindow(graph.seconds)} ago</text>` +
        `<text class="chart-label" x="${width - right}" y="${height - 6}" text-anchor="end">now</text>`;
      const latest = points.length ? points[points.length - 1][1].toFixed(2) : "—";
      $("graph-now").textContent = `Now: ${latest} Mb/s`;
      $("graph-peak").textContent = points.length ? `Peak: ${peak.toFixed(2)} Mb/s` : "Peak: —";
    }
    function refreshDownloadChart() {
      if (state.view !== "videos") return;
      apiReady
        .then(() => window.pywebview.api.get_download_history(graph.seconds))
        .then(result => {
          if (!result.ok) return;
          graph.points = result.points;
          renderDownloadChart();
        })
        .catch(() => {});
    }
    document.querySelectorAll("#graph-windows button").forEach(button => {
      button.addEventListener("click", () => {
        graph.seconds = Number(button.dataset.seconds);
        document.querySelectorAll("#graph-windows button").forEach(item => item.classList.toggle("active", item === button));
        refreshDownloadChart();
      });
    });
    $("session-open-music").addEventListener("click", () => navigate("music"));
    $("session-open-video").addEventListener("click", () => navigate("videos"));
    $("session-page-leave").addEventListener("click", async () => {
      await apiReady;
      try { await window.pywebview.api.leave_session(); } catch (error) { showStatus(error.message || String(error), true); }
    });
    setInterval(refreshDownloadChart, 1000);
    setInterval(refreshConnectionChart, 1000);
    setInterval(refreshState, 500);
  </script>
</body>
</html>
"""
