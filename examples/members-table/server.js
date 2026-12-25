// A pretend server, shared by both pages. Add ?fail=1 or ?empty=1 to the address.
const params = new URLSearchParams(location.search);
const wait = (ms) => new Promise((done) => setTimeout(done, ms));
let rows = params.has("empty") ? [] : [
  { id: 1, name: "Ana Reyes", email: "ana@example.com" },
  { id: 2, name: "Ben Okafor", email: "ben@example.com" },
  { id: 3, name: "Chloe Martin", email: "chloe@example.com" },
];
const removed = new Map();
let failLoad = params.has("fail"); // the first load fails, a retry works
const failWrite = params.has("fail"); // removing always fails

const server = {
  async list() {
    await wait(700);
    if (failLoad) { failLoad = false; throw new Error("503"); }
    return rows.map((row) => ({ ...row }));
  },
  // Removed members are kept, so undo is a real restore and survives a refresh.
  async remove(id) {
    await wait(700);
    if (failWrite) throw new Error("503");
    removed.set(id, rows.find((row) => row.id === id));
    rows = rows.filter((row) => row.id !== id);
  },
  async restore(id, index) {
    await wait(300);
    rows.splice(index, 0, removed.get(id));
    removed.delete(id);
  },
};
