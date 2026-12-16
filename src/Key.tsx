import { createContext, useContext, useState, type CSSProperties } from 'react';
import type { Word } from '../shared/board.ts';
import { usePictureUrl } from './uploadImage.ts';
import { usePixelDirectUrl } from './pixelDirect.ts';

export const PixelDirectContext = createContext<boolean>(false);

// A teacher can set both an SVG and an emoji. Use the emoji if the SVG cannot load.
export function Picture({ word, className = 'key-pic', label }: { word: Pick<Word, 'e' | 's'> & { w?: string }; className?: string; label?: string }) {
    const pixelDirect = useContext(PixelDirectContext);
    const [failed, setFailed] = useState<Set<string>>(() => new Set());
    const gifSrc = usePixelDirectUrl(label ?? word.w, pixelDirect);
    const baseSrc = usePictureUrl(word.s);
    // Failed animation -> original SVG/custom picture -> original emoji.
    const useGif = Boolean(gifSrc && !failed.has(gifSrc));
    const src = useGif ? gifSrc : baseSrc && !failed.has(baseSrc) ? baseSrc : undefined;
    if (src) {
        return <img key={src} className={`${className} sym${useGif ? ' pixel-gif' : ''}`} src={src} alt="" draggable={false} loading="lazy"
            onError={() => setFailed(current => new Set(current).add(src))} />;
    }
    return word.e ? <span className={className} aria-hidden="true">{word.e}</span> : null;
}

// How wide an emoji picture is, in multiples of its font size, so it is drawn as big as the button allows:
// an emoji about 1.25, a Latin letter or digit 0.7 ("💬EN" 2.65), anything else 1.
const segmenter = typeof Intl.Segmenter === 'function' ? new Intl.Segmenter() : null;
function pictureWidth(text: string): number {
    const characters = segmenter ? [...segmenter.segment(text)].map(part => part.segment) : Array.from(text);
    return characters.reduce((width, character) => width
        + (/\p{Extended_Pictographic}|\p{Regional_Indicator}/u.test(character) ? 1.25 : /^[\x20-\x7e]$/.test(character) ? 0.7 : 1), 0);
}

// One word button (shown bigger under the mouse by magnifier.ts). An empty core slot keeps its place but shows nothing (the editor outlines it).
// The picture fills whatever room the word leaves: some students cannot read and go by the pictures.
// starred: the editor marks a page button that is also on Core.
export function Key({ word, onTap, selected, starred }: { word: Word; onTap: () => void; selected?: boolean; starred?: boolean }) {
    const className = `key k-${word.k}${word.w ? '' : ' blank'}${selected ? ' selected' : ''}${starred ? ' starred' : ''}`;
    if (!word.w) return <div className={className} aria-hidden="true" onClick={onTap} />;
    return (
        <button className={className} onClick={onTap} data-ca={word.ca || undefined}>
            {starred && <span className="key-star" title="Starred: also on Core">★</span>}
            {(word.s || word.e || word.w) && <span className="key-art" style={{ '--picture-width': pictureWidth(word.e ?? '') || 1.25 } as CSSProperties}>
                <Picture word={word} label={word.w} />
            </span>}
            <span className={`key-word${word.w.length > 8 ? ' long' : ''}${word.w === '?' ? ' mark' : ''}`}>{word.w}</span>
        </button>
    );
}
