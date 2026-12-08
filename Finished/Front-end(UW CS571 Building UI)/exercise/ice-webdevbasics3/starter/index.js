// This is where your JS goes!

fetch('https://cs571.org/rest/s25/ice/chili', {
    headers: {
        "X-CS571-ID": "bid_df319f0ff2af8b6bb6985d5b13bf101c6a32ec1eb74cd658624ef631d9c9d142" // You may hardcode your Badger ID instead.
    }
})
.then(res => {
    console.log(res.status, res.statusText);
    if(res.status === 200) {
        return res.json();
    } else {
        throw new Error();
    }
})
.then(data => {
    console.log(data);
    reviews = data.reviews;
    reviewWith5Stars = reviews.filter(review => review.rating === 5).map(review => review.txt);
    console.log(reviewWith5Stars);
    recipes = data.recipe;
    instructions = recipes.map(recipe => recipe.split(":")[1]);
    console.log(instructions);
    ingredients = data.ingredients;
    ingredientInfos = [];
    for(let ingredient in ingredients){
        let ingredientInfo = "For " + ingredient + ", you need: \n";
        for(let key in ingredients[ingredient]){
            ingredientInfo += "    " + ingredients[ingredient][key] + " " + key + "\n";
        }
        console.log(ingredientInfo);
        ingredientInfos.push(ingredientInfo);
    }
})
.catch(err => {
    alert("Uh oh! Something went wrong. Are you logged in with your Badger ID?")
})