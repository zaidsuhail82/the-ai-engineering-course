// The screen. It knows nothing about AI. It only talks to our API.

const api = {
  documents: () => fetch("/documents").then((reply) => reply.json()),
  score: () => fetch("/score").then((reply) => reply.json()),
  text: (id) => fetch(`/documents/${id}/file`).then((reply) => reply.text()),
  upload: (file) => {
    const form = new FormData();
    form.append("file", file);
    return fetch("/documents", { method: "POST", body: form });
  },
  saveAnswer: (id, answer) =>
    fetch(`/documents/${id}/answer`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(answer),
    }),
  readAgain: () => fetch("/read-again", { method: "POST" }),
};

const STATES = { reading: "Reading", review: "Needs review", done: "Done", checked: "Checked" };
const stateOf = (d) => (d.status !== "reading" && d.answer ? "checked" : d.status);

const FILTERS = {
  All: () => true,
  "Needs review": (d) => stateOf(d) === "review",
  "Not checked": (d) => !d.answer,
};

let documents = [];
let filter = "All";
let openId = null;

const $ = (id) => document.getElementById(id);
const title = (field) => (field[0].toUpperCase() + field.slice(1)).replaceAll("_", " ").replace("Vat", "VAT");

const MONEY = ["unit_price", "amount", "subtotal", "vat", "total"];
const show = (field, value) => (typeof value === "number" && MONEY.includes(field) ? value.toFixed(2) : String(value ?? ""));

// Text always goes in as text, never as HTML: a file name can contain anything.
function make(tag, props = {}, ...children) {
  const element = Object.assign(document.createElement(tag), props);
  element.append(...children);
  return element;
}

/* ---------- the list on the left ---------- */

function drawList() {
  $("filters").replaceChildren(
    ...Object.entries(FILTERS).map(([name, test]) =>
      make(
        "button",
        { className: name === filter ? "on" : "", onclick: () => { filter = name; drawList(); } },
        `${name} `,
        make("b", {}, documents.filter(test).length),
      ),
    ),
  );
  $("rows").replaceChildren(
    ...documents.filter(FILTERS[filter]).map((d) => {
      const kind = d.name.endsWith(".pdf") ? "PDF" : "Email";
      return make(
        "button",
        { className: d.id === openId ? "row on" : "row", onclick: () => openDocument(d.id) },
        make("span", { className: `kind ${kind}` }, kind),
        make("span", { className: "name" }, d.fields.customer || d.fields.supplier || "", make("small", {}, d.name)),
        make("span", { className: `state ${stateOf(d)}` }, STATES[stateOf(d)]),
      );
    }),
  );
}

/* ---------- one document: the original, and the fields ---------- */

async function openDocument(id) {
  openId = id;
  const d = documents.find((one) => one.id === id);
  drawList();
  drawFields(d);
  $("original").replaceChildren(
    d.name.endsWith(".pdf")
      ? make("iframe", { src: `/documents/${id}/file#toolbar=0&navpanes=0&view=Fit`, title: d.name })
      : make("div", { className: "mail" }, await api.text(id)),
  );
}

// One box for one value. It turns yellow when a person changes it.
function box(name, value, right) {
  const read = show(name.split(".").at(-1), value);
  const input = make("input", { name, value: right ?? read, ariaLabel: title(name) });
  input.oninput = () => input.classList.toggle("changed", input.value !== read);
  input.oninput();
  return input;
}

function drawFields(d) {
  if (d.status === "reading") {
    $("fields").replaceChildren(make("p", { className: "empty" }, "The AI is still reading this one."));
    return;
  }
  const right = d.answer || {};
  const parts = Object.entries(d.fields).map(([field, value]) => {
    if (!Array.isArray(value)) return make("label", {}, title(field), box(field, value, right[field]));
    return make("table", {}, ...value.map((line, row) =>
      make("tr", {}, ...Object.entries(line).map(([column, cell]) =>
        make("td", { className: column }, box(`${field}.${row}.${column}`, cell, right[field]?.[row]?.[column])),
      )),
    ));
  });
  $("fields").replaceChildren(
    make("h2", {}, "total" in d.fields ? "Invoice" : "Customer email"),
    d.problem ? make("p", { className: "problem" }, make("b", {}, "Please check this one"), d.problem) : "",
    make("form", { onsubmit: (event) => save(event, d) },
      ...parts,
      make("button", { className: "save" }, "This is right, save it"),
    ),
  );
}

// "lines.3.unit_price" goes back to where it came from: the fourth line, unit price.
function readForm(form) {
  const answer = {};
  for (const [name, value] of new FormData(form)) {
    const [field, row, column] = name.split(".");
    if (column) ((answer[field] ??= [])[row] ??= {})[column] = value;
    else answer[field] = value;
  }
  return answer;
}

async function save(event, d) {
  event.preventDefault();
  await api.saveAnswer(d.id, readForm(event.target));
  await load();
  const next = documents.filter(FILTERS[filter]).find((one) => !one.answer && one.status !== "reading");
  openDocument((next || d).id);
}

/* ---------- the score ---------- */

async function drawScore() {
  const s = await api.score();
  const tiles = [
    ["right", s.right, "right"],
    ["sent to a person", s.to_a_person, "person"],
    ["wrong, and nobody was told", s.wrong, "wrong"],
  ];
  $("score").replaceChildren(
    make("button", { className: "again", onclick: readAgain }, "Read everything again"),
    make("h1", {}, `${s.checked} documents checked by a person`),
    make("div", { className: "tiles" }, ...tiles.map(([name, number, kind]) =>
      make("div", { className: `tile ${kind}` }, make("b", {}, number), name))),
    make("div", { className: "bar" }, ...tiles.map(([, number, kind]) =>
      make("i", { className: kind, style: `flex-grow: ${number}` }))),
    make("h2", {}, "Every mistake"),
    make("table", {},
      make("tr", {}, ...["Document", "Field", "The app read", "A person says"].map((name) => make("th", {}, name))),
      ...s.mistakes.map((m) =>
        make("tr", {}, ...[m.name, title(m.field), m.app ?? "nothing", m.person || "nothing"].map((value) => make("td", {}, value)))),
    ),
  );
}

async function readAgain() {
  await api.readAgain();
  load();
}

/* ---------- start ---------- */

function open(page) {
  for (const name of ["documents", "score"]) {
    $(name).hidden = name !== page;
    $(`show-${name}`).classList.toggle("on", name === page);
  }
  if (page === "score") drawScore();
}

async function load() {
  const before = documents.find((d) => d.id === openId);
  documents = await api.documents();
  drawList();
  if (before?.status === "reading") openDocument(openId);
  if (!$("score").hidden) drawScore();
}

$("show-documents").onclick = () => open("documents");
$("show-score").onclick = () => open("score");
$("files").onchange = async (event) => {
  const files = [...event.target.files];
  event.target.value = "";
  const replies = await Promise.all(files.map(api.upload));
  const refused = files.filter((file, i) => !replies[i].ok).map((file) => file.name);
  $("message").textContent = refused.length ? `Not added: ${refused.join(", ")}` : "";
  load();
};
setInterval(() => documents.some((d) => d.status === "reading") && load(), 500);
load();
