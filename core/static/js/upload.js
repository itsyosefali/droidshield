
  document.querySelector("form").addEventListener("submit", function(e) {
  e.preventDefault();
  const selectedTools = [...document.querySelectorAll('input[name="tools"]:checked')]
                       .map(el => el.value);
    
   document.getElementById("results-placeholder").innerHTML = `
      <ul>
        ${selectedTools.map(tool => `<li>✅ ${tool.toUpperCase()} scan started…</li>`).join("")}
      </ul>
    `;
  });
