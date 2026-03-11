function bilgileriGoster() { 
    const infoArea = document.getElementById("info-area");
    const btn = document.getElementById("toggle-btn");

    
    if (infoArea.style.display === "none" || infoArea.style.display === "") {
        infoArea.style.display = "block";
        btn.innerText = "Bilgileri Gizle";
        btn.style.background = "#e74c3c";
    } else {
        infoArea.style.display = "none";
        btn.innerText = "Bilgileri Gör";
        btn.style.background = "#3498db";

    }
}