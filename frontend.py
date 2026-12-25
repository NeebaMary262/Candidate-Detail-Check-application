import json
import streamlit.components.v1 as components

HTML = """
<div style="text-align:center;font-family:sans-serif">
<svg width="200" height="240" viewBox="0 0 200 240">

  <path d="M100 12 C35 12 30 75 34 125 C36 165 22 180 30 195 L170 195 C178 180 164 165 166 125 C170 75 165 12 100 12Z" fill="#3b2314"/>
 
  <rect x="86" y="140" width="28" height="45" fill="#e0ac69"/>
  <path d="M25 240 Q30 185 80 172 Q100 195 120 172 Q170 185 175 240Z" fill="#7b2d8e"/>
 
  <ellipse cx="100" cy="95" rx="52" ry="64" fill="#f1c27d"/>
  
  <path d="M46 95 C42 35 75 22 110 26 C145 28 162 55 155 95 C145 65 130 55 118 45 C105 65 70 70 55 65 Q48 78 46 95Z" fill="#3b2314"/>
  
  <path d="M68 79 Q78 73 88 79 M112 79 Q122 73 132 79" stroke="#3b2314" stroke-width="3" fill="none"/>
  <g class="eyes"><ellipse cx="78" cy="92" rx="7" ry="6"/><ellipse cx="122" cy="92" rx="7" ry="6"/></g>
  
  <path d="M100 98 L96 115 L103 115" stroke="#c68642" stroke-width="2" fill="none"/>
  <circle cx="48" cy="118" r="4" fill="gold"/><circle cx="152" cy="118" r="4" fill="gold"/>
  <ellipse id="mouth" cx="100" cy="134" rx="17" ry="4" fill="#b03a48"/>
</svg>
<div id="say" style="background:white;color:black;padding:8px;border-radius:8px"></div>
<button onclick="speak()">Hear again</button>
</div>
<style>
.eyes { animation: blink 4s infinite; transform-origin: 100px 92px; }
@keyframes blink { 0%,95%,100% {transform:scaleY(1)} 97% {transform:scaleY(0.1)} }
</style>
<script>
const text = TEXT;
// turn: TURN
const page = window.parent;
const synth = page.speechSynthesis;
synth.getVoices();
const mouth = document.getElementById("mouth");
document.getElementById("say").textContent = text;
let timer;

function move() {
  clearInterval(timer);
  timer = setInterval(() => mouth.setAttribute("ry", 3 + Math.random() * 8), 120);
}
function stop() {
  clearInterval(timer);
  mouth.setAttribute("ry", 4);
}
function speak() {
  stop();
  synth.cancel();
  
  const list = synth.getVoices().filter(v => v.localService && v.lang.startsWith("en"));
  
  const voice = list.find(v => /zira|heera|female/i.test(v.name)) || list[0];
  if (!voice) { move(); setTimeout(stop, text.length * 60); return; }
  const u = new page.SpeechSynthesisUtterance(text);
  u.voice = voice;
  u.onstart = move;
  u.onend = stop;
  synth.speak(u);
}
setTimeout(speak, 500);
</script>
"""


def show_humanoid(text, turn=0):
    safe = json.dumps(text).replace("<", "\\u003c")
    components.html(HTML.replace("TURN", str(turn)).replace("TEXT", safe), height=360)