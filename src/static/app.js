document.addEventListener("DOMContentLoaded", () => {
  const sareesGrid = document.getElementById("sarees-grid");
  const messageBox = document.getElementById("message");
  const searchInput = document.getElementById("search");
  const fabricFilter = document.getElementById("fabric-filter");
  const regionFilter = document.getElementById("region-filter");
  const occasionFilter = document.getElementById("occasion-filter");
  const maxPriceInput = document.getElementById("max-price");
  const applyButton = document.getElementById("apply-filters");

  const orderModal = document.getElementById("order-modal");
  const closeModalButton = document.getElementById("close-modal");
  const orderForm = document.getElementById("order-form");
  const orderSareeName = document.getElementById("order-saree-name");
  const orderSareeId = document.getElementById("order-saree-id");

  function showMessage(text, type = "success") {
    messageBox.textContent = text;
    messageBox.className = `message ${type}`;
    messageBox.classList.remove("hidden");
    setTimeout(() => messageBox.classList.add("hidden"), 4500);
  }

  function formatPrice(price) {
    return `₹${price.toLocaleString("en-IN")}`;
  }

  function populateSelect(select, values) {
    values.forEach((value) => {
      const option = document.createElement("option");
      option.value = value;
      option.textContent = value;
      select.appendChild(option);
    });
  }

  async function loadFilters() {
    try {
      const response = await fetch("/sarees/meta/filters");
      if (!response.ok) {
        throw new Error("Failed to load filters");
      }
      const data = await response.json();
      populateSelect(fabricFilter, data.fabrics || []);
      populateSelect(regionFilter, data.regions || []);
      populateSelect(occasionFilter, data.occasions || []);
    } catch (error) {
      showMessage("Unable to load filter options.", "error");
      throw error;
    }
  }

  function openOrderModal(saree) {
    orderSareeName.textContent = `${saree.name} (${formatPrice(saree.price_inr)})`;
    orderSareeId.value = saree.id;
    orderModal.classList.remove("hidden");
  }

  function closeOrderModal() {
    orderModal.classList.add("hidden");
    orderForm.reset();
  }

  function getFilterQuery() {
    const params = new URLSearchParams();
    if (searchInput.value.trim()) params.append("q", searchInput.value.trim());
    if (fabricFilter.value) params.append("fabric", fabricFilter.value);
    if (regionFilter.value) params.append("region", regionFilter.value);
    if (occasionFilter.value) params.append("occasion", occasionFilter.value);
    if (maxPriceInput.value) params.append("max_price", maxPriceInput.value);
    return params.toString();
  }

  function renderSarees(sarees) {
    sareesGrid.innerHTML = "";
    if (sarees.length === 0) {
      const emptyState = document.createElement("div");
      emptyState.className = "empty";
      emptyState.textContent = "No sarees found for selected filters.";
      sareesGrid.appendChild(emptyState);
      return;
    }

    sarees.forEach((saree) => {
      const card = document.createElement("article");
      card.className = "card";
      const title = document.createElement("h3");
      title.textContent = saree.name;
      card.appendChild(title);

      const description = document.createElement("p");
      description.textContent = saree.description;
      card.appendChild(description);

      const infoLines = [
        `Region: ${saree.region}`,
        `Fabric: ${saree.fabric}`,
        `Occasion: ${saree.occasion}`,
        `Price: ${formatPrice(saree.price_inr)}`,
        `Stock: ${saree.stock}`,
      ];

      infoLines.forEach((line) => {
        const info = document.createElement("p");
        info.textContent = line;
        card.appendChild(info);
      });

      const button = document.createElement("button");
      button.textContent = saree.stock < 1 ? "Out of Stock" : "Buy Now";
      button.disabled = saree.stock < 1;
      if (saree.stock > 0) {
        button.addEventListener("click", () => openOrderModal(saree));
      }
      card.appendChild(button);
      sareesGrid.appendChild(card);
    });
  }

  async function loadSarees() {
    const query = getFilterQuery();
    const url = query ? `/sarees?${query}` : "/sarees";
    const response = await fetch(url);
    if (!response.ok) {
      throw new Error("Failed to load sarees");
    }
    const sarees = await response.json();
    renderSarees(sarees);
  }

  async function safelyLoadSarees() {
    try {
      await loadSarees();
    } catch (error) {
      console.error(error);
      showMessage("Unable to load saree catalog. Please try again.", "error");
    }
  }

  applyButton.addEventListener("click", safelyLoadSarees);
  searchInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
      safelyLoadSarees();
    }
  });

  closeModalButton.addEventListener("click", closeOrderModal);
  orderModal.addEventListener("click", (event) => {
    if (event.target === orderModal) closeOrderModal();
  });

  orderForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    try {
      const payload = {
        saree_id: orderSareeId.value,
        customer_name: document.getElementById("customer-name").value.trim(),
        customer_email: document.getElementById("customer-email").value.trim(),
        quantity: Number(document.getElementById("order-quantity").value),
        shipping_address: document
          .getElementById("shipping-address")
          .value.trim(),
      };

      const response = await fetch("/sarees/orders", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const result = await response.json();

      if (!response.ok) {
        showMessage(result.detail || "Failed to place order.", "error");
        return;
      }

      showMessage(
        `${result.message}. Total: ${formatPrice(result.total_price_inr)}`,
        "success"
      );
      closeOrderModal();
      await safelyLoadSarees();
    } catch (error) {
      console.error(error);
      showMessage("Unable to place order. Please try again.", "error");
    }
  });

  (async () => {
    try {
      await loadFilters();
      await loadSarees();
    } catch (error) {
      console.error(error);
      showMessage("Unable to initialize the shop. Please try again.", "error");
    }
  })();
});
