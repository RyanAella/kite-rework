import { fetchFromJson } from "../../shared-services/fetch-service.js";
import { ImageLoadingService } from "../../shared-services/image-loading-service.js";
import { TermsConsentScene } from "../terms-consent-scene/terms-consent-scene.js";
import { loadMappings } from "../../shared-services/mapping-service.js";

// Global cache für novels data
window.novelsCache = null;

class LoadingScene extends HTMLElement {

  async connectedCallback() {

    // html body
    this.innerHTML = `
          <div class="flex flex-col items-center justify-center h-full w-full bg-blue-ud bg-cover">
            
            <img src="assets/Images/IconsAndLogos/Logo_Fuehrung_im_Gespraech.png" alt="Fuehrung im Dialog Logo" class="pointer-events-none object-contain w-[56%] rounded-[2cqw] mb-[1%]">

            <div class="w-[68%] h-[17%] flex items-start justify-center text-white text-[5cqw] font-bold tracking-wide mb-[12%]">Führung im Dialog</div>

            <!-- Slot mit Button-Hoehe, damit der Uebergang zur Start-Szene nicht springt -->
            <div class="h-[4.6%] flex items-center justify-center mb-[8%]">
              <!-- White progress track -->
              <div class="w-[80cqw] h-[3cqw] bg-white rounded-full overflow-hidden">
    
              <!-- Orange progress filler (Starts at ~8% like the image) -->
              <div 
                  id="progress-bar" 
                  class="h-full w-0 bg-[#f26522] transition-all duration-300 ease-out"
              ></div>
    
            </div>
          </div>
          </div>
        `;

    this.progressBar = this.querySelector('#progress-bar');

    const progressTracker = {totalImageCount: 0, loadedCount: 0}

    const proxy = new Proxy(progressTracker, {
      set: (target, property, value) => {
        target[property] = value;
        if(target["loadedCount"] === target["totalImageCount"]) {
          this.proceedToNextScene();
        } else {
          this.progressBar.style.width = ((target["loadedCount"] * 100) / target["totalImageCount"]) + "%";
        }
        return true;
      }
    });
    
    // Preload novels.json parallel to images to cache it for novel-selector-scene
    fetch("assets/json/novels.json", { cache: "no-cache" }).catch(() => {});

    // Preload mappings parallel to images so pathFinding stays synchronous
    loadMappings().catch(() => {});
    
    await ImageLoadingService.loadImages(proxy);

  }

  /**
   * Proceeds to either the start-scene or terms-content-scene depending on weather the TOS has already been accepted
   */
  async proceedToNextScene() {
    await loadMappings().catch(() => {});
    this.dispatchEvent(
      new CustomEvent("sm-switch-scene", {
        detail: { scene: TermsConsentScene.hasLegalConsentCached() ? "start-scene" : "terms-consent-scene"},
        bubbles: true,
      }),
    );
  }
}

customElements.define("loading-scene", LoadingScene);
