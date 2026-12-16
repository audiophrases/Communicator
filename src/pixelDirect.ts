import { useEffect, useState } from 'react';

// The manifest is an explicit word-to-file registry, not a guessed slug lookup.
// The opt-in preview includes approved and manually authored rendered entries.
// Rendered means technically validated but not visually approved.
export type PixelDirectEntry = {
    word: string;
    file: string;
    status: 'approved' | 'rendered';
    sha256: string;
};

type Registry = Map<string, string>;
const normalize = (word: string) => word.trim().toLowerCase();
let manifestPromise: Promise<Registry> | null = null;
let loadedRegistry: Registry | null = null;

function loadRegistry(): Promise<Registry> {
    if (loadedRegistry) return Promise.resolve(loadedRegistry);
    if (!manifestPromise) {
        manifestPromise = fetch('/pixel-direct/manifest.json?v=2', { cache: 'no-store' })
            .then(res => res.ok ? res.json() : null)
            .then((data: unknown) => {
                const registry: Registry = new Map();
                const duplicates = new Set<string>();
                if (Array.isArray(data)) {
                    for (const entry of data as PixelDirectEntry[]) {
                        if ((entry?.status !== 'approved' && entry?.status !== 'rendered') || typeof entry.word !== 'string' || typeof entry.file !== 'string' || typeof entry.sha256 !== 'string') continue;
                        if (!/^[a-z0-9_]+\.gif$/.test(entry.file) || !/^[a-f0-9]{64}$/.test(entry.sha256)) continue;
                        const word = normalize(entry.word);
                        if (!word) continue;
                        if (registry.has(word) || duplicates.has(word)) {
                            registry.delete(word);
                            duplicates.add(word);
                            continue;
                        }
                        registry.set(word, `/pixel-direct/${entry.file}?v=${entry.sha256}`);
                    }
                }
                return registry;
            })
            .catch(() => new Map<string, string>())
            .then(registry => { loadedRegistry = registry; return registry; });
    }
    return manifestPromise;
}

export function usePixelDirectUrl(word: string | undefined, enabled: boolean): string | undefined {
    const [registry, setRegistry] = useState<Registry | null>(() => loadedRegistry);
    useEffect(() => {
        if (!enabled) return;
        let active = true;
        void loadRegistry().then(value => { if (active) setRegistry(value); });
        return () => { active = false; };
    }, [enabled]);
    return enabled && word ? (registry ?? loadedRegistry)?.get(normalize(word)) : undefined;
}
