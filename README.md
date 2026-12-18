<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:1e3a8a,100:0ea5e9&height=220&section=header&text=Hi%2C%20I'm%20Anthony&fontSize=48&fontColor=ffffff&fontAlignY=36&desc=Yu-An%20Tang%20%E2%80%A2%20M.S.%20CS%20%40%20NYCU&descSize=18&descAlignY=58&animation=fadeIn" width="100%" alt="Hi, I'm Anthony · Yu-An Tang · M.S. CS @ NYCU"/>
</p>

I write a lot of competitive programming code (ICPC Regional Bronze), wire things up with ESP32 and Raspberry Pi,
and build games, apps and tools for fun. Lately that includes a side project on scoliosis screening from gait.

<p>
  <a href="https://leetcode.com/anthonyqwo"><img src="https://img.shields.io/badge/LeetCode-400%2B%20solved-FFA116?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode"/></a>
  <a href="https://medium.com/@anthonyqwo"><img src="https://img.shields.io/badge/Medium-Blog-000000?style=flat-square&logo=medium&logoColor=white" alt="Medium"/></a>
  <a href="https://www.youtube.com/@AnthonyQwO"><img src="https://img.shields.io/badge/YouTube-Channel-FF0000?style=flat-square&logo=youtube&logoColor=white" alt="YouTube"/></a>
</p>

## About

I'm an M.S. student in Computer Science at **National Yang Ming Chiao Tung University (NYCU)**, after a B.S. in CSE
from **National Taiwan Ocean University**. My lab works on EEG signal processing and medical image processing.
On the side, I'm working on **scoliosis screening from gait**: registering 3D spines to X-rays and testing whether
synthetic walking data helps a gait model spot spinal curvature.

Outside the lab, I'm the main coder on my competitive programming team (ICPC, NCPC, CPE).
I also like making hardware: ESP32, Pico and STM32 boards, my own PCBs, Raspberry Pi and other edge devices.
And I keep building games and interactive things with Unity, Godot and Flutter.

### Currently

- Running the next round of experiments for [synth-scoliosis-gait](https://github.com/anthonyqwo/synth-scoliosis-gait): 3D spine registration, camera-angle tests and source-leakage checks
- Building **Beckonbell**, a desktop app that rings when your AI assistants are waiting on you
- Studying Operating Systems and Reinforcement Learning

## How I actually work these days

<p>
  <img src="https://img.shields.io/badge/Claude-D97757?style=for-the-badge&logo=claude&logoColor=white" alt="Claude"/>
  <img src="https://img.shields.io/badge/ChatGPT-10A37F?style=for-the-badge&logo=openaigym&logoColor=white" alt="ChatGPT"/>
  <img src="https://img.shields.io/badge/Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini"/>
  <br/>
  <sub>Claude wrote this README, so of course Claude's badge ended up first.</sub>
</p>

> I used to list C++, Python, Swift, Dart, Unity, ESP32... here.
> These days my real workflow is opening three AI agents side by side, typing *"please fix it"*,
> and then reviewing their code like a strict senior engineer who definitely knows what he's doing.
>
> My main job now is **project manager for a team of three AIs**: one writes the code, one says it's wrong,
> and the third rewrites everything from scratch. 🫠
>
> It got so bad that I kept forgetting which one was waiting for me,
> so I built **Beckonbell** to ring a bell when they need me. Yes, I had the AIs help build that too. 🔔

For the record, here's what I actually work with when the AIs are not doing it for me:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/skills-dark.svg"/>
  <img src="assets/skills-light.svg" width="100%" alt="Medical imaging and ML: Python, PyTorch, OpenGait / ScoNet-MT, 3D registration, TD learning, ML-Agents. Competitive programming: C++, ICPC / NCPC / CPE. Embedded and hardware: ESP32 / ESP32-S3, Pico W, STM32, Raspberry Pi, PCB / EasyEDA, Servos / IK. Games and XR: Unity 6, Godot, OpenXR / Quest 3. Apps and tools: Swift / SwiftUI / CoreMotion, Flutter / Dart, Tauri 2 / Rust / React, FastAPI, Flask / SQLite."/>
</picture>

## Competitive Programming

<table>
  <tr>
    <td width="55%" valign="top">
      <table>
        <tr><th align="left">Contest</th><th align="left">Result</th><th align="left">Year</th></tr>
        <tr><td>ICPC Asia Taiwan Online Programming Contest</td><td>Silver Medal</td><td>2024, 2025</td></tr>
        <tr><td>Central Taiwan Collegiate Programming Contest</td><td>Honorable Mention</td><td>2024, 2025</td></tr>
        <tr><td>NCPC</td><td>Honorable Mention</td><td>2024</td></tr>
        <tr><td><b>ICPC Asia Taoyuan Regional</b></td><td><b>Bronze Medal</b></td><td>2023</td></tr>
      </table>
      <p><b>CPE</b>: 7/7 full score twice, best rank <b>9 / 2729</b> (top 0.3%)</p>
      <p><b>LeetCode</b>: 400+ problems solved</p>
    </td>
    <td width="45%" valign="top" align="center">
      <a href="https://leetcode.com/anthonyqwo">
        <img src="https://leetcard.jacoblin.cool/anthonyqwo?theme=dark&font=Fira%20Code&ext=heatmap" width="100%" alt="LeetCode stats"/>
      </a>
    </td>
  </tr>
</table>

## Projects

### Research: [Synthetic Scoliosis Gait](https://github.com/anthonyqwo/synth-scoliosis-gait)

Can synthetic walking data help screen for scoliosis? Starting from X-rays, I fit a 3D spine template vertebra by
vertebra (four corner points each, translation + rotation), project it back to check corners that were held out of the
fit, then transfer the candidate pose to a human body and generate gait. The question is whether this raises
ScoNet-MT's Macro F1 and neutral-class recall on the real Scoliosis1K test set.

A first version that only bent the body shape made things worse (Macro F1 fell from 81.24% to 14.44%), probably because
the model learned to tell real from synthetic data instead of reading the curve. So the current experiments balance
class and source separately and measure that leakage directly. Ongoing, with a teammate.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/research-pipeline-dark.svg"/>
  <img src="assets/research-pipeline-light.svg" width="100%" alt="Pipeline: X-ray with 4 corner points per vertebra, then 3D spine registration (translation and rotation, checked on held-out corners), then body pose transfer, then synthetic gait (class and source balanced), then ScoNet-MT screening (Macro F1 and neutral recall on the real test set)."/>
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/research-results-dark.svg"/>
  <img src="assets/research-results-light.svg" width="100%" alt="Macro F1 on the real test set, seed 0: E2 real data only 81.24%, E4 first synthetic version 14.44%, E9 class and source balanced 66.07%. E4 predicted 748 of 749 samples as negative."/>
</picture>

<sub>PyTorch · OpenGait / ScoNet-MT · Scoliosis1K · 3D registration</sub>

### Beckonbell 🔔 (招手鈴)

Running several AI chats at once? Beckonbell watches them and gives you tiered nudges when one is waiting for you,
or when you've drifted off to a video. It's a desktop app, still a work in progress, and will be open source soon.

<sub>Tauri 2 · Rust · React</sub>

### Other things I've built

- **[ScoliSync](https://github.com/AnthonyQwO/ScoliSync)** · iOS app.
  Spine posture tracker for iPhone: a CoreMotion digital scoliometer, Cobb angle measurement, monthly trend charts,
  photo records, and Brace / Rehab tabs.<br/>
  <sub>Swift · SwiftUI · CoreMotion</sub>

- **AI Ship Swarm Rescue** · capstone project.
  Multi-ship search-and-rescue agents trained in a realistic ocean. I designed the research direction, the reward
  function and a 30-dim observation (navigation + radar). **82%** rescue success vs. 50% for manual search.<br/>
  <sub>Unity · ML-Agents · Crest Ocean</sub>

- **VR Combat Boss Rush** · VR game.
  A stationary VR boss fight for Quest 3: sword-swing detection, parry windows and a boss state machine.<br/>
  <sub>Unity 6 · OpenXR · Quest 3</sub>

- **[SlimeHome](https://github.com/AnthonyQwO/SlimeHome)** · game × LLM.
  A slime-raising game where you talk to your slime in natural language. Godot handles the game and an LLM module
  answers through a FastAPI server.<br/>
  <sub>Godot · FastAPI · LLM</sub>

<details>
<summary><b>Smaller projects, hardware & coursework</b></summary>
<br/>

| Project | What it is | Stack |
|---|---|---|
| **Wireframe Wave** | 3D retro synthwave music player with a custom perspective-projection engine for the wireframe terrain | Flutter |
| **2048 TD-Learning Agent** | 2048 player trained with temporal-difference learning on a lookup-table n-tuple network, using 32-way isomorphic symmetry | C++ |
| **Cyber Butler** | Smart-home sensing & automation controlled through MCP and HTTP | Pico W · Flask · SQLite |
| **Low-Power Env Monitor** | CO₂ / PM2.5 / temperature-humidity monitor on a custom PCB with load-switch power gating | ESP32-S3 · EasyEDA |
| **TrotBot (Project-GAIT)** | Bio-inspired linkage walking robot with servo drive and inverse kinematics | Servos · IK |
| **DrawEmoji** | Cross-platform full-stack app that recognizes images and doodles on distributed workers | Full-stack · App |
| **iOSUltimateTicTacToe** · **iOSAlgorithmsApp** | iOS game and algorithm visualizer | Swift |
| **CS50AI** | Projects from Harvard's CS50 AI course | Python |

</details>

## Activity

<p>
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=AnthonyQwO&show_icons=true&theme=transparent&hide_border=true" alt="GitHub stats"/>
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=AnthonyQwO&layout=compact&theme=transparent&hide_border=true&langs_count=8" alt="Top languages"/>
</p>

<!-- Snake animation: generated by .github/workflows/snake.yml -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/AnthonyQwO/AnthonyQwO/output/github-snake-dark.svg"/>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/AnthonyQwO/AnthonyQwO/output/github-snake.svg"/>
  <img alt="contribution snake" src="https://raw.githubusercontent.com/AnthonyQwO/AnthonyQwO/output/github-snake.svg"/>
</picture>

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0ea5e9,50:1e3a8a,100:0f172a&height=120&section=footer" width="100%" alt=""/>
</p>
