console.log("web.js is running...");
document.addEventListener("DOMContentLoaded", function () {
      const searchInput = document.getElementById('search-input');
    const products = document.querySelectorAll('.pro');

    searchInput.addEventListener('input', function () {
      const query = this.value.toLowerCase();

      products.forEach(product) {
        const productName = product.querySelector('.des h5');
        const name = nameElement ? nameElement.textContent.toLowerCase() : '';
        
        if (productName && productName.textContent.toLowerCase().includes(query)) {
        product.style.display = "block";
      } else {
        product.style.display = "none";
      }
    });
  });
});

  // Signup form validation
  const signupForm = document.querySelector('form[action*="submit_signup"]');
  if (signupForm) {
    signupForm.addEventListener("submit", function (e) {
      const age = parseInt(document.getElementById("ageInput").value);
      const phone = document.querySelector('input[name="phone"]').value;

      if (isNaN(age) || age <= 0) {
        alert("Please enter a valid positive age.");
        e.preventDefault();
      } else if (!/^\d{10}$/.test(phone)) {
        alert("Phone number must be exactly 10 digits.");
        e.preventDefault();
      }
    });
  }

  // Apply filter button (if used)
  const applyButton = document.getElementById("applyFilter");
  if (applyButton) {
    applyButton.addEventListener("click", function () {
      const checkedCategories = Array.from(
        document.querySelectorAll('input[name="category"]:checked')
      ).map(cb => cb.value);

      document.querySelectorAll(".product").forEach(product => {
        const category = product.getAttribute("data-category");
        product.style.display =
          checkedCategories.length === 0 || checkedCategories.includes(category)
            ? "block"
            : "none";
      });
    });
  }

  // Add to cart button
  const addToCartBtn = document.querySelector(".add-to-cart-btn");
  if (addToCartBtn) {
    addToCartBtn.addEventListener("click", function () {
      const title = document.getElementById("modalTitle").innerText;
      alert(${title} added to cart!);
    });
  }
});

// Global functions
function shop() {
  window.location.href = shopUrl;
}

function Sign() {
  const email = document.getElementById("emailInput").value;
  document.getElementById("hiddenEmail").value = email;

  const form = document.getElementById("signupForm");
  if (form) form.style.display = "block";
}

function showModal(title, price, image, description) {
  document.getElementById("modalTitle").innerText = title;
  document.getElementById("modalPrice").innerText = "Rs. " + price;
  document.getElementById("modalImage").src = image;
  document.getElementById("modalDescription").innerText = description;
  document.getElementById("productModal").style.display = "block";
}

function closeModal() {
  document.getElementById("productModal").style.display = "none";
}

function updateCartTotal() {
  const rows = document.querySelectorAll("#cart-items tr");
  let total = 0;

  rows.forEach(row => {
    const price = parseFloat(row.dataset.price);
    const quantityInput = row.querySelector(".quantity");
    const quantity = parseInt(quantityInput.value);
    const subtotalCell = row.querySelector(".subtotal");

    const subtotal = price * quantity;
    subtotalCell.textContent = Rs. ${subtotal.toFixed(2)};
    total += subtotal;
  });

  document.getElementById("cart-total").textContent = Rs. ${total.toFixed(2)};
}

    const form = document.getElementById('checkoutForm');

    form.addEventListener('submit', function (e) {
        const pincode = form.pincode.value;
        if (pincode.length !== 6) {
            alert('Pincode must be exactly 6 digits.');
            e.preventDefault();
        }
    });


  const dataElement = document.getElementById('payment-data');

  if (!dataElement) {
    console.error("Payment data not found.");
    return;
  }

  const fname = dataElement.dataset.fname || "Customer";
  const lname = dataElement.dataset.lname || "";
  const amount = dataElement.dataset.amount || "0";

  const upiId = "sanjanas1602@oksbi"
  const name = ${fname} ${lname}.trim();

  const upiUrl = upi://pay?pa=${upiId}&pn=${encodeURIComponent(name)}&am=${amount}&cu=INR;

  new QRious({
    element: document.getElementById('upi-qr'),
    value: upiUrl,
    size: 250
  });

