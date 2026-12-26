// Replay of two four-issue projects in Beads 1.4.2. Each step closes one
// issue. These are the titles from "bd ready --json", in the recorded order.
const tasks = [
  ['Agree on the API', 'No prerequisites'],
  ['Build the client', 'Needs the API design'],
  ['Build the server', 'Needs the API design'],
  ['Test the upload', 'Needs client and server'],
];
const runs = {
  client: { closed: [0, 1, 2, 3], ready: [[0], [2, 1], [2], [3], []] },
  server: { closed: [0, 2, 1, 3], ready: [[0], [1, 2], [1], [3], []] },
};

class BeadsReplay extends HTMLElement {
  connectedCallback() {
    if (this.shadowRoot) return;
    const root = this.attachShadow({ mode: 'open' });
    root.innerHTML = `
      <style>
        :host { display: block; margin: 1.4em 0; color: rgb(var(--gray-dark));
          font: 16px/1.4 Atkinson, sans-serif; letter-spacing: normal; }
        .replay { padding: 1em; border: 1px solid rgb(var(--border-color));
          background: rgb(var(--surface)); border-radius: 10px; }
        label, .row, .controls { display: flex; gap: .5rem; align-items: center; }
        label, .row { justify-content: space-between; }
        label, .controls { flex-wrap: wrap; }
        label { margin-bottom: .75em; font-weight: bold; }
        .row { padding: .55em 0; border-top: 1px solid rgb(var(--border-color)); }
        small { display: block; font-size: .875em; color: rgb(var(--gray)); }
        .state { padding: .2em .6em; border-radius: 5px; background: rgb(var(--gray-light)); }
        .ready { background: color-mix(in srgb, #159971 22%, rgb(var(--surface)));
          font-weight: bold; outline: 1px solid #239876; }
        .done { color: rgb(var(--gray)); background: none; }
        .controls { margin-top: .85em; }
        #count { margin-left: auto; }
        button, select { font: inherit; font-weight: normal; color: inherit;
          background: rgb(var(--surface)); border: 1px solid rgb(var(--gray));
          border-radius: 6px; padding: .5em .75em; cursor: pointer; }
        #play { min-width: 5em; color: rgb(var(--surface)); background: rgb(var(--gray-dark)); }
        button:not(:disabled):hover, select:hover { box-shadow: 0 0 0 1px currentColor; }
        button:disabled { cursor: default; opacity: .55; }
        @media (max-width: 440px) {
          .replay { padding: .75em; }
          button, select { padding: .5em; }
          #count { margin-left: 0; width: 100%; }
        }
      </style>
      <div class="replay" role="group" aria-label="Replay the Beads task list">
        <label>Build order
          <select id="order">
            <option value="client">Client first</option>
            <option value="server">Server first</option>
          </select>
        </label>
        <div aria-live="polite" aria-atomic="true">
          ${tasks.map(([title, needs]) => `
            <div class="row">
              <div>${title}<small>${needs}</small></div><span class="state"></span>
            </div>`).join('')}
        </div>
        <div class="controls">
          <button id="play">Play</button>
          <button id="step">Step</button>
          <button id="reset">Reset</button>
          <small id="count"></small>
        </div>
      </div>`;

    const order = root.getElementById('order');
    const play = root.getElementById('play');
    const step = root.getElementById('step');
    let position = 0;
    const render = () => {
      const { closed, ready } = runs[order.value];
      const finished = position === closed.length;
      if (finished) this.pause();
      root.querySelectorAll('.state').forEach((label, index) => {
        const done = closed.slice(0, position).includes(index);
        const status = done ? 'Done' : ready[position].includes(index) ? 'Ready' : 'Blocked';
        label.textContent = status;
        label.className = 'state ' + status.toLowerCase();
      });
      root.getElementById('count').textContent = `${position} of ${closed.length} closed`;
      step.disabled = finished;
      play.textContent = this.timer ? 'Pause' : finished ? 'Replay' : 'Play';
    };
    const advance = () => {
      position++;
      render();
    };
    play.onclick = () => {
      if (this.timer) this.pause();
      else {
        if (position === tasks.length) position = 0;
        this.timer = setInterval(advance, 1800);
      }
      render();
    };
    step.onclick = () => {
      this.pause();
      advance();
    };
    root.getElementById('reset').onclick = order.onchange = () => {
      this.pause();
      position = 0;
      render();
    };
    render();
  }

  pause() {
    clearInterval(this.timer);
    this.timer = null;
  }

  disconnectedCallback() {
    this.pause();
  }
}

customElements.define('beads-replay', BeadsReplay);
