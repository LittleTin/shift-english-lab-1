// User guide: fill in the test and question counts from the catalog.
// Kept in its own file so the page can use a script-src 'self' Content Security Policy.
(() => {
  const tests = window.SHIFT_CATALOG?.tests;
  if (!Array.isArray(tests) || !tests.length || !tests.every(test =>
    Number.isSafeInteger(test?.listening) && test.listening > 0 &&
    Number.isSafeInteger(test?.reading) && test.reading > 0)) return;
  const listening = tests.reduce((total, test) => total + test.listening, 0);
  const reading = tests.reduce((total, test) => total + test.reading, 0);
  const count = number => number.toLocaleString("en-US");
  const label = tests.length === 1 ? "test" : "tests";
  document.getElementById("guide-test-count").textContent =
    `This copy includes ${count(tests.length)} ${label} with ${count(listening + reading)} questions: ${count(listening)} listening and ${count(reading)} reading.`;
})();
