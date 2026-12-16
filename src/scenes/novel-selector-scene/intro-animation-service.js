import { moveElements } from './move-elements-service.js';

/**
 * Plays the novel selector into animations.
 * Die Schwenk-Animation startet und endet in der Mitte der Hex-Reihe
 * (wie im KITE-Original), nicht am linken Rand. Bei wenigen Novels wird
 * die Amplitude begrenzt, damit der Schwenk nicht ueber die Rander hinaus laeuft.
 */
export function playIntroAnimation(hexScrollingFactor, viewportSize, hexSizeX) {
  const duration = 3000; // Total time of the animation in millisconds

  const scaledFirstHexPos = (this.firstHexPos - (viewportSize - hexSizeX) / 2) / hexScrollingFactor;
  const scaledLastHexPos = (this.lastHexPos - (viewportSize - hexSizeX) / 2) / hexScrollingFactor;
  const centerPos = (scaledFirstHexPos + scaledLastHexPos) / 2;
  const amplitude = Math.min(2500, (scaledLastHexPos - scaledFirstHexPos) / 2);

  const startTime = performance.now();

  const animate = (currentTime) => {
    if (!this.isAnimatingIntro || this.isDown) return; 

    const elapsed = currentTime - startTime;
    const progress = elapsed / duration;

    if (progress < 1) {
      this.bgPos = centerPos + Math.sin(progress * Math.PI * 2) * amplitude;
      this.boundMovedElements();
      requestAnimationFrame(animate);
    } else {
      this.bgPos = centerPos;
      this.boundMovedElements();
      this.isAnimatingIntro = false;
    }
  };

  requestAnimationFrame(animate);
  this.sceneManager.enterFirstTime = false;
}
