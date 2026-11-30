// Scène animée en pixel art, dans l'angle bas du menu (#192) : le tigre de l'équipe sur un chemin, une montagne, des
// obstacles, une rivière, puis à la pêche. Décorative : cachée aux lecteurs d'écran, sans focus, sans réseau ni
// stockage. 12 images par seconde ; arrêtée quand l'onglet est caché ou le menu invisible ; une seule image fixe avec
// prefers-reduced-motion. Le dessin est dans ../scene/scene.js.

import { useEffect, useRef } from "react";
import { L, H, FPS, DUREE, dessiner } from "../scene/scene.js";

const IMAGE_FIXE = 2.5; // instant montré sans animation : le tigre en pleine course

export default function ScenePixel() {
  const toile = useRef(null);

  useEffect(() => {
    const canevas = toile.current;
    const ctx = canevas?.getContext("2d");
    if (!ctx) return undefined;
    const calme = window.matchMedia("(prefers-reduced-motion: reduce)");
    const debut = performance.now();
    let visible = false;
    let boucle = 0;
    let derniere = -1;

    function peindre(maintenant) {
      boucle = requestAnimationFrame(peindre);
      const n = Math.floor(((maintenant - debut) / 1000) * FPS);
      if (n === derniere) return;
      derniere = n;
      dessiner(ctx, (n / FPS) % DUREE);
    }
    function arreter() {
      if (boucle) cancelAnimationFrame(boucle);
      boucle = 0;
    }
    function actualiser() {
      arreter();
      if (calme.matches) dessiner(ctx, IMAGE_FIXE);
      else if (visible && !document.hidden) boucle = requestAnimationFrame(peindre);
    }

    dessiner(ctx, IMAGE_FIXE); // jamais de cadre vide avant la première image
    const observateur = new IntersectionObserver(([entree]) => {
      visible = entree.isIntersecting;
      actualiser();
    });
    observateur.observe(canevas);
    calme.addEventListener("change", actualiser);
    document.addEventListener("visibilitychange", actualiser);
    return () => {
      arreter();
      observateur.disconnect();
      calme.removeEventListener("change", actualiser);
      document.removeEventListener("visibilitychange", actualiser);
    };
  }, []);

  // largeur fixe à deux fois la grille : chaque pixel du dessin tombe sur deux pixels entiers de l'écran ; le filet est
  // une ombre, pour ne pas rogner la surface du canevas
  return (
    <div aria-hidden="true" className="flex justify-center pt-1">
      <canvas
        ref={toile}
        width={L}
        height={H}
        role="presentation"
        className="rounded-[10px]"
        style={{ width: L * 2, maxWidth: "100%", height: "auto", imageRendering: "pixelated", boxShadow: "0 0 0 1px var(--color-bordure)" }}
      />
    </div>
  );
}
