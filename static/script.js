const textarea = document.getElementById("submitted_text");
const counter = document.getElementById("counter");

if (textarea && counter) {
    textarea.addEventListener("input", () => {
        counter.textContent = `${textarea.value.length} characters`;
    });
}
