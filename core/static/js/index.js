
  window.loadPage=function loadPage(event, url) 
  {
    event.preventDefault(); // يمنع الانتقال خارج الصفحة
    console.log("Trying to load:", url);
    fetch(url)
      .then(response => response.text())
      .then(html => {
        document.getElementById("main-content").innerHTML = html;
        const imgs = document.querySelectorAll("#main-content img");
      imgs.forEach(img => {
        const src = img.getAttribute("src");
        img.setAttribute("src", src);
      });
      })
      .catch(error => {
        console.error("Error:", error);
        document.getElementById("main-content").innerHTML = "<p>⚠️ Error loading page.</p>";
      });
  }


