import {
  escapeHtml,
  renderDocumentSections,
} from "../../shared-services/shared-document-page-service.js";

// The sections for the About Kite content component
const ABOUT_KITE_SECTIONS = [
  {
    heading: "Was ist diese App?",
    paragraphs: [
      "Dies ist eine gamifizierte Web-App. Du schlüpfst in die Rolle einer Führungskraft und erlebst verschiedene Gespräche mit Mitarbeitenden in deinem Team. Dabei trainierst du Reflexion und Handlungskompetenz in solchen Gesprächen.",
    ],
  },
  {
    heading: "Für wen ist diese App gedacht?",
    paragraphs: [
      "Die Anwendung richtet sich an Führungskräfte, die in spielerischer Weise ihre Kompetenz in Dialogen trainieren wollen. Die Nutzenden erleben verschiedene Gespräche mit Mitarbeitenden, die auf unterschiedliche Weise schwierig sein können und reflektieren diese Gespräche anschließend mithilfe des KI-generierten Feedbacks.",
    ],
  },
  {
    heading: "Wozu dient diese App?",
    paragraphs: [
      "Die App hilft dir, eine hilfreiche Gesprächshaltung in Gesprächen mit Mitarbeitenden einzuüben. In einem Dialog geht es zum Beispiel um ein Konfliktgespräch mit einem Mitarbeiter, der ein Reporting wiederholt zu spät und fehlerhaft abgegeben hat. Hier kannst du ausprobieren, welche Haltung dir hilft um für die Zukunft pünktliche und ordentliche Ergebnisse zu vereinbaren. In einem anderen Dialog übst du, wie du Mitarbeitende mit einer ablehnenden Haltung gegenüber KI auf eine hilfreiche Weise ermutigen kannst, KI-Tools zu erkunden und für die Arbeit zu nutzen.",
    ],
  },
  {
    heading: "Wie kam es zu dieser App?",
    paragraphs: [
      "Die Anwendung wurde entwickelt auf der Basis von KITE, einer App zu Diskriminierungserfahrungen von Gründerinnen. Die App zu \"Führung im Dialog\" überträgt die Funktionsweise von KITE auf das Training von Dialogkompetenz für Führungskräfte.",
    ],
  },
  {
    heading: "Wie funktionieren die Visual Novels?",
    paragraphs: [
      "Eine Visual Novel ist eine interaktive Erzählform aus Text und Bildern. Du triffst Dialogentscheidungen und bestimmst den Verlauf. Du schlüpfst in die Rolle einer Führungskraft und erlebst Gespräche mit Mitarbeitenden.",
    ],
  },
  {
    heading: "Wie funktioniert das KI-Feedback?",
    paragraphs: [
      "Nach jedem Dialog erhältst du ein KI-basiertes Feedback. Die KI analysiert die Gespräche, weist auf typische Schwierigkeiten und Herausforderungen in den Gesprächen hin und zeigt Strategien mit Vor- und Nachteilen auf. Eine Übersicht und Erklärung der trainierten Inhalte findest du in der Wissensbasis.",
    ],
  },
  {
    heading: "Wie kannst du deinen Fortschritt verfolgen?",
    paragraphs: [
      "Im Archiv findest du gespielte Dialoge und Analysen. Du kannst dir Novels merken, sie erneut spielen und sehen, welche Entscheidungen du schon ausprobiert hast.",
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
      "Gehe zur Novel-Auswahl. Wähle eine Visual Novel und tauche in die Geschichte ein. Erlebe hautnah, was es bedeutet, gegen Diskriminierung anzutreten.",
    ],
  },
  {
    heading: "Wie kann ich mehr erfahren?",
    paragraphs: [
      "Wenn du zunächst noch mehr über KITE erfahren möchtest, spiele die Einstiegs-Novel.",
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
      <svg viewBox="0 0 296 266" class="absolute inset-0 z-0 h-full w-full overflow-visible">
        <path
          d="M 96.5,0 L 209.5,0 Q 229.5,0 239.5,17.3 L 296,115.7 Q 306,133 296,150.3 L 239.5,248.7 Q 229.5,266 209.5,266 L 96.5,266 Q 76.5,266 66.5,248.7 L 10,150.3 Q 0,133 10,115.7 L 66.5,17.3 Q 76.5,0 96.5,0 Z"
          fill="${fill}"
          stroke="${stroke}"
          stroke-width="12"
        />
      </svg>
      <div class="relative z-10 w-[80%] select-none pointer-events-none text-center text-[3.6cqw] font-semibold text-white" style="text-wrap: balance">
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
    <p class="user-font mb-[3.2cqw] font-semibold text-[#0b1a2d]">
    </p>
    ${renderDocumentSections(ABOUT_KITE_SECTIONS, { variant: "documentUserScalable" })}
    <div class="mt-[8cqw] flex w-full max-w-full flex-col items-center gap-[3.2cqw]">
      <button type="button" data-about-nav="novel-selector-scene"
        class="w-[62cqw] max-w-full rounded border-[0.1cqw] border-transparent bg-[#0B1A2D] px-[1.8cqw] py-[3.2cqw] text-center text-[3.2cqw] font-bold uppercase tracking-wider text-white transition-opacity active:opacity-80">
        ZUR NOVEL-AUSWAHL
      </button>
      <button type="button" data-about-nav="einstieg"
        class="w-[62cqw] max-w-full rounded border-[0.1cqw] border-[#0B1A2D] bg-transparent px-[1.8cqw] py-[3.2cqw] text-center text-[3.2cqw] font-bold uppercase tracking-wider text-[#0B1A2D] transition-opacity active:opacity-80">
        ZUR EINSTIEGSNOVEL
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
