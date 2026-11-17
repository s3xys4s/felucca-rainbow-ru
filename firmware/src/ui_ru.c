/* SPDX-License-Identifier: GPL-3.0-only
 * Russian display adapter. It never touches parameter values, saved preset
 * identifiers, MIDI descriptors or audio. Strings in this module are CP1251.
 * Every measurement and draw uses the same converted text. */
#include "ui_ru.h"
static const char *const RU_NOTE[12] = {
    "\304\316", "\304\316#", "\320\305", "\320\305#", "\314\310", "\324\300",
    "\324\300#", "\321\316\313\334", "\321\316\313\334#", "\313\337", "\313\337#", "\321\310"
};
static const char *ru_compact(const char *s)
{
    uint32_t i;
    for (i=0; i<sizeof RU_COMPACT/sizeof RU_COMPACT[0]; i++)
        if (str_eq(s, RU_COMPACT[i].en)) return RU_COMPACT[i].ru;
    return s;
}

/* A known note label, never a bank letter. Keep its octave / chord suffix. */
static const char *ru_note_label(const char *s, char *out, uint32_t cap)
{
    static const uint8_t pitch[7] = {9,11,0,2,4,5,7};
    uint32_t n = 1, pc, p;
    if (s[0] < 'A' || s[0] > 'G') return s;
    pc = pitch[(uint8_t)s[0]-'A'];
    if (s[1] == '#') { pc = (pc+1)%12; n++; }
    str_cpy(out, RU_NOTE[pc], cap);
    p = str_len(out);
    str_cpy(out+p, s+n, cap-p);
    return out;
}

static const char *ru_find(const char *s, uint32_t n, uint32_t hash)
{
    uint32_t lo = 0, hi = sizeof RU_TEXT / sizeof RU_TEXT[0], i;
    while (lo < hi) {
        uint32_t m = (lo + hi) / 2;
        if (RU_TEXT[m].hash == hash) {
            const char *k = RU_TEXT[m].en;
            for (i = 0; i < n && k[i] && k[i] == s[i]; i++);
            return i == n && !k[i] ? RU_TEXT[m].ru : 0;
        }
        if (RU_TEXT[m].hash < hash) lo = m + 1;
        else hi = m;
    }
    return 0;
}

static int ru_word(uint8_t c)
{
    return (c >= 'A' && c <= 'Z') || (c >= 'a' && c <= 'z') ||
           (c >= '0' && c <= '9') || c >= 0x80 || c == '_';
}

static const char *ru_display(const char *s, char *out, uint32_t cap)
{
    uint32_t p = 0;
    while (*s && p + 1 < cap) {
        if (s[0] == 'H' && (uint8_t)s[1] == 0xFC && s[2] == 'g' && p+2 < cap) {
            out[p++] = *s++; out[p++] = (char)0x81; s++; continue;
        }
        const char *best = 0;
        uint32_t n, take = 0, h = 2166136261u;
        /* Longest phrase first; checked source bytes make hash collisions safe. */
        for (n = 0; s[n] && n < 190; n++) {
            const char *tr;
            h = (h ^ (uint8_t)s[n]) * 16777619u;
            if (!ru_word((uint8_t)s[n+1]) && (tr = ru_find(s, n+1, h))) {
                best = tr;
                take = n+1;
            }
        }
        if (best) {
            while (*best && p+1 < cap) out[p++] = *best++;
            s += take;
        } else {
            /* Unknown names and identifiers are copied as a whole word. */
            if (ru_word((uint8_t)*s)) {
                do { out[p++] = *s++; }
                while (*s && ru_word((uint8_t)*s) && p+1 < cap);
            } else out[p++] = *s++;
        }
    }
    out[p] = 0;
    return out;
}
