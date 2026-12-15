import {
  escapeHtml,
  renderDocumentSections,
} from "../../shared-services/shared-document-page-service.js";

// The sections for the About Kite content component
const ABOUT_KITE_SECTIONS = [
  {
    heading: "Was ist diese App?",
    paragraphs: [
      "Dies ist eine gamifizierte Web-App. Du schlüpfst in verschiedene Rollen und führst Gespräche mit unterschiedlichen Gesprächspartner*innen, die auf verschiedene Weise herausfordernd sein können. Dabei trainierst du Reflexion und Handlungskompetenz in Gesprächen.",
      "Diese Anwendung ist zunächst eine Testversion. Mit ihr übertragen wir ein erprobtes System – die App KITE – auf ein neues Anwendungsfeld, nämlich verschiedene Arten von herausfordernden Gesprächen. In spielerischer Weise tauchen die Nutzenden in verschiedene Gesprächssituationen ein und reflektieren anschließend die genutzten Gesprächshaltungen und gewählte Aussagen mithilfe des KI-generierten Feedbacks.",
    ],
  },
  {
    heading: "Wie kam es zu dieser App?",
    paragraphs: [
      "Die Anwendung wurde entwickelt auf der Basis von KITE, einer App zu Diskriminierungserfahrungen von Gründerinnen. Die vorliegende App prüft, inwieweit die Funktionsweise von KITE anpassbar ist für verschiedene Anwendungsfälle im Bereich des Sozialwesens.",
    ],
  },
  {
    heading: "Wie funktionieren die Visual Novels?",
    paragraphs: [
      "Eine Visual Novel ist eine interaktive Erzählform aus Text und Bildern. Du triffst Dialogentscheidungen und bestimmst den Verlauf. Du schlüpfst in die Rolle einer Fachkraft und erlebst die Gespräche mit den verschiedenen Klient*innen.",
    ],
  },
  {
    heading: "Wie funktioniert das KI-Feedback?",
    paragraphs: [
      "Nach jedem Dialog erhältst du ein KI-basiertes Feedback. Die KI analysiert die Gespräche, weist auf Vorurteile hin (z.B. Erwartungen an Töchter, traditionelle Rollenverteilung in Familien) und zeigt Strategien mit Vor- und Nachteilen auf. Eine Übersicht und Erklärung der verschiedenen Biases findest du in der Wissensbasis.",
    ],
  },
  {
    heading: "Wer hat die Anwendung entwickelt?",
    paragraphs: [
      "Die Anwendung wurde an der Hochschule Heilbronn im Lab für Sozioinformatik von einem Team unter Leitung von Prof. Dr. Nicola Marsden entwickelt.",
    ],
  },
  {
    heading: "Wie kann ich starten?",
    paragraphs: [
      "Gehe zur Novel-Auswahl. Wähle eine Visual Novel und tauche in die Geschichte ein.",
    ],
  },
  {
    heading: "Wie kann ich mehr erfahren?",
    paragraphs: [
      "Wenn du zunächst noch mehr erfahren möchtest, spiele die Einstiegs-Novel.",
    ],
  },
];

/**
 * Build the HTML for the hexagon
 * @param {Object} novel The novel which defines the Hexes colour sceme
 * @returns The HTML Element
 */
function buildAboutKiteHexHtml(novel) {
  const fill = novel.novelColor ?? "#aa1c02";
  const stroke = novel.novelFrameColor ?? "#d04c03";
  const title = escapeHtml(novel.title ?? "Mehr zu dieser App");
  return `
    <div class="relative mx-auto flex h-[26.6cqw] w-[29.6cqw] items-center justify-center">
      <svg viewBox="5 0 296 266" class="absolute inset-0 z-0 h-full w-full overflow-visible">
        <path
          d="M 96.5,0 L 209.5,0 Q 229.5,0 239.5,17.3 L 296,115.7 Q 306,133 296,150.3 L 239.5,248.7 Q 229.5,266 209.5,266 L 96.5,266 Q 76.5,266 66.5,248.7 L 10,150.3 Q 0,133 10,115.7 L 66.5,17.3 Q 76.5,0 96.5,0 Z"
          fill="${fill}"
          stroke="${stroke}"
          stroke-width="12"
        />
      </svg>
      <div class="relative z-10 w-[80%] select-none pointer-events-none text-center text-[3.6cqw] font-semibold text-white" style="text-wrap: balance; line-height: 1.25;">
        ${title}
      </div>
    </div>
  `;
}
/**
 * Build the HTML for the content component
 * @param {Object} introNovel The Specification of the Intro Novel
 * @returns The HTML Element
 */
export function buildAboutKiteContentComponent(introNovel) {
  return `
    <div class="flex w-full justify-center pb-[4cqw] pt-[4cqw]">
      ${buildAboutKiteHexHtml(introNovel)}
    </div>
    ${renderDocumentSections(ABOUT_KITE_SECTIONS, { variant: "documentUserScalable" })}
    <div class="mt-[8cqw] flex w-full max-w-full flex-col items-center gap-[3.2cqw]">
      <button type="button" data-about-nav="novel-selector-scene"
        class="w-[62cqw] max-w-full rounded border-[0.1cqw] border-transparent bg-[#0B1A2D] px-[1.8cqw] py-[3.2cqw] text-center text-[3.2cqw] font-bold uppercase tracking-wider text-white transition-opacity active:opacity-80">
        ZUR NOVEL-AUSWAHL
      </button>
      <button type="button" data-about-nav="einstieg"
        class="w-[62cqw] max-w-full rounded border-[0.1cqw] border-[#0B1A2D] bg-transparent px-[1.8cqw] py-[3.2cqw] text-center text-[3.2cqw] font-bold uppercase tracking-wider text-[#0B1A2D] transition-opacity active:opacity-80">
        ZUR EINSTIEGS-NOVEL
      </button>
      <button type="button" data-about-nav="knowledge"
        class="w-[62cqw] max-w-full rounded border-[0.1cqw] border-[#0B1A2D] bg-transparent px-[1.8cqw] py-[3.2cqw] text-center text-[3.2cqw] font-bold uppercase tracking-wider text-[#0B1A2D] transition-opacity active:opacity-80">
        ZUR WISSENSBASIS
      </button>
    </div>
  `;
}

/**
 * Connect functionalities to the buttons
 * @param {HTMLElement} hostEl the Element that contains the buttons
 * @param {Object} introNovel The Specification of the Intro Novel
 */
export function wireAboutKiteContentNavigation(hostEl, introNovel) {
  
  // Wire the novel selector button
  hostEl.querySelector('[data-about-nav="novel-selector-scene"]')?.addEventListener(
    "click",
    () => {
      hostEl.dispatchEvent(
        new CustomEvent("sm-switch-scene", {
          detail: { scene: "novel-selector-scene" },
          bubbles: true
        }),
      );
    },
  );

  // Wire the intro novel button
  hostEl.querySelector('[data-about-nav="einstieg"]')?.addEventListener(
    "click",
    () => {
      hostEl.dispatchEvent(
        new CustomEvent("sm-switch-scene", {
          detail: {
            scene: "novel-scene",
            args: { novel: introNovel, needBaseHeader: false},
          },
          bubbles: true
        }),
      );
    },
  );

  // Wire the knowledge button
  hostEl.querySelector('[data-about-nav="knowledge"]')?.addEventListener(
    "click",
    () => {
      hostEl.dispatchEvent(
        new CustomEvent("sm-switch-scene", {
          detail: { scene: "knowledge-scene" },
          bubbles: true
        }),
      );
    },
  );
}
