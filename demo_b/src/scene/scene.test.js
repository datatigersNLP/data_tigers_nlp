// Tests de la scène animée du menu (#192) : node --test src/scene/scene.test.js

import test from "node:test";
import assert from "node:assert/strict";
import { L, H, FPS, DUREE, DUREE_ACTE, NB_ACTES, PALETTE, acte, dessiner } from "./scene.js";

// contexte factice : enregistre chaque rectangle avec sa couleur et son opacité
function faux() {
  const appels = [];
  const ctx = {
    globalAlpha: 1,
    couleur: null,
    set fillStyle(v) {
      this.couleur = v;
    },
    get fillStyle() {
      return this.couleur;
    },
    fillRect(x, y, w, h) {
      appels.push([x, y, w, h, this.couleur, this.globalAlpha]);
    },
  };
  return { ctx, appels };
}
const image = (t) => {
  const { ctx, appels } = faux();
  dessiner(ctx, t);
  return appels;
};
const instants = Array.from({ length: DUREE * FPS }, (_, i) => i / FPS);

test("la boucle dure 20 s en cinq actes de 4 s", () => {
  assert.equal(DUREE, 20);
  assert.equal(DUREE_ACTE * NB_ACTES, DUREE);
  assert.deepEqual([0, 3.99, 4, 8, 12, 16, 19.99, 20, -0.5].map(acte), [0, 0, 1, 2, 3, 4, 4, 0, 4]);
});

test("tout rectangle est entier, non vide et dans la grille, sur les 240 images de la boucle", () => {
  for (const t of instants) {
    for (const [x, y, w, h] of image(t)) {
      assert.ok([x, y, w, h].every(Number.isInteger), `non entier à t=${t}`);
      assert.ok(w > 0 && h > 0, `rectangle vide à t=${t}`);
      assert.ok(x >= 0 && y >= 0 && x + w <= L && y + h <= H, `hors grille à t=${t} : ${x},${y},${w},${h}`);
    }
  }
});

test("la palette est fermée : aucune autre couleur que celles de la charte", () => {
  const permises = new Set(Object.values(PALETTE));
  for (const t of instants) for (const a of image(t)) assert.ok(permises.has(a[4]), `couleur ${a[4]} à t=${t}`);
});

test("chaque image commence par couvrir toute la grille : rien ne reste de l'image précédente", () => {
  for (const t of instants) assert.deepEqual(image(t)[0].slice(0, 4), [0, 0, L, H], `t=${t}`);
});

test("le même instant donne la même image, et la boucle se referme sans saut", () => {
  for (const t of [0, 1.25, 4.5, 9.75, 13, 17.5, 19.9]) {
    assert.deepEqual(image(t), image(t), `déterminisme à t=${t}`);
    assert.deepEqual(image(t), image(t + DUREE), `périodicité à t=${t}`);
    assert.deepEqual(image(t), image(t - DUREE), `périodicité arrière à t=${t}`);
  }
});

test("le tigre est visible à chaque acte : au moins 40 pixels d'orange", () => {
  for (let k = 0; k < NB_ACTES; k++) {
    const orange = image(k * DUREE_ACTE + 2)
      .filter((a) => a[4] === PALETTE.tigre)
      .reduce((somme, [, , w, h]) => somme + w * h, 0);
    assert.ok(orange >= 40, `acte ${k + 1} : ${orange} pixels`);
  }
});

test("la scène bouge à chaque acte : au moins la moitié des images diffèrent de la précédente", () => {
  for (let k = 0; k < NB_ACTES; k++) {
    let differentes = 0;
    const n = DUREE_ACTE * FPS - 4; // hors du fondu du début d'acte
    for (let i = 4; i < n + 4; i++) {
      const t = k * DUREE_ACTE + i / FPS;
      if (JSON.stringify(image(t)) !== JSON.stringify(image(t - 1 / FPS))) differentes += 1;
    }
    assert.ok(differentes >= n / 2, `acte ${k + 1} : ${differentes} images sur ${n}`);
  }
});

test("le fondu entre deux scènes est un voile blanc d'opacité décroissante, puis plus rien", () => {
  const debut = image(8.0).at(-1);
  assert.deepEqual(debut.slice(0, 5), [0, 0, L, H, PALETTE.blanc]);
  assert.ok(debut[5] > 0.9 && debut[5] <= 1);
  const milieu = image(8.14).at(-1);
  assert.ok(milieu[5] > 0.4 && milieu[5] < 0.6);
  assert.notDeepEqual(image(8.5).at(-1).slice(0, 5), [0, 0, L, H, PALETTE.blanc]);
});

test("le coût d'une image reste modeste : moins de 1 500 rectangles", () => {
  const plus = Math.max(...instants.map((t) => image(t).length));
  assert.ok(plus < 1500, `maximum observé : ${plus}`);
});
