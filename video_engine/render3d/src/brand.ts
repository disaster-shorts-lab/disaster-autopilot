/** Identidad visible del canal. Debe coincidir con channel.json (lo comprueba video_engine/tests/test_channel.py). */
export const BRAND = "MAYDAY ATLAS";
export const LABEL_KIND = "INCIDENT";
export const brandLabel = (kind: string) => `${BRAND} / ${LABEL_KIND} ${kind}`;
