/* QA Wrap — local-first QA toolkit in the ISTQB shape. */
/**
 * The view follows the caret in a one-line box, whatever the language.
 * Chrome scrolls a long text to the line's end in the BOX's direction, so Arabic typed in a left-to-right box showed
 * its first words and hid the ones being written. The box takes the direction of its text; an empty box keeps the
 * page's (the CSS rule asks for :not(:placeholder-shown)), so the placeholder never moves.
 */
const STRONG = /[A-Za-z\u00C0-\u024F\u0370-\u052F]|([\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFC])/;

/** 'rtl' | 'ltr' from the first letter, '' when there is none (digits, spaces, signs). */
export function textDir(text) {
  const m = STRONG.exec(String(text ?? ''));
  return !m ? '' : m[1] ? 'rtl' : 'ltr';
}

/** Give the box its text's direction. When that changes with the caret at the end (a paste), show the end. */
export function followCaret(input) {
  const dir = textDir(input.value);
  if (dir === (input.dataset.textDir || '')) return;
  if (dir) input.dataset.textDir = dir; else delete input.dataset.textDir;
  if (input.selectionEnd === input.value.length) input.scrollLeft = (getComputedStyle(input).direction === 'rtl' ? -1 : 1) * input.scrollWidth;
}

if (typeof document !== 'undefined') {
  for (const input of document.querySelectorAll('input[data-follow-caret]')) {
    for (const ev of ['input', 'focus']) input.addEventListener(ev, () => followCaret(input));
  }
}
