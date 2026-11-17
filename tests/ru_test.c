/* Russian display invariants; no device is accessed. */
#include "../web/emu/felucca_web.c"
#include <assert.h>
int main(void)
{
    static const char *const want[12] = {"\304\316","\304\316#","\320\305","\320\305#","\314\310","\324\300","\324\300#","\321\316\313\334","\321\316\313\334#","\313\337","\313\337#","\321\310"};
    uint32_t i,j; char b[192], expected[32]; const char *unit;
    web_nor_erase(); web_boot();
    for(i=0;i<12;i++) {
        assert(!strcmp(kid_note_name(i),want[i]));
        ui_param_format(&TP[P_ROOT],i,b,&unit); assert(!strcmp(b,want[i]));
        param_format(&TP[P_ROOT],i,b,&unit); assert(!strcmp(b,N_NOTE[i]));
        for(j=0;j<2;j++) { favorites.factory[13][0]=j+1; assert(!strcmp(kid_note_name(i),want[i])); }
    }
    for(i=0;i<128;i++) {
        note_name(b,i); snprintf(expected,sizeof expected,"%s%d",want[i%12],(int)(i/12)-1);
        assert(!strcmp(b,expected));
    }
    for(i=0xC0;i<=0xFF;i++) {
        assert(glyph_at(&AF_S,i)>=0 && glyph_at(&AF_M,i)>=0);
        assert(kid_glyph_of((char)i)>=KID_GLYPH_N);
    }
    assert(glyph_at(&AF_S,0xA8)>=0 && glyph_at(&AF_S,0xB8)>=0 && glyph_at(&AF_S,'#')>=0);
    assert(kid_glyph_of((char)0xA8)>=KID_GLYPH_N && kid_glyph_of('#')>=0);
    for(i=0;i<NELEM(RU_TEXT);i++) {
        ru_display(RU_TEXT[i].en,b,sizeof b); assert(!strcmp(b,RU_TEXT[i].ru));
        snprintf(expected,sizeof expected,"%u ",i);
        char input[192], output[192]; snprintf(input,sizeof input,"%s%s",expected,RU_TEXT[i].en);
        ru_display(input,output,sizeof output); assert(!strcmp(output+strlen(expected),RU_TEXT[i].ru));
    }
    memset(KID_NAME_AT,' ',KID_NAME_MAX);
    memcpy(KID_NAME_AT,"\301\316\320\310\321",5);
    KID_NAME_AT[KID_NAME_MAX]=(uint8_t)kid_name_check(KID_NAME_AT);
    assert(kid_name_load(b)==5 && !strcmp(b,"\301\316\320\310\321"));
    KID_NAME_AT[KID_NAME_MAX]^=1; assert(!kid_name_load(b));
    { uint8_t pc[5]={1,3,6,8,10};
      kid_chord_band_n(pc,5,0,0);
      assert(!strcmp(kf.l1,"\304\316# \320\305# \324\300# \321\316\313\334# \313\337#"));
      assert(kf.bt.x>=0 && kf.bt.x+(int)strlen(kf.l1)*KID_ADV*kf.bt.sc-kf.bt.sc<=240);
    }
    /* Regression: FOLLOW's song picture used to shrink SOL# to scale 2 while
     * retaining a 3-pixel outline, turning the label into visual noise. */
    kid.mode=KM_FOLLOW; kid.hello_ms=0; kid.hint=KH_NONE; kid.chord_ms=0;
    kid.fx=0; kid.f_done_ms=0; kw.on=0;
    for(i=0;i<12;i++) {
        kid.key=(int8_t)(7+i); kid.key_ms=2000;
        kid_band_icon(kid_band_setup(2000));
        assert(!strcmp(kf.txt,want[i]));
        assert(kf.pic>=0 && kf.bt.sc>=4 && kf.ol<kf.bt.sc);
        assert(kf.bt.x-kf.ol>=54);
        assert(kf.bt.x+((int)strlen(kf.bt.s)*KID_ADV-1)*kf.bt.sc+kf.ol<=240);
    }
    for(i=0;i<KID_NSONGS;i++) for(j=0;kid_song_key(i,j)<27;j++) {
        kid.key=-1; kid.f_song=(uint8_t)i; kid.f_pos=(uint8_t)j;
        kid_band_icon(kid_band_setup(4000));
        assert(!strcmp(kf.txt,want[(53+kid_song_key(i,j))%12]));
        assert(kf.pic>=0 && kf.bt.sc>=4 && kf.ol<kf.bt.sc);
    }
    for(i=0;i<NELEM(KID_NAME);i++) for(j=0;KID_NAME[i][j];j++)
        assert(!(KID_NAME[i][j]>='A' && KID_NAME[i][j]<='Z'));
    printf("RU: 12 pitch classes, 128 MIDI labels, both note settings, Cyrillic fonts, %u dictionary entries + prefixes, Cyrillic name/checksum, five-note chord fit; FOLLOW played/expected notes legible; all character names Cyrillic: passed\n",(unsigned)NELEM(RU_TEXT));
    return 0;
}
