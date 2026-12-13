import { useEffect, useState } from 'react';

export type PixelDirectEntry = {
  word: string;
  slug: string;
  file: string;
  kind: string;
  ca?: string;
  pages: string[];
  source: 'prototype' | 'generated';
  width: number;
  height: number;
  frames: number;
  bytes: number;
};

const slugCache = new Map<string, string>();

export function pixelDirectSlug(word: string): string {
  const cached = slugCache.get(word);
  if (cached) return cached;
  const slug = word.toLowerCase().replace(/[^a-z0-9]+/g, '_').replace(/^_+|_+$/g, '') || 'item';
  slugCache.set(word, slug);
  return slug;
}

export function pixelDirectUrl(word: string): string {
  return `/pixel-direct/${encodeURIComponent(pixelDirectSlug(word))}.gif`;
}

let manifestPromise: Promise<Set<string>> | null = null;
let loadedSlugs: Set<string> | null = null;

function loadManifestSlugs(): Promise<Set<string>> {
  if (loadedSlugs) return Promise.resolve(loadedSlugs);
  if (!manifestPromise) {
    manifestPromise = fetch('/pixel-direct/manifest.json')
      .then(res => (res.ok ? res.json() : null))
      .then((data: PixelDirectEntry[] | null) => {
        const set = new Set<string>();
        if (Array.isArray(data)) {
          for (const item of data) {
            if (item?.slug) set.add(String(item.slug));
            else if (item?.word) set.add(pixelDirectSlug(String(item.word)));
          }
        }
        loadedSlugs = set;
        return set;
      })
      .catch(() => {
        const empty = new Set<string>();
        loadedSlugs = empty;
        return empty;
      });
  }
  return manifestPromise;
}

export function usePixelDirectUrl(word: string | undefined, enabled: boolean): string | undefined {
  const [available, setAvailable] = useState<boolean>(() => Boolean(word && loadedSlugs?.has(pixelDirectSlug(word))));

  useEffect(() => {
    if (!enabled || !word) {
      setAvailable(false);
      return;
    }
    const slug = pixelDirectSlug(word);
    if (loadedSlugs) {
      setAvailable(loadedSlugs.has(slug));
      return;
    }
    let active = true;
    void loadManifestSlugs().then(set => {
      if (active) setAvailable(set.has(slug));
    });
    return () => { active = false; };
  }, [word, enabled]);

  if (!enabled || !word || !available) return undefined;
  return pixelDirectUrl(word);
}
