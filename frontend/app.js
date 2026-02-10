document.addEventListener('DOMContentLoaded', () => {
    const productsContainer = document.getElementById('products-container');
    const searchInput = document.getElementById('search-input');
    const searchBtn = document.getElementById('search-btn');
    const createProductForm = document.getElementById('create-product-form');
    const cartCountElement = document.getElementById('cart-count');

    let cartCount = 0;

    // Fetch and display products
    async function fetchProducts(query = '') {
        try {
            const url = query ? `/api/products?q=${encodeURIComponent(query)}` : '/api/products';
            const response = await fetch(url);
            const products = await response.json();
            displayProducts(products);
        } catch (error) {
            console.error('Error fetching products:', error);
            productsContainer.innerHTML = '<p>Error loading products.</p>';
        }
    }

    function displayProducts(products) {
        productsContainer.innerHTML = '';
        if (products.length === 0) {
            productsContainer.innerHTML = '<p>No products found.</p>';
            return;
        }

        products.forEach(product => {
            const card = document.createElement('div');
            card.className = 'product-card';

            // Generate star rating display
            const stars = '★'.repeat(Math.round(product.rating)) + '☆'.repeat(5 - Math.round(product.rating));

            // Use placeholder if image is missing or empty
            const imageUrl = product.image_url || 'https://via.placeholder.com/200';

            card.innerHTML = `
                <a href="product.html?id=${product.id}" style="text-decoration: none; color: inherit; display: block;">
                    <div class="product-image-container">
                        <img src="${imageUrl}" alt="${product.name}" class="product-image">
                    </div>
                    <div class="product-info">
                        <div class="product-title">${product.name}</div>
                        <div class="product-rating">
                            <span>${stars}</span> <span>(${product.reviews_count || 0})</span>
                        </div>
                        <div class="product-price">
                            <sup>$</sup>${Math.floor(product.price)}<sup>${(product.price % 1).toFixed(2).substring(2)}</sup>
                        </div>
                        <div class="prime-label">
                            <i class="fas fa-check"></i> prime
                        </div>
                    </div>
                </a>
                <div style="padding: 10px;">
                    <button class="add-to-cart-btn" data-id="${product.id}">Add to Cart</button>
                </div>
            `;
            productsContainer.appendChild(card);
        });

        // Add event listeners to "Add to Cart" buttons
        document.querySelectorAll('.add-to-cart-btn').forEach(button => {
            button.addEventListener('click', (e) => {
                const productId = e.target.getAttribute('data-id');
                addToCart(productId);
            });
        });
    }

    async function addToCart(productId) {
        try {
            const response = await fetch('/api/cart', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ product_id: productId, quantity: 1 })
            });

            if (response.ok) {
                cartCount++;
                cartCountElement.textContent = cartCount;
                alert('Product added to cart!');
            }
        } catch (error) {
            console.error('Error adding to cart:', error);
        }
    }

    // Search functionality
    searchBtn.addEventListener('click', () => {
        const query = searchInput.value.trim();
        fetchProducts(query);
    });

    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            const query = searchInput.value.trim();
            fetchProducts(query);
        }
    });

    // Create Product (Seller) functionality
    createProductForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        const name = document.getElementById('p-name').value;
        const price = parseFloat(document.getElementById('p-price').value);
        const imageUrl = document.getElementById('p-image').value;
        const category = document.getElementById('p-category').value;
        const description = document.getElementById('p-desc').value;

        try {
            const response = await fetch('/api/products', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    name,
                    price,
                    image_url: imageUrl,
                    category,
                    description
                })
            });

            if (response.ok) {
                alert('Product listed successfully!');
                createProductForm.reset();
                fetchProducts(); // Refresh list
            } else {
                alert('Failed to list product.');
            }
        } catch (error) {
            console.error('Error creating product:', error);
        }
    });

    // Initial load
    fetchProducts();
});
