// Scène animée du menu (#192) : le tigre de l'équipe parcourt un chemin, une montagne, des obstacles qu'il saute, une
// rivière en barque, puis il pêche. Boucle de 20 s en cinq actes de 4 s, dessinée au pixel près sur une grille de
// 120 x 48 à partir de rectangles : ni image, ni requête, ni bibliothèque. Fonction pure du temps, sans état : le même
// instant donne toujours la même image (scene.test.js). Copie identique dans front/ et demo_b/ (contrôlée au #192).

export const L = 120;
export const H = 48;
export const FPS = 12;
export const DUREE_ACTE = 4;
export const NB_ACTES = 5;
export const DUREE = DUREE_ACTE * NB_ACTES;

// palette fermée : celle du site (vert profond, papier chaud) et du logo (orange du tigre, crème, encre)
export const PALETTE = {
  ciel: "#DCEBE5", ciel2: "#CBE1D8", soleil: "#FFE9A8", blanc: "#FFFFFF",
  loin: "#A9C9BC", colline: "#7FB59E", herbe: "#3E8A6F", herbeFoncee: "#17604A",
  sol: "#D9B97C", solFonce: "#B98B4F", roche: "#8C8479", rocheClaire: "#B3ABA0", rocheFoncee: "#6F685F",
  eau: "#8DB7C0", eauClaire: "#BDD9DE", eauFoncee: "#5F98A6",
  bois: "#8A5A33", boisClair: "#B07A48", drapeau: "#E2704A", poisson: "#C9D6DA", poissonFonce: "#3F7F8F",
  tigre: "#F39A33", creme: "#FFF4D8", rayure: "#2A1F1A", nez: "#1E1916",
};
const C = PALETTE;

const V = 34; // défilement du décor, en pixels par seconde
const SOL_Y = 34; // ligne du sol et de l'eau
const mod = (a, n) => ((a % n) + n) % n;
const bosse = (wx, debut, largeur, hauteur) => {
  const s = (wx - debut) / largeur;
  return s <= 0 || s >= 1 ? 0 : hauteur * (0.5 - 0.5 * Math.cos(2 * Math.PI * s));
};
const ease = (p) => 1 - (1 - p) * (1 - p);

// pinceau : tout rectangle est arrondi puis borné à la grille, donc rien ne sort jamais du canevas
function pinceau(ctx) {
  let courante = null;
  const r = (x, y, w, h, couleur) => {
    const x0 = Math.max(0, Math.round(x));
    const y0 = Math.max(0, Math.round(y));
    const x1 = Math.min(L, Math.round(x) + Math.round(w));
    const y1 = Math.min(H, Math.round(y) + Math.round(h));
    if (x1 <= x0 || y1 <= y0) return;
    if (couleur !== courante) {
      ctx.fillStyle = couleur;
      courante = couleur;
    }
    ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
  };
  // segment de Bresenham, un pixel à la fois
  const ligne = (ax, ay, bx, by, couleur) => {
    let x = Math.round(ax);
    let y = Math.round(ay);
    const x1 = Math.round(bx);
    const y1 = Math.round(by);
    const dx = Math.abs(x1 - x);
    const dy = -Math.abs(y1 - y);
    const sx = x < x1 ? 1 : -1;
    const sy = y < y1 ? 1 : -1;
    let err = dx + dy;
    for (;;) {
      r(x, y, 1, 1, couleur);
      if (x === x1 && y === y1) break;
      const e2 = 2 * err;
      if (e2 >= dy) {
        err += dy;
        x += sx;
      }
      if (e2 <= dx) {
        err += dx;
        y += sy;
      }
    }
  };
  return { r, ligne };
}

function decorCiel({ r }, t, decalLoin) {
  r(0, 0, L, H, C.ciel);
  r(0, 22, L, 12, C.ciel2);
  r(99, 6, 4, 6, C.soleil);
  r(98, 7, 6, 4, C.soleil);
  for (const [base, y, vit] of [[20, 7, 3], [80, 13, 2]]) {
    const x = mod(base - t * vit, L + 24) - 12;
    r(x, y, 10, 2, C.blanc);
    r(x + 2, y - 1, 5, 1, C.blanc);
  }
  // montagnes lointaines : deux dents de scie qui se recouvrent, avec un bonnet blanc sur les plus hautes
  for (let x = 0; x < L; x++) {
    const wx = x + decalLoin;
    const a = 15 - Math.abs(mod(wx, 56) - 28) * (15 / 28);
    const b = 11 - Math.abs(mod(wx + 17, 88) - 44) * (11 / 44);
    const h = Math.max(a, b, 0);
    if (h < 1) continue;
    const haut = Math.round(SOL_Y - h);
    r(x, haut, 1, SOL_Y - haut, C.loin);
    if (h > 12) r(x, haut, 1, 2, C.blanc);
  }
}

function arbre({ r }, x, gy) {
  r(x, gy - 4, 1, 4, C.bois);
  r(x - 2, gy - 8, 5, 4, C.herbeFoncee);
  r(x - 1, gy - 10, 3, 2, C.herbeFoncee);
  r(x - 1, gy - 8, 1, 1, C.herbe);
}

// le tigre, de profil, tourné vers la droite ; (x, y) : centre du corps et ligne des pattes ; solEn(colonne) : relief
// sous chaque patte, pour qu'elles touchent la pente (par défaut, un sol plat à la hauteur y)
function tigre({ r }, x, y, pose, f, solEn = null) {
  const bond = pose === "saut";
  const rebond = pose === "course" && f % 2 === 1 ? 1 : 0;
  const yy = y - rebond;
  const q = f % 2;
  r(x - 6, yy - 6, 1, 1, C.tigre);
  r(x - 7, yy - 7, 1, 1, C.tigre);
  r(x - 7, yy - 8, 1, 1, C.tigre);
  r(x - 7 + q, yy - 9, 1, 1, C.rayure);
  r(x - 5, yy - 8, 10, 5, C.tigre);
  r(x - 4, yy - 4, 8, 1, C.creme);
  for (const dx of [-4, -2, 0, 2]) r(x + dx, yy - 8, 1, 3, C.rayure);
  r(x + 4, yy - 11, 6, 5, C.tigre);
  r(x + 4, yy - 12, 1, 1, C.tigre);
  r(x + 8, yy - 12, 1, 1, C.tigre);
  r(x + 6, yy - 11, 1, 2, C.rayure);
  r(x + 8, yy - 8, 2, 2, C.creme);
  r(x + 8, yy - 10, 1, 1, C.nez);
  r(x + 9, yy - 8, 1, 1, C.nez);
  if (pose === "assis") return;
  if (bond) {
    r(x - 5, yy - 3, 3, 1, C.tigre);
    r(x + 2, yy - 3, 3, 1, C.tigre);
    return;
  }
  [x - 4, x - 2, x + 2, x + 3].forEach((lx, i) => {
    const groupe = i === 0 || i === 3 ? 0 : 1;
    if ((f + groupe * 2) % 4 < 2) {
      const bas = solEn ? Math.max(yy - 2, solEn(lx)) : y;
      r(lx, yy - 3, 1, bas - (yy - 3), C.tigre);
      r(lx, bas - 1, 1, 1, C.rayure);
    } else {
      r(lx + 1, yy - 3, 1, 2, C.tigre);
    }
  });
}

function barque({ r }, bx, by) {
  r(bx - 11, by, 23, 1, C.boisClair);
  r(bx - 10, by + 1, 21, 2, C.bois);
  r(bx - 8, by + 3, 17, 1, C.bois);
  r(bx - 12, by - 1, 1, 1, C.boisClair);
  r(bx + 12, by - 2, 1, 2, C.boisClair);
}

function eau({ r }, sx, y0) {
  r(0, y0, L, H - y0, C.eau);
  r(0, H - 4, L, 4, C.eauFoncee);
  for (let k = 0; k < 8; k++) {
    r(mod(k * 17 - sx, L + 17) - 6, y0 + 3, 4, 1, C.eauClaire);
    r(mod(k * 23 + 9 - sx * 1.3, L + 23) - 6, y0 + 7, 3, 1, C.eauClaire);
  }
}

// acte 1 : le chemin
function acteChemin(P, t, s, f) {
  const { r } = P;
  const sx = V * s;
  decorCiel(P, t, sx * 0.15);
  r(0, SOL_Y, L, H - SOL_Y, C.herbe);
  r(0, SOL_Y, L, 3, C.sol);
  for (let k = 0; k < 16; k++) r(mod(k * 8 - sx, 128) - 4, SOL_Y + 1, 2, 1, C.solFonce);
  for (let k = 0; k < 7; k++) {
    const x = mod(k * 37 + 8 - sx * 0.7, 259) - 20;
    if (x > -3 && x < L + 3) arbre(P, x, SOL_Y);
  }
  tigre(P, 30, SOL_Y, "course", f);
}

// acte 2 : la montagne, avec un drapeau au sommet
function acteMontagne(P, t, s, f) {
  const { r } = P;
  const sx = V * s;
  const sol = (wx) => Math.round(SOL_Y - bosse(wx, 40, 120, 22));
  decorCiel(P, t, sx * 0.15 + 30);
  for (let x = 0; x < L; x++) {
    const gy = sol(sx + x);
    const h = SOL_Y - gy;
    r(x, gy, 1, H - gy, h > 9 ? C.roche : C.herbe);
    if (h > 9) r(x, gy + 5, 1, H - gy - 5, C.rocheFoncee);
    r(x, gy, 1, 2, h > 17 ? C.blanc : h > 9 ? C.rocheClaire : C.sol);
  }
  for (let k = 0; k < 6; k++) {
    const wx = k * 37 + 14;
    if (SOL_Y - sol(wx) < 7) arbre(P, wx - sx, sol(wx));
  }
  const fx = 100 - sx;
  const fy = SOL_Y - 22;
  r(fx, fy - 9, 1, 9, C.bois);
  r(fx + 1, fy - 9, 4, 3, C.drapeau);
  tigre(P, 30, sol(sx + 31), "course", f, (lx) => sol(sx + lx));
}

// acte 3 : trois obstacles, que le tigre saute
const OBSTACLES = [{ wx: 64, type: "roche" }, { wx: 108, type: "tronc" }, { wx: 152, type: "roche" }];
function acteObstacles(P, t, s, f) {
  const { r } = P;
  const sx = V * s;
  decorCiel(P, t, sx * 0.15 + 70);
  r(0, SOL_Y, L, H - SOL_Y, C.herbe);
  r(0, SOL_Y, L, 3, C.sol);
  for (let k = 0; k < 16; k++) r(mod(k * 8 - sx, 128) - 4, SOL_Y + 1, 2, 1, C.solFonce);
  let saut = 0;
  for (const o of OBSTACLES) {
    const x = o.wx - sx;
    if (o.type === "roche") {
      r(x - 3, SOL_Y - 4, 6, 4, C.roche);
      r(x - 2, SOL_Y - 5, 4, 1, C.roche);
      r(x - 2, SOL_Y - 4, 2, 1, C.rocheClaire);
    } else {
      r(x - 4, SOL_Y - 3, 9, 3, C.bois);
      r(x - 4, SOL_Y - 3, 1, 3, C.boisClair);
      r(x - 1, SOL_Y - 3, 1, 1, C.boisClair);
    }
    const dx = sx + 30 - o.wx;
    if (Math.abs(dx) < 15) saut = Math.max(saut, Math.round(13 * (1 - (dx / 15) ** 2)));
  }
  tigre(P, 30, SOL_Y - saut, saut > 0 ? "saut" : "course", f);
}

// acte 4 : la rivière, en barque, à la rame
function acteBarque(P, t, s, f) {
  const { r, ligne } = P;
  const sx = V * s * 0.8;
  decorCiel(P, t, sx * 0.15 + 120);
  r(0, 31, L, 3, C.colline);
  for (let k = 0; k < 6; k++) {
    const x = mod(k * 23 - sx * 0.5, 138) - 8;
    r(x, 27, 1, 5, C.herbeFoncee);
    r(x, 26, 1, 1, C.creme);
  }
  eau(P, sx, SOL_Y);
  const bx = 44;
  const by = 33 + (Math.sin(t * 4.2) > 0.2 ? 1 : 0);
  barque(P, bx, by);
  tigre(P, bx - 1, by + 2, "assis", f);
  const bout = Math.round(3 * Math.sin(s * 2 * Math.PI));
  ligne(bx + 4, by - 4, bx + 15 + bout, by + 5, C.boisClair);
  r(bx + 15 + bout, by + 5, 3, 1, C.boisClair);
}

// acte 5 : la pêche, du lancer à la prise
function actePeche(P, t, s, f) {
  const { r, ligne } = P;
  const u = s / DUREE_ACTE;
  decorCiel(P, t, 150);
  r(0, 31, L, 3, C.colline);
  for (let k = 0; k < 6; k++) {
    const x = mod(k * 23 - 5, 138) - 8;
    r(x, 27, 1, 5, C.herbeFoncee);
    r(x, 26, 1, 1, C.creme);
  }
  eau(P, t * 3, SOL_Y);
  const bx = 44;
  const by = 33 + (Math.sin(t * 4.2) > 0.2 ? 1 : 0);
  barque(P, bx, by);
  tigre(P, bx - 1, by + 2, "assis", f);
  const hx = bx + 3;
  const hy = by - 5;
  let bout; // pointe de la canne
  let flot; // flotteur
  if (u < 0.25) {
    const e = u / 0.25;
    bout = { x: hx - 6 + 16 * e, y: hy - 10 + 2 * e };
    flot = { x: bout.x + (hx + 22 - bout.x) * e, y: bout.y + (SOL_Y - bout.y) * e - 8 * Math.sin(Math.PI * e) };
  } else if (u < 0.6) {
    bout = { x: hx + 10, y: hy - 8 };
    flot = { x: hx + 22, y: SOL_Y + (Math.sin(t * 6) > 0.5 ? 1 : 0) };
  } else if (u < 0.75) {
    bout = { x: hx + 10, y: hy - 5 };
    flot = { x: hx + 22, y: SOL_Y + 1 };
    r(bx + 6, by - 17, 1, 3, C.drapeau);
    r(bx + 6, by - 13, 1, 1, C.drapeau);
  } else {
    const p = (u - 0.75) / 0.25;
    bout = { x: hx + 10, y: hy - 12 };
    flot = { x: hx + 22 - 10 * p, y: SOL_Y - 18 * ease(p) };
    if (p < 0.4) {
      r(flot.x - 3, SOL_Y - 1, 1, 1, C.eauClaire);
      r(flot.x + 3, SOL_Y - 2, 1, 1, C.eauClaire);
    }
  }
  ligne(hx, hy, bout.x, bout.y, C.boisClair);
  ligne(bout.x, bout.y, flot.x, flot.y, C.rayure);
  if (u < 0.75) {
    r(flot.x - 1, flot.y - 1, 2, 1, C.drapeau);
    r(flot.x - 1, flot.y, 2, 1, C.creme);
  } else {
    r(flot.x - 2, flot.y, 5, 2, C.poissonFonce);
    r(flot.x - 2, flot.y + 1, 4, 1, C.poisson);
    r(flot.x - 3, flot.y - 1, 1, 4, C.poissonFonce);
    r(flot.x + 1, flot.y, 1, 1, C.nez);
  }
}

const ACTES = [acteChemin, acteMontagne, acteObstacles, acteBarque, actePeche];

// numéro de l'acte (0 à 4) à l'instant t, en secondes
export function acte(t) {
  return Math.floor(mod(t, DUREE) / DUREE_ACTE);
}

// dessine l'image de l'instant t sur un contexte 2D de 120 x 48 ; la première opération couvre toute la grille
export function dessiner(ctx, t) {
  const tt = mod(t, DUREE);
  const k = Math.floor(tt / DUREE_ACTE);
  const s = tt - k * DUREE_ACTE;
  const P = pinceau(ctx);
  ACTES[k](P, tt, s, Math.floor(tt * 8));
  if (s < 0.28) {
    // fondu au blanc entre deux scènes
    ctx.globalAlpha = 1 - s / 0.28;
    P.r(0, 0, L, H, C.blanc);
    ctx.globalAlpha = 1;
  }
}
