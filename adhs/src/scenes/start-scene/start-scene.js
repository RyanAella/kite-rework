import { fetchFromJson } from "../../shared-services/fetch-service.js";
import { uiAsset } from "../../shared-services/ui-asset-service.js";

class StartScene extends HTMLElement {

  connectedCallback() {

    this.innerHTML = `
          <div class="relative h-full w-full bg-blue-ud bg-cover">
            
            <img src="${uiAsset('logo.rkiso.white')}" alt="reallabor ki im sozialwesen" class="pointer-events-none object-contain" style="position: absolute; left: 50%; top: 48%; transform: translate(-50%, -50%); width: 65%;">

            <img src="${uiAsset('logo.rkiso')}" alt="R-KISO Logo" class="pointer-events-none object-contain" style="position: absolute; left: 50%; top: 52.5%; transform: translate(-50%, -50%); width: 65%; filter: drop-shadow(0 6px 18px rgba(0,0,0,.25));">

            <button id="start-btn" class="w-[32.4%] h-[4.6%] border-[0.5cqw] border-white text-white flex items-center justify-center rounded-[0.6cqw]" style="position: absolute; left: 50%; top: 65%; transform: translate(-50%, -50%);">
              <span class="text-[3cqw]">STARTEN</span>
            </button>
          </div>
        `;

    // add event listener for the button
    const btn = this.querySelector('#start-btn');
    btn.addEventListener('click', async () => {
      
      try {
        const data = await fetchFromJson("assets/json/novels.json");
        const einstiegNovel = data.visualNovels.find(novel => novel.name === "Einstieg");

        this.dispatchEvent(
          new CustomEvent("sm-switch-scene", {
            detail: {
              scene: "novel-scene",
              args: {
                novel: einstiegNovel,
                needBaseHeader: true,
              }
            },
            bubbles : true
          })
        );
      } catch (error) {
        console.error("Error loading novels.json:", error);
      }
    });
  }
}

customElements.define("start-scene", StartScene);
