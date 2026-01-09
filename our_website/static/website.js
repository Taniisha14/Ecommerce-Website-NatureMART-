function Sign() {
  const email = document.getElementById("emailInput")?.value;
  if (!email || !email.includes("@")) {
    alert("Please enter a valid email address.");
    return;
  }

  // Show the signup form
  const signupFormEl = document.getElementById("signupForm");
  if (signupFormEl) {
    signupFormEl.style.display = "block";
  }

  // Copy email into hidden input
  const hiddenEmail = document.getElementById("hiddenEmail");
  if (hiddenEmail) {
    hiddenEmail.value = email;
  }
}

document.addEventListener("DOMContentLoaded", function () {
  const searchInput = document.getElementById('search-input');
  const products = document.querySelectorAll('.pro');

  console.log("search initialized. found products:", products.length);

  if (searchInput) {
    searchInput.addEventListener('input', function () {
      const query = this.value.toLowerCase();
      console.log("searching for:", query);

      products.forEach(function (product) {
        const nameElement = product.querySelector('.des h5');
        const name = nameElement ? nameElement.textContent.toLowerCase() : '';

        if (name.includes(query)) {
          product.style.display = "block";
        } else {
          product.style.display = "none";
        }
      });
    });
  }

  const signupForm = document.querySelector('form[action*="submit_signup"]');
  if (signupForm) {
    signupForm.addEventListener("submit", function (e) {
      const age = parseInt(document.getElementById("ageInput")?.value);
      const phone = document.querySelector('input[name="phone"]')?.value || "";

      if (isNaN(age) || age <= 0) {
        alert("Please enter a valid positive age.");
        e.preventDefault();
      } else if (!/^\d{10}$/.test(phone)) {
        alert("Phone number must be exactly 10 digits.");
        e.preventDefault();
      } else {
        alert("Your message was submitted successfully!");
        signupForm.reset();
        const signupFormEl = document.getElementById("signupForm");
        if (signupFormEl) signupFormEl.style.display = "none";
      }
    });
  }

  const applyBtn = document.getElementById("applyFilter");
  if (applyBtn) {
    const filterForm = applyBtn.closest("form");

    // Submit the form when Apply Filter is clicked
    applyBtn.addEventListener("click", function () {
      const checked = document.querySelectorAll(".filter:checked");
      if (checked.length > 0) {
        if (filterForm) filterForm.submit();
      } else {
        alert("Please select at least one category to filter.");
      }
    });
  }

  const buttons = document.querySelectorAll('.view-details-btn');
  buttons.forEach(button => {
    button.addEventListener('click', () => {
      const title = button.getAttribute('data-title');
      const price = button.getAttribute('data-price');
      const image = button.getAttribute('data-image');
      const description = button.getAttribute('data-description');
      showModal(title, price, image, description);
    });
  });

  function showModal(title, price, image, description) {
    const modal = document.getElementById('productModal');
    if (!modal) return;

    const modalTitle = document.getElementById('modalTitle');
    const modalPrice = document.getElementById('modalPrice');
    const modalImage = document.getElementById('modalImage');
    const modalDescription = document.getElementById('modalDescription');

    if (modalTitle) modalTitle.textContent = title || "";
    if (modalPrice) modalPrice.textContent = 'Price: Rs.' + (price || "");
    if (modalImage) modalImage.src = image || "";
    if (modalDescription) modalDescription.textContent = description || "";

    modal.style.display = 'block';
    document.body.style.overflow = 'hidden'; // prevent background scroll
  }

  function closeModal() {
    const modal = document.getElementById('productModal');
    if (!modal) return;

    modal.style.display = 'none';
    document.body.style.overflow = 'auto';
  }

  window.onclick = function (event) {
    const modal = document.getElementById('productModal');
    if (modal && event.target === modal) {
      closeModal();
    }
  };

  function updateCartTotal() {
    let total = 0;
    document.querySelectorAll('#cart-items tr').forEach(row => {
      let price = parseFloat(row.getAttribute('data-price')) || 0;
      const quantity = parseInt(row.querySelector('.quantity')?.value) || 1;
      const subtotal = price * quantity;
      const subtotalTd = row.querySelector('.subtotal');
      if (subtotalTd) {
        subtotalTd.textContent = 'Rs.' + subtotal.toFixed(2);
      }
      total += subtotal;
    });

    const totalSpan = document.getElementById('cart-total');
    if (totalSpan) totalSpan.textContent = 'Rs.' + total.toFixed(2);
  }

  updateCartTotal();

  document.querySelectorAll('.quantity').forEach(input => {
    input.addEventListener('input', updateCartTotal);
  });
});

function shop() {
  window.location.href = shopUrl;
}