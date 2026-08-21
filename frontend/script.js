
// reusable code if called function later
function loadProducts(searchTerm = "") {

    const url = searchTerm
        ? `http://127.0.0.1:8000/products?search=${searchTerm}`
        : `http://127.0.0.1:8000/products`;

// fetch just tkaes url whatver it gets, converts onto json format next
    fetch(url)
        .then(response => response.json())
        .then(products => {
            const productContainer = document.getElementById("products"); // take form div container, if id=products
            productContainer.innerHTML = "";  // this clears anything in div container, because func keeps getting recalled

//loop through prducts, and its what backend sent,as its already filtered out what we need
            products.forEach(product => {
                const productElement = document.createElement("p"); // empty para whihc is built in memeory not yet visibel
                productElement.textContent =
                    product.name + " - " + product.brand + " - ₹" + product.price; // crater the way to represent product
                productContainer.appendChild(productElement); // this is what makes it visible
            });
        });
}

loadProducts(); // calling the func

//# attaches a listener to the search box that fires every single time the text inside it changes "addEventListener"
document.getElementById("searchBox").addEventListener("input", function () {
    loadProducts(this.value);
});


// when page loaded first time all products are listed, when we type then this loadproduct is triggered, goes to if else


//
//console.log("JavaScript is working");
//
//fetch("http://127.0.0.1:8000/products")
//    .then(response => response.json())
//    .then(products => console.log(products));


// FLOW OF PROCESS
//FastAPI
//   ↓
//GET /products
//   ↓
//JavaScript gets array
//   ↓
//forEach()
//   ↓
//create <p>
//   ↓
//put product information inside <p>
//   ↓
//append <p> to #products
//   ↓
//Browser displays it