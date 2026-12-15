import { fetchFromJson } from "../../shared-services/fetch-service.js";

class StartScene extends HTMLElement {

  connectedCallback() {

    this.innerHTML = `
          <div class="flex flex-col items-center justify-center h-full w-full bg-blue-ud bg-cover">
            
            <img src="assets/Images/IconsAndLogos/Logo_Fuehrung_im_Gespraech.png" alt="Fuehrung im Dialog Logo" class="pointer-events-none object-contain w-[56%] rounded-[2cqw] mb-[1%]">

            <div class="w-[68%] h-[17%] flex items-start justify-center text-white text-[5cqw] font-bold tracking-wide mb-[12%]">Führung im Dialog</div>

            <button id="start-btn" class="w-[32.4%] h-[4.6%] border-[0.5cqw] border-white text-white flex items-center justify-center rounded-[0.6cqw] mb-[8%]">
              <span class="text-[3cqw]">STARTEN</span>
            </button>
          </div>
        `;

    // add event listener for the button
    const btn = this.querySelector('#start-btn');
    const btnLabel = btn.querySelector('span');
    btn.addEventListener('click', async () => {

      // Sichtbares Feedback statt stummem Versagen (UX + Diagnose ohne Console)
      btnLabel.textContent = "Lädt...";
      btn.style.opacity = "0.6";

      try {
        const data = await fetchFromJson("assets/json/novels.json");
        const einstiegNovel = data.visualNovels.find(novel => novel.name === "Einstieg");

        if (!einstiegNovel) {
          btnLabel.textContent = "Fehler: Einstieg fehlt";
          btn.style.opacity = "1";
          return;
        }

        this.dispatchEvent(
          new CustomEvent("sm-switch-scene", {
            detail: {
              scene: "novel-scene",
              args: {
                novel: einstiegNovel,
                needBaseHeader: true,
              },
            },
            bubbles: true,
          })
        );
      } catch (error) {
        console.error("Error loading novels.json:", error);
        btnLabel.textContent = "Fehler: " + (error && error.message ? error.message : "unbekannt");
        btn.style.opacity = "1";
      }
    });
  }
}

customElements.define("start-scene", StartScene);
