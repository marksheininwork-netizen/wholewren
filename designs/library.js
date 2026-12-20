"use strict";
const controls = document.querySelector('#search-controls');
const input = document.querySelector('#reference-search');
const list = [...document.querySelectorAll('#reference-list li')];
const status = document.querySelector('#match-count');
function filter() {
  const query = input.value.trim().toLowerCase();
  let count = 0;
  for (const row of list) {
    row.hidden = !row.textContent.trim().toLowerCase().includes(query);
    if (!row.hidden) count++;
  }
  status.textContent = count === 1 ? '1 reference' : count + ' references';
}
input.addEventListener('input', filter);
controls.hidden = false;
filter();
