document.addEventListener("DOMContentLoaded", () => {
  const posts = JSON.parse(document.getElementById("posts-data").textContent);
  const accordion = document.getElementById("postsAccordion");

  document.querySelectorAll(".show-accordion-btn").forEach(button => {
    button.addEventListener("click", () => {
      const postId = button.getAttribute("data-id");
      const post = posts.find(p => p.id === parseInt(postId));

      // Check if accordion item already exists
      if (!document.getElementById(`collapse${postId}`)) {
        const item = document.createElement("div");
        item.className = "accordion-item";
        item.innerHTML = `
          <h2 class="accordion-header" id="heading${postId}">
            <button class="accordion-button collapsed" type="button"
                    data-bs-toggle="collapse" data-bs-target="#collapse${postId}"
                    aria-expanded="false" aria-controls="collapse${postId}">
              ${post.title}
            </button>
          </h2>
          <div id="collapse${postId}" class="accordion-collapse collapse"
               aria-labelledby="heading${postId}" data-bs-parent="#postsAccordion">
            <div class="accordion-body">
              ${post.img_url ? `<img src="${post.img_url}" class="img-fluid mb-3 rounded" alt="${post.title}">` : ""}
              <p>${post.content}</p>
            </div>
          </div>
        `;
        accordion.appendChild(item);
      }

      const collapseEl = document.getElementById(`collapse${postId}`);
      const bsCollapse = new bootstrap.Collapse(collapseEl, { toggle: true });

      collapseEl.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });
});
