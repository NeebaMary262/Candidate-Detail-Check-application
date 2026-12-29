
import json
import streamlit.components.v1 as components

HTML = """
<div style="text-align:center;font-family:sans-serif">
<svg xmlns="http://www.w3.org/2000/svg" width="270" height="320" viewBox="0 0 300 356">
<defs>
  <radialGradient id="bg" cx="50%" cy="35%" r="75%"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d5e3f3"/></radialGradient>
  <radialGradient id="skin" cx="50%" cy="42%" r="62%"><stop offset="0" stop-color="#fff0e6"/><stop offset="0.75" stop-color="#fddcc6"/><stop offset="1" stop-color="#f3c4a8"/></radialGradient>
  <linearGradient id="hair" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6b3f2a"/><stop offset="0.55" stop-color="#43251a"/><stop offset="1" stop-color="#2c170f"/></linearGradient>
  <linearGradient id="coat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#23408e"/><stop offset="1" stop-color="#0b1a52"/></linearGradient>
  <radialGradient id="iris"><stop offset="0.35" stop-color="#2a150b"/><stop offset="1" stop-color="#8a5530"/></radialGradient>
</defs>

<g class="head">
  <path d="M150 30 C80 30 55 85 58 155 C60 215 38 250 62 285 C82 310 120 296 125 270 L175 270 C180 296 218 310 238 285 C262 250 240 215 242 155 C245 85 220 30 150 30Z" fill="url(#hair)"/>
</g>
<path d="M129 205 L127 275 Q150 296 173 275 L171 205Z" fill="#f8d0b8"/>
<path d="M129 220 Q150 244 171 220 L171 232 Q150 256 129 232Z" fill="#e9b295" opacity="0.6"/>
<path d="M36 356 Q46 288 122 265 Q150 300 178 265 Q254 288 264 356Z" fill="url(#coat)"/>
<path d="M122 265 Q150 300 178 265 L170 261 Q150 282 130 261Z" fill="#ffffff"/>
<path d="M122 265 L150 318 L133 322 L108 274Z M178 265 L150 318 L167 322 L192 274Z" fill="#1b3274"/>
<g class="head">
  <path d="M80 135 C80 82 110 62 150 62 C190 62 220 82 220 135 C220 190 188 232 150 232 C112 232 80 190 80 135Z" fill="url(#skin)"/>
  <ellipse cx="108" cy="178" rx="15" ry="9" fill="#ff9c9c" opacity="0.3"/>
  <ellipse cx="192" cy="178" rx="15" ry="9" fill="#ff9c9c" opacity="0.3"/>
  <path d="M101 127 Q117 118 134 125 M166 125 Q183 118 199 127" stroke="#5a3422" stroke-width="3" stroke-linecap="round" fill="none"/>
  <g class="eyes">
    <path d="M102 149 Q118 130 136 148 Q119 162 102 149Z M164 148 Q182 130 198 149 Q181 162 164 148Z" fill="#ffffff"/>
    <circle cx="119" cy="148" r="9" fill="url(#iris)"/><circle cx="181" cy="148" r="9" fill="url(#iris)"/>
    <circle cx="122" cy="145" r="3" fill="white"/><circle cx="184" cy="145" r="3" fill="white"/>
    <circle cx="116" cy="151" r="1.3" fill="white"/><circle cx="178" cy="151" r="1.3" fill="white"/>
    <path d="M99 148 Q117 128 137 147 M163 147 Q183 128 201 148 M101 146 L96 142 M199 146 L204 142" stroke="#2c170f" stroke-width="2.8" stroke-linecap="round" fill="none"/>
  </g>
  <path d="M146 176 Q150 181 156 176" stroke="#d99a7d" stroke-width="2.2" stroke-linecap="round" fill="none"/>
  <path id="inside" transform="translate(0,-4)" fill="#7a2430"/>
  <path id="teeth" transform="translate(0,-4)" fill="#ffffff"/>
  <path id="upper" transform="translate(0,-4)" fill="#d4616d"/>
  <path id="lower" transform="translate(0,-4)" fill="#e27a83"/>
  <path d="M76 160 C68 80 100 50 150 50 C206 50 232 82 224 160 C216 122 205 108 190 92 C165 112 125 118 104 108 C92 120 80 136 76 160Z" fill="url(#hair)"/>
  <path d="M104 82 Q135 58 180 66 M112 100 Q150 96 180 80" stroke="#96624a" stroke-width="2" stroke-linecap="round" fill="none" opacity="0.6"/>
  <circle cx="79" cy="180" r="5.5" fill="#800000"/><circle cx="221" cy="180" r="5.5" fill="#800000"/>
</g>
</svg>
<div id="say" style="background:white;color:black;padding:8px;border-radius:8px;margin:6px"></div>
<button onclick="speak()">Hear again</button>
</div>

<style>
.head { animation: sway 6s ease-in-out infinite; transform-origin: 150px 240px; }
@keyframes sway { 0%,100% {transform:rotate(-1.2deg)} 50% {transform:rotate(1.2deg)} }
.eyes { animation: blink 4.5s infinite; transform-origin: 150px 139px; }
@keyframes blink { 0%,95%,100% {transform:scaleY(1)} 97% {transform:scaleY(0.08)} }
</style>

<script>
const text = TEXT;
// turn: TURN
const page = window.parent;
const synth = page.speechSynthesis;
synth.getVoices();
document.getElementById("say").textContent = text;

function set(id, d) { document.getElementById(id).setAttribute("d", d); }

// w = half width of the mouth, h = how far it is open
function mouth(w, h) {
  const l = 150 - w, r = 150 + w;
  set("inside", `M${l} 200 Q150 ${208-h/3} ${r} 200 Q150 ${214+h*1.5} ${l} 200Z`);
  set("teeth", h > 6 ? `M${l+6} 203 Q150 ${208-h/4} ${r-6} 203 Q150 214 ${l+6} 203Z` : "");
  set("upper", `M${l} 200 Q${150-w/2} 198 150 202 Q${150+w/2} 198 ${r} 200 Q150 ${211-h/3} ${l} 200Z`);
  set("lower", `M${l} 200 Q150 ${213+h*1.5} ${r} 200 Q150 ${227+h*1.5} ${l} 200Z`);
}

// mouth shape for each letter
function shape(c) {
  if ("a".includes(c)) return [22, 13];
  if ("ei".includes(c)) return [25, 7];
  if ("ouw".includes(c)) return [13, 11];
  if ("mbp ?.,".includes(c)) return [22, 0];
  if ("fv".includes(c)) return [22, 3];
  return [21, 5];
}

let timer, position = 0;
function move() {
  clearInterval(timer);
  position = 0;
  timer = setInterval(() => {
    const s = shape((text[position] || " ").toLowerCase());
    mouth(s[0], s[1]);
    position++;
  }, 75);
}
function stop() {
  clearInterval(timer);
  mouth(22, 0);
}

function speak() {
  stop();
  synth.cancel();
  // only voices installed on this computer
  const list = synth.getVoices().filter(v => v.localService && v.lang.startsWith("en"));
  const voice = list.find(v => /zira|heera|female/i.test(v.name)) || list[0];
  if (!voice) { move(); setTimeout(stop, text.length * 75); return; }
  const u = new page.SpeechSynthesisUtterance(text);
  u.voice = voice;
  u.rate = 0.95;
  u.onstart = move;
  u.onboundary = e => position = e.charIndex;   // keeps lips with the words
  u.onend = stop;
  synth.speak(u);
}

mouth(22, 0);
setTimeout(speak, 500);
</script>
"""


def show_humanoid(text, turn=0):
    safe = json.dumps(text).replace("<", "\\u003c")
    components.html(HTML.replace("TURN", str(turn)).replace("TEXT", safe), height=450)