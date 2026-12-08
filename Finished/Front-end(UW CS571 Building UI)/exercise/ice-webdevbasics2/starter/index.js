// This is where your JS goes!

// You can fetch data from https://cs571api.cs.wisc.edu/rest/s25/ice/chili
// When you are complete, you should also be able to fetch data from...
//  https://cs571api.cs.wisc.edu/rest/s25/ice/pasta
//  https://cs571api.cs.wisc.edu/rest/s25/ice/pizza

const reviewNum = 0;
const REVIEWS = [
    "A burst of warmth and flavor in every spoonful; simple yet irresistible!",
    "The perfect blend of spice and comfort, an easy go-to chili recipe.",
    "Loved the hearty texture and rich taste - a new family favorite!",
    "Quick, flavorful, and satisfying - this chili hits all the right notes!"
];

// Gathers the original amounts of each ingredient.
let ingrs = document.getElementById("ingredients-body").getElementsByTagName("tr");
let originalAmounts = [];
for (let ingr of ingrs) {
    let amn = ingr.getElementsByTagName("td")[0].innerText;
    let amnNum = parseFloat(amn);
    originalAmounts.push(amnNum);
}

// TODO Implement the update yield!
const tbody =  document.getElementById('ingredients-body');
const rows = tbody.getElementsByTagName('tr');
let amounts = [];
for (let row of rows) {
    let amn = row.getElementsByTagName("td")[0].innerText;
    let amnNum = parseFloat(amn);
    amounts.push(amnNum);
}
function updateYield() {
    const selector = document.getElementById('serving-selector');
    const selectedValue = selector.value;
    for (let i = 0; i < rows.length; i++) {
        let newAmn = amounts[i] * selectedValue;
        rows[i].getElementsByTagName("td")[0].innerText = newAmn.toString();
    }
}

// TODO Implement the display review!
let reviewIndex = 0;

function displayReview() {
    alert("Review: " + REVIEWS[reviewIndex]);
    reviewIndex = (reviewIndex + 1) % REVIEWS.length;
}