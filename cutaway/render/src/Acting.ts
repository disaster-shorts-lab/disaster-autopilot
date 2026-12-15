/** La cadera no se desplaza. Recupera la altura máxima sin superarla en el rebote. */
export function squash(bt: number, pose: string, mood: string) {
  if (bt < 0 || bt >= 0.6 || !["panic", "cheer", "recoil"].includes(pose) && !["shock", "scared"].includes(mood)) return 0;
  const phase = bt / 0.6;
  return 0.15 * (1 - phase) ** 2 * Math.sin(2 * Math.PI * phase) ** 2;
}
