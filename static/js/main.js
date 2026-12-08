document.addEventListener("DOMContentLoaded", () => {
  const navToggle = document.querySelector("[data-nav-toggle]");
  const navMenu = document.querySelector("[data-nav-menu]");

  if (navToggle && navMenu) {
    navToggle.addEventListener("click", () => {
      const isExpanded = navToggle.getAttribute("aria-expanded") === "true";
      navToggle.setAttribute("aria-expanded", String(!isExpanded));
      navMenu.classList.toggle("is-open", !isExpanded);
    });

    navMenu.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        navToggle.setAttribute("aria-expanded", "false");
        navMenu.classList.remove("is-open");
      });
    });
  }

  const contactForm = document.getElementById("contact-form");
  const statusBox = document.getElementById("form-status");
  const submitButton = document.getElementById("contact-submit");

  if (!contactForm || !statusBox || !submitButton) {
    return;
  }

  const setStatus = (message, kind) => {
    statusBox.textContent = message;
    statusBox.className = "form-status";
    if (kind === "success") {
      statusBox.classList.add("is-success");
    } else if (kind === "error") {
      statusBox.classList.add("is-error");
    }
  };

  contactForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    setStatus("", "");

    const formData = new FormData(contactForm);
    const payload = {
      name: String(formData.get("name") || "").trim(),
      email: String(formData.get("email") || "").trim(),
      message: String(formData.get("message") || "").trim(),
    };

    if (!payload.name || !payload.email) {
      setStatus("Please complete both your name and email address.", "error");
      return;
    }

    submitButton.disabled = true;
    const originalLabel = submitButton.textContent;
    submitButton.textContent = "Sending...";

    try {
      const response = await fetch("/api/contact", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      const data = await response.json();
      if (!response.ok) {
        setStatus(data.error || "Unable to submit your request.", "error");
        return;
      }

      setStatus(data.message || "Request received!", "success");
      contactForm.reset();
    } catch (_error) {
      setStatus("Network error while sending your request. Please try again.", "error");
    } finally {
      submitButton.disabled = false;
      submitButton.textContent = originalLabel;
    }
  });
});
