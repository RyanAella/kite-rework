import { fetchFromJson } from "../../shared-services/fetch-service.js";
import { ImageLoadingService } from "../../shared-services/image-loading-service.js";
import { TermsConsentScene } from "../terms-consent-scene/terms-consent-scene.js";
import { loadMappings } from "../../shared-services/mapping-service.js";
import { uiAsset } from "../../shared-services/ui-asset-service.js";

// Global cache für novels data
window.novelsCache = null;

class LoadingScene extends HTMLElement {

  async connectedCallback() {

    // html body
    this.innerHTML = `
                <div class="relative h-full w-full bg-blue-ud bg-cover">
            
                    <img src="${uiAsset('logo.rkiso.white')}" alt="reallabor ki im sozialwesen" class="pointer-events-none object-contain" style="position: absolute; left: 50%; top: 48%; transform: translate(-50%, -50%); width: 65%;">

                    <img src="${uiAsset('logo.rkiso')}" alt="R-KISO Logo" class="pointer-events-none object-contain" style="position: absolute; left: 50%; top: 52.5%; transform: translate(-50%, -50%); width: 65%; filter: drop-shadow(0 6px 18px rgba(0,0,0,.25));">
                    
                        <div class="bg-white rounded-full overflow-hidden" style="position: absolute; left: 50%; top: 58%; transform: translate(-50%, -50%); width: 65%; height: 3cqw; box-shadow: 0 6px 18px rgba(0,0,0,.25);">
    
              <!-- Green progress filler (wie Unity-Original) -->
              <div id="progress-bar" class="h-full w-0" style="background: #00A65C; transition: width .2s ease;"></div>
    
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
    fetch("assets/json/novels.json").catch(() => {});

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

