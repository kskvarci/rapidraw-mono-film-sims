# Validation Sample Corpus & Provenance Manifest

Raw DNG camera files and third-party real-film scans are excluded from git (`.gitignore`) to keep the repository lightweight and strictly respect photographer copyrights. Every file used to calibrate and validate these 12 presets is fully documented below so anyone can reproduce the corpus independently.

---

## 1. Ricoh GR IV Monochrome RAW Test Corpus (18 DNGs)

**Source:** [DPReview Ricoh GR IV Monochrome Sample Gallery](https://www.dpreview.com/sample-galleries/4044106697/)
**Sensor:** 25.7 MP APS-C monochrome CMOS (no Bayer CFA), 14-bit LinearRaw DNG (`6224×4160` active area).

| Local Filename | ISO | Aperture | Shutter | Exposure Comp | Black / White Level | DNG `BaselineExposure` |
|---|---:|---:|---:|---:|---:|---:|
| `01_portrait_window_iso320.dng` | `ISO 320` | `f/2.8` | `1/640s` | `+0.0 EV` | `64` / `16317` | `+0.4940 EV` |
| `02_desert_sun_iso160.dng` | `ISO 160` | `f/16.0` | `1/80s` | `-0.3 EV` | `64` / `16317` | `-0.5060 EV` |
| `03_landscape_river_iso160.dng` | `ISO 160` | `f/8.0` | `1/250s` | `+0.0 EV` | `64` / `16317` | `-0.5060 EV` |
| `06_skyscrapers_iso320.dng` | `ISO 320` | `f/4.0` | `1/1600s` | `+0.0 EV` | `64` / `16317` | `+0.4940 EV` |
| `07_night_puddle_iso12800.dng` | `ISO 12800` | `f/5.6` | `1/30s` | `-1.3 EV` | `1024` / `14327` | `+0.3064 EV` |
| `08_overcast_van_iso320.dng` | `ISO 320` | `f/2.8` | `1/800s` | `+0.0 EV` | `64` / `16317` | `+0.4940 EV` |
| `1311446772.dng` | `ISO 1000` | `f/2.8` | `1/30s` | `-1.7 EV` | `256` / `16124` | `+0.4769 EV` |
| `3054785005.dng` | `ISO 1000` | `f/2.8` | `1/30s` | `+0.0 EV` | `256` / `16124` | `+0.4769 EV` |
| `3208214667.dng` | `ISO 5000` | `f/5.0` | `1/30s` | `+0.0 EV` | `1024` / `15355` | `+0.4063 EV` |
| `3247430364.dng` | `ISO 16000` | `f/4.0` | `1/30s` | `+0.0 EV` | `1024` / `14324` | `+0.3061 EV` |
| `3515581489.dng` | `ISO 25600` | `f/16.0` | `1/20s` | `-1.3 EV` | `1024` / `14320` | `+0.3057 EV` |
| `4229965894.dng` | `ISO 320` | `f/2.8` | `1/1250s` | `+0.0 EV` | `64` / `16317` | `+0.4940 EV` |
| `4468084020.dng` | `ISO 500` | `f/5.0` | `1/30s` | `+0.0 EV` | `128` / `16253` | `+0.4883 EV` |
| `4894568562.dng` | `ISO 320` | `f/5.0` | `1/1600s` | `-0.3 EV` | `64` / `16317` | `+0.4940 EV` |
| `7817021369.dng` | `ISO 1250` | `f/2.8` | `1/30s` | `-0.3 EV` | `256` / `16124` | `+0.4769 EV` |
| `8033691929.dng` | `ISO 3200` | `f/2.8` | `1/30s` | `+0.0 EV` | `1024` / `15355` | `+0.4063 EV` |
| `9558896950.dng` | `ISO 320` | `f/2.8` | `1/500s` | `-0.7 EV` | `64` / `16317` | `+0.4940 EV` |
| `9905533228.dng` | `ISO 4000` | `f/2.8` | `1/30s` | `-0.3 EV` | `1024` / `15355` | `+0.4063 EV` |

---

## 2. Multi-Source Real 35mm Film Scan Archive (92 Scans · 84 Unique Photographers)

Harvested via [`scripts/fetch_multisource_scans.py`](../scripts/fetch_multisource_scans.py) from Creative Commons / public-domain sources across **Flickr** and **Wikimedia Commons** with automated monochrome neutrality verification, resolution filtering (`>= 800 px`), non-product-shot screening, and a strict **maximum of 1 scan per photographer per stock**.

| Film Stock | Platform | Photographer / Attribution | License | Dimensions | SHA-256 (prefix) | Original URL |
|---|---|---|---|---|---:|---|
| Kodak Tri-X 400 | `flickr` | 190914630@N02 | `Flickr public feed (reference only)` | `594x1024` | `522c86ae6847` | [Link](https://www.flickr.com/photos/190914630@N02/55651470973/) |
| Kodak Tri-X 400 | `wikimedia` | Leonidas Arvanitis | `CC BY-SA 4.0` | `1516x977` | `d3bf3c4712a3` | [Link](https://commons.wikimedia.org/wiki/File:Along_the_Niger_river.jpg) |
| Kodak Tri-X 400 | `flickr` | 48308113@N04 | `Flickr public feed (reference only)` | `694x1024` | `0d844d7ee2cc` | [Link](https://www.flickr.com/photos/bastiank/55646585268/) |
| Kodak Tri-X 400 | `flickr` | 204999458@N07 | `Flickr public feed (reference only)` | `1024x679` | `d9f11c41f95f` | [Link](https://www.flickr.com/photos/204999458@N07/55553436703/) |
| Kodak Tri-X 400 | `flickr` | 203038318@N08 | `Flickr public feed (reference only)` | `1024x683` | `35d90acaeae6` | [Link](https://www.flickr.com/photos/069oderzo/55553021345/) |
| Kodak Tri-X 400 | `wikimedia` | Toomore Chiang | `CC BY 3.0` | `1920x1273` | `6afdc73b4c35` | [Link](https://commons.wikimedia.org/wiki/File:%E4%B8%B8%E4%B9%8B%E5%85%A7_Tokyo_Japan_Kodak_Tri_X_Nikon_Fm2_(217083955).jpeg) |
| Kodak Tri-X 400 | `wikimedia` | Jesús Eduardo Arteaga Flores | `CC BY-SA 4.0` | `1920x1280` | `0bcae61edcb0` | [Link](https://commons.wikimedia.org/wiki/File:Amanecer_en_la_Secundaria.jpg) |
| Kodak Tri-X 400 | `flickr` | 135302578@N07 | `Flickr public feed (reference only)` | `691x1024` | `06b651896ef0` | [Link](https://www.flickr.com/photos/tomschulz/55358998142/) |
| Ilford HP5 Plus 400 | `flickr` | 45971221@N00 | `Flickr public feed (reference only)` | `1024x683` | `edd59dee0f2d` | [Link](https://www.flickr.com/photos/grownupboy/55642981198/) |
| Ilford HP5 Plus 400 | `wikimedia` | Kai Burghardt | `CC BY-SA 4.0` | `1920x1278` | `c710b1b977d0` | [Link](https://commons.wikimedia.org/wiki/File:20180108laatzenStation.png) |
| Ilford HP5 Plus 400 | `wikimedia` | Ericd at English Wikipedia | `CC BY-SA 3.0` | `671x1008` | `a735c22287f0` | [Link](https://commons.wikimedia.org/wiki/File:DIRTRUCKS-RUI-WIKIPEDIA.jpg) |
| Ilford HP5 Plus 400 | `flickr` | 53683896@N05 | `Flickr public feed (reference only)` | `1023x662` | `16f53f68db25` | [Link](https://www.flickr.com/photos/53683896@N05/55623935852/) |
| Ilford HP5 Plus 400 | `wikimedia` | Jakub T. Jankiewicz | `CC BY-SA 4.0` | `1920x1273` | `36235f9ba11e` | [Link](https://commons.wikimedia.org/wiki/File:Domek_Tkaczki_B%26W.jpg) |
| Ilford HP5 Plus 400 | `wikimedia` | Nils Erik Mühlfried | `CC BY-SA 3.0` | `1920x1080` | `7b1af528ab02` | [Link](https://commons.wikimedia.org/wiki/File:Misty_Meadow_(236816349).jpeg) |
| Ilford HP5 Plus 400 | `flickr` | 35629248@N02 | `Flickr public feed (reference only)` | `1024x690` | `e2a4bd538f32` | [Link](https://www.flickr.com/photos/micahmccoy/55608031606/) |
| Ilford HP5 Plus 400 | `wikimedia` | RomanaSytnyk | `CC BY-SA 4.0` | `1920x2896` | `66d20fe3344c` | [Link](https://commons.wikimedia.org/wiki/File:%D0%91%D1%83%D0%B4%D0%B8%D0%BD%D0%BE%D0%BA,_%D0%B2_%D1%8F%D0%BA%D0%BE%D0%BC%D1%83_%D0%B2_1970%E2%80%941976_%D1%80%D0%BE%D0%BA%D0%B0%D1%85_%D0%B6%D0%B8%D0%B2_%D0%B2%D0%B8%D0%B4%D0%B0%D1%82%D0%BD%D0%B8%D0%B9_%D1%80%D0%B0%D0%B4%D1%8F%D0%BD%D1%81%D1%8C%D0%BA%D0%B8%D0%B9_%D0%B2%D1%87%D0%B5%D0%BD%D0%B8%D0%B9,_%D0%BB%D1%96%D1%81%D0%BE%D0%B2%D0%BE%D0%B4,_%D0%B1%D0%BE%D1%82%D0%B0%D0%BD%D1%96%D0%BA,_%D0%B2%D1%96%D1%86%D0%B5-%D0%BF%D1%80%D0%B5%D0%B7%D0%B8%D0%B4%D0%B5%D0%BD%D1%82_%D0%90%D0%9D_%D0%A3%D0%A0%D0%A1%D0%A0_%D0%9F._%D0%A1._%D0%9F%D0%BE%D0%B3%D1%80%D0%B5%D0%B1%D0%BD%D1%8F%D0%BA,.jpg) |
| Ilford XP2 Super 400 | `flickr` | 154377259@N04 | `Flickr public feed (reference only)` | `1024x683` | `41f30cc09466` | [Link](https://www.flickr.com/photos/154377259@N04/55628381828/) |
| Ilford XP2 Super 400 | `flickr` | 192567548@N07 | `Flickr public feed (reference only)` | `1024x683` | `ac3ed6ce771b` | [Link](https://www.flickr.com/photos/behindthebluemotel/55560195880/) |
| Ilford XP2 Super 400 | `flickr` | 200085583@N03 | `Flickr public feed (reference only)` | `1023x689` | `2250b12e6861` | [Link](https://www.flickr.com/photos/h_sakurazuka/55550855852/) |
| Ilford XP2 Super 400 | `flickr` | 22458569@N04 | `Flickr public feed (reference only)` | `1024x683` | `473fdf5f7262` | [Link](https://www.flickr.com/photos/abbsound/55515860137/) |
| Ilford XP2 Super 400 | `flickr` | 15251430@N03 | `Flickr public feed (reference only)` | `1024x788` | `05ad3365811a` | [Link](https://www.flickr.com/photos/fs999/55664253101/) |
| Ilford XP2 Super 400 | `flickr` | 204999817@N05 | `Flickr public feed (reference only)` | `1017x1024` | `fc812f628e9a` | [Link](https://www.flickr.com/photos/204999817@N05/55653955311/) |
| Ilford XP2 Super 400 | `flickr` | 202475794@N05 | `Flickr public feed (reference only)` | `1024x821` | `2e028ba31433` | [Link](https://www.flickr.com/photos/202475794@N05/55650340077/) |
| Ilford XP2 Super 400 | `flickr` | 194117351@N07 | `Flickr public feed (reference only)` | `1024x750` | `561d07da0025` | [Link](https://www.flickr.com/photos/194117351@N07/55636870329/) |
| Ilford FP4 Plus 125 | `flickr` | 53683896@N05 | `Flickr public feed (reference only)` | `1023x677` | `bf0774634c21` | [Link](https://www.flickr.com/photos/53683896@N05/55644005076/) |
| Ilford FP4 Plus 125 | `wikimedia` | Bernt Sønvisen from Oslo, Norway | `CC BY 4.0` | `1920x1214` | `054a3ae4bb29` | [Link](https://commons.wikimedia.org/wiki/File:Midsummer_-_Flickr_-_Bernt_S%C3%B8nvisen.jpg) |
| Ilford FP4 Plus 125 | `wikimedia` | Jay DeFehr | `CC BY-SA 4.0` | `1920x1280` | `832dcf5dc83e` | [Link](https://commons.wikimedia.org/wiki/File:My_beautiful_nieces,_Rose_and_Andrea_Nikon_N90S,_Nikkor_AF_DC_105mm_f-2_Ilford_FP4_Plus_Ichor_1-100_20C_8-30_Jobo_CPP2_-_Flickr_-_Jay_DeFehr.jpg) |
| Ilford FP4 Plus 125 | `flickr` | 44123655@N00 | `Flickr public feed (reference only)` | `1024x679` | `8dc6d1e607ca` | [Link](https://www.flickr.com/photos/badaud/55505038345/) |
| Ilford FP4 Plus 125 | `flickr` | 7767960@N02 | `Flickr public feed (reference only)` | `1024x683` | `86388020c8a2` | [Link](https://www.flickr.com/photos/7767960@N02/55462503373/) |
| Ilford FP4 Plus 125 | `flickr` | 78738090@N08 | `Flickr public feed (reference only)` | `1024x679` | `a89e3979f23c` | [Link](https://www.flickr.com/photos/philch6/55671609597/) |
| Kodak T-Max 100 | `flickr` | 154377259@N04 | `Flickr public feed (reference only)` | `1024x683` | `e54740422bf6` | [Link](https://www.flickr.com/photos/154377259@N04/55644342588/) |
| Kodak T-Max 100 | `flickr` | 135302578@N07 | `Flickr public feed (reference only)` | `691x1024` | `b85b85ee0c1b` | [Link](https://www.flickr.com/photos/tomschulz/55601450090/) |
| Kodak T-Max 100 | `wikimedia` | Toomore Chiang | `CC BY 3.0` | `1920x1273` | `3a3a692049da` | [Link](https://commons.wikimedia.org/wiki/File:%E4%BA%AC%E9%83%BD_Kyoto_Japan_Kodak_Tmax_Nikon_Fm2_(163244715).jpeg) |
| Kodak T-Max 100 | `flickr` | 96009702@N08 | `Flickr public feed (reference only)` | `721x1024` | `d259a8b4128e` | [Link](https://www.flickr.com/photos/evan_tchelepi/55591305145/) |
| Kodak T-Max 100 | `flickr` | 196454174@N03 | `Flickr public feed (reference only)` | `1024x717` | `8dad0b7de264` | [Link](https://www.flickr.com/photos/erwinvdbosch/55580208701/) |
| Kodak T-Max 100 | `wikimedia` | Alexey Komarov | `CC BY 3.0` | `1920x1280` | `9b8a0910f8c9` | [Link](https://commons.wikimedia.org/wiki/File:Lago-Naki_-_panoramio_(8).jpg) |
| Ilford Pan F Plus 50 | `flickr` | 140283531@N02 | `Flickr public feed (reference only)` | `1024x683` | `10712c060d5f` | [Link](https://www.flickr.com/photos/piotrjeczen/55482567954/) |
| Ilford Pan F Plus 50 | `wikimedia` | Jay DeFehr | `CC BY-SA 4.0` | `1920x2857` | `a52dda706daf` | [Link](https://commons.wikimedia.org/wiki/File:54849692437_-_Flickr_-_Jay_DeFehr.jpg) |
| Ilford Pan F Plus 50 | `flickr` | 199836353@N02 | `Flickr public feed (reference only)` | `1024x682` | `6f61259aa5a1` | [Link](https://www.flickr.com/photos/199836353@N02/55464505927/) |
| Ilford Pan F Plus 50 | `flickr` | 35143787@N04 | `Flickr public feed (reference only)` | `1024x683` | `7f7e2f69525a` | [Link](https://www.flickr.com/photos/lakatua/55280789848/) |
| Ilford Pan F Plus 50 | `flickr` | 204424269@N06 | `Flickr public feed (reference only)` | `1024x704` | `a70b884ddf9e` | [Link](https://www.flickr.com/photos/telperion__glow/55274922819/) |
| Ilford Pan F Plus 50 | `flickr` | 7726011@N07 | `Flickr public feed (reference only)` | `1024x679` | `f8aa7cdcc020` | [Link](https://www.flickr.com/photos/7726011@N07/55602214241/) |
| Ilford Pan F Plus 50 | `flickr` | 145766955@N03 | `Flickr public feed (reference only)` | `1024x678` | `9f7cb399e190` | [Link](https://www.flickr.com/photos/camshaw/55551635131/) |
| Ilford Pan F Plus 50 | `flickr` | 198785833@N03 | `Flickr public feed (reference only)` | `1024x812` | `85b4b78840ba` | [Link](https://www.flickr.com/photos/t_mcfarlane/55658860636/) |
| Kodak Plus-X Pan 125 | `flickr` | 19635908@N00 | `Flickr public feed (reference only)` | `688x1024` | `0ff5681f2d7b` | [Link](https://www.flickr.com/photos/warnerian/55590204597/) |
| Kodak Plus-X Pan 125 | `flickr` | 142428498@N02 | `Flickr public feed (reference only)` | `1024x680` | `f66a54efcd49` | [Link](https://www.flickr.com/photos/142428498@N02/55581423250/) |
| Kodak Plus-X Pan 125 | `flickr` | 128940574@N04 | `Flickr public feed (reference only)` | `1024x683` | `852b7de82e24` | [Link](https://www.flickr.com/photos/jgavazza/53738333003/) |
| Kodak Plus-X Pan 125 | `flickr` | 77243361@N07 | `Flickr public feed (reference only)` | `1024x689` | `602514f24595` | [Link](https://www.flickr.com/photos/nodding_pig/50707002747/) |
| Kodak Plus-X Pan 125 | `flickr` | 23109393@N08 | `Flickr public feed (reference only)` | `1024x515` | `b5bdc587b00d` | [Link](https://www.flickr.com/photos/jimhair/55669882914/) |
| Kodak Plus-X Pan 125 | `flickr` | 202941536@N08 | `Flickr public feed (reference only)` | `1024x683` | `e9c11743f7f5` | [Link](https://www.flickr.com/photos/202941536@N08/55648460640/) |
| Kodak Plus-X Pan 125 | `flickr` | 20172771@N04 | `Flickr public feed (reference only)` | `803x1024` | `179205699716` | [Link](https://www.flickr.com/photos/20172771@N04/55647514964/) |
| Kodak Plus-X Pan 125 | `flickr` | 57042084@N03 | `Flickr public feed (reference only)` | `1024x1024` | `a7dc053d3559` | [Link](https://www.flickr.com/photos/johanbiilmann/55637019404/) |
| Kodak T-Max 400 | `flickr` | 154377259@N04 | `Flickr public feed (reference only)` | `1024x708` | `baef16418cef` | [Link](https://www.flickr.com/photos/154377259@N04/55640276606/) |
| Kodak T-Max 400 | `wikimedia` | Alexandar Vujadinovic | `CC BY-SA 4.0` | `1920x1272` | `acab5937b527` | [Link](https://commons.wikimedia.org/wiki/File:2010_T%C3%A4by_Centrum_north-east_side.jpg) |
| Kodak T-Max 400 | `flickr` | 200118688@N04 | `Flickr public feed (reference only)` | `1023x677` | `7577789aff78` | [Link](https://www.flickr.com/photos/200118688@N04/55568250126/) |
| Kodak T-Max 400 | `wikimedia` | Gil Ortiz Jr. | `CC BY-SA 4.0` | `1920x1269` | `8e615dcc12ef` | [Link](https://commons.wikimedia.org/wiki/File:Bahia_Aguadilla_-_Flickr_-_GOJR..jpg) |
| Kodak T-Max 400 | `wikimedia` | Meshari Alawfi | `CC BY 4.0` | `1920x1249` | `c9178d67b68a` | [Link](https://commons.wikimedia.org/wiki/File:KodakTMax400.jpg) |
| Kodak T-Max 400 | `wikimedia` | Jonhy Blaze from Antarctica | `CC BY 2.0` | `1920x1273` | `3cd70b97a18a` | [Link](https://commons.wikimedia.org/wiki/File:O_n_e_w_a_y_s_t_r_e_e_t_-_Flickr_-_jonhyblaze.jpg) |
| Kodak T-Max 400 | `flickr` | 200106881@N04 | `Flickr public feed (reference only)` | `1023x755` | `ad7adddde788` | [Link](https://www.flickr.com/photos/200106881@N04/55419625068/) |
| Kodak T-Max 400 | `flickr` | 47298894@N02 | `Flickr public feed (reference only)` | `1024x1024` | `580234a3f0e6` | [Link](https://www.flickr.com/photos/lxg_photos/55055466743/) |
| Ilford Delta 3200 | `flickr` | 201112900@N03 | `Flickr public feed (reference only)` | `1024x683` | `71887a9503c3` | [Link](https://www.flickr.com/photos/201112900@N03/55606334314/) |
| Ilford Delta 3200 | `wikimedia` | Dolly Salazar | `CC BY-SA 4.0` | `1920x1246` | `e880c8c772ff` | [Link](https://commons.wikimedia.org/wiki/File:Hoover_Dam_tower_(1).jpg) |
| Ilford Delta 3200 | `flickr` | 203767080@N07 | `Flickr public feed (reference only)` | `1024x683` | `0e71204d891a` | [Link](https://www.flickr.com/photos/203767080@N07/55556776903/) |
| Ilford Delta 3200 | `flickr` | 8239887@N03 | `Flickr public feed (reference only)` | `1024x673` | `b91e41c6bb8f` | [Link](https://www.flickr.com/photos/mattbell/55548138432/) |
| Ilford Delta 3200 | `flickr` | 84585925@N00 | `Flickr public feed (reference only)` | `1024x737` | `5af14ffe373d` | [Link](https://www.flickr.com/photos/train_spotting/55669773144/) |
| Ilford Delta 3200 | `flickr` | 50604678@N02 | `Flickr public feed (reference only)` | `1024x683` | `ccfcafcb3349` | [Link](https://www.flickr.com/photos/miklosrabi/55672558308/) |
| Ilford Delta 3200 | `flickr` | 201877797@N02 | `Flickr public feed (reference only)` | `1024x1024` | `9e51a48ad59e` | [Link](https://www.flickr.com/photos/201877797@N02/55659763917/) |
| Ilford Delta 3200 | `flickr` | 150667356@N05 | `Flickr public feed (reference only)` | `1024x647` | `d3bd76915216` | [Link](https://www.flickr.com/photos/150667356@N05/55653115658/) |
| Kodak Tri-X 400 Pushed +2 (EI 1600) | `flickr` | 49365428@N07 | `Flickr public feed (reference only)` | `716x1024` | `aaf40f084d67` | [Link](https://www.flickr.com/photos/l-oeil-du-chat/52925895573/) |
| Kodak Tri-X 400 Pushed +2 (EI 1600) | `wikimedia` | rpavich from Bridgeport, United States | `CC BY 2.0` | `1920x1280` | `1f4b91d1b93c` | [Link](https://commons.wikimedia.org/wiki/File:10-21-16-FM2-Tri-x-1600-XTOL1-1-Ark_Encounter-06_(30338267680).jpg) |
| Kodak Tri-X 400 Pushed +2 (EI 1600) | `wikimedia` | madras91 | `CC BY 2.0` | `1908x1272` | `bfcd8e035e0c` | [Link](https://commons.wikimedia.org/wiki/File:By_night_(46119495492).jpg) |
| Kodak Tri-X 400 Pushed +2 (EI 1600) | `wikimedia` | Ant Jackson from Leeds, England | `CC BY 2.0` | `1024x683` | `ef2d138b5cc5` | [Link](https://commons.wikimedia.org/wiki/File:Rat_race_-_Flickr_-_Ant_Jackson.jpg) |
| Kodak Tri-X 400 Pushed +2 (EI 1600) | `flickr` | 149829109@N03 | `Flickr public feed (reference only)` | `699x1024` | `b9c4ec4fe476` | [Link](https://www.flickr.com/photos/149829109@N03/46661153824/) |
| Kodak Tri-X 400 Pushed +2 (EI 1600) | `wikimedia` | Anthony DeLorenzo from Whitehorse, Yukon, Canada | `CC BY 2.0` | `1600x1200` | `f5c45c2f33d4` | [Link](https://commons.wikimedia.org/wiki/File:River_Runner_(8509400690).jpg) |
| Kodak Tri-X 400 Pushed +2 (EI 1600) | `flickr` | 138051153@N03 | `Flickr public feed (reference only)` | `1024x637` | `adaa1f7e51f1` | [Link](https://www.flickr.com/photos/jimmylloyd/46439630545/) |
| Kodak Tri-X 400 Pushed +2 (EI 1600) | `wikimedia` | Robert Couse-Baker from Sacramento, California | `CC BY 2.0` | `1920x1512` | `355c33a54c47` | [Link](https://commons.wikimedia.org/wiki/File:Sheriff%27s_lockup_in_Eureka,_California,_about_1985.jpg) |
| Fujifilm Neopan Acros 100 II | `flickr` | 64737335@N00 | `Flickr public feed (reference only)` | `1024x679` | `52c6e2d26502` | [Link](https://www.flickr.com/photos/nataliekrovetz/55633055083/) |
| Fujifilm Neopan Acros 100 II | `wikimedia` | madras91 | `CC BY 2.0` | `1920x1340` | `e20c27de93d5` | [Link](https://commons.wikimedia.org/wiki/File:Art-lover_(36204633660).jpg) |
| Fujifilm Neopan Acros 100 II | `flickr` | 205032817@N05 | `Flickr public feed (reference only)` | `992x700` | `220ec391225e` | [Link](https://www.flickr.com/photos/205032817@N05/55615875494/) |
| Fujifilm Neopan Acros 100 II | `flickr` | 203441567@N06 | `Flickr public feed (reference only)` | `1024x722` | `74e9fe39ea24` | [Link](https://www.flickr.com/photos/203441567@N06/55564719799/) |
| Fujifilm Neopan Acros 100 II | `flickr` | 126027782@N03 | `Flickr public feed (reference only)` | `1024x652` | `bc07d0dd53c4` | [Link](https://www.flickr.com/photos/126027782@N03/55559098196/) |
| Fujifilm Neopan Acros 100 II | `flickr` | 193446171@N02 | `Flickr public feed (reference only)` | `968x1024` | `f7a849277b89` | [Link](https://www.flickr.com/photos/193446171@N02/55613038668/) |
| Fujifilm Neopan Acros 100 II | `flickr` | 63976367@N03 | `Flickr public feed (reference only)` | `1024x1024` | `3ded4b8cb441` | [Link](https://www.flickr.com/photos/63976367@N03/55586882354/) |
| Fujifilm Neopan Acros 100 II | `flickr` | 67532693@N05 | `Flickr public feed (reference only)` | `1009x1024` | `0cbe062f2cf8` | [Link](https://www.flickr.com/photos/alysonbowen/55555806324/) |
| Kodak Eastman Double-X 5222 | `flickr` | 90038869@N06 | `Flickr public feed (reference only)` | `1024x683` | `5882e9d9ccab` | [Link](https://www.flickr.com/photos/krixoff/55660747958/) |
| Kodak Eastman Double-X 5222 | `wikimedia` | Jay DeFehr | `CC BY-SA 2.0` | `1920x2880` | `c5d7571d006e` | [Link](https://commons.wikimedia.org/wiki/File:53689415991_-_Flickr_-_Jay_DeFehr.jpg) |
| Kodak Eastman Double-X 5222 | `wikimedia` | Phillip Pessar from Miami, USA | `CC BY 2.0` | `1544x1024` | `d391c6c2cc9b` | [Link](https://commons.wikimedia.org/wiki/File:Former_Hatchs,_Belks,_Burdines_Department_Store_(9556913633).jpg) |
| Kodak Eastman Double-X 5222 | `wikimedia` | Colin Poellot | `CC BY-SA 2.0` | `1800x1200` | `e260e99a22e4` | [Link](https://commons.wikimedia.org/wiki/File:Grant%27s_Tomb_-_Flickr_-_colinpoe.jpg) |
| Kodak Eastman Double-X 5222 | `flickr` | 7940758@N07 | `Flickr public feed (reference only)` | `1024x683` | `64063b02639b` | [Link](https://www.flickr.com/photos/mujitra/55659794529/) |
| Kodak Eastman Double-X 5222 | `flickr` | 96241185@N03 | `Flickr public feed (reference only)` | `1024x679` | `e50396ed2458` | [Link](https://www.flickr.com/photos/pavellarkin/55523624878/) |
| Kodak Eastman Double-X 5222 | `wikimedia` | Earth Science and Remote Sensing Unit, Lyndon B. Johnson Spa | `Public domain` | `1920x1272` | `f498232e0b8f` | [Link](https://commons.wikimedia.org/wiki/File:ISS015-E-5222_-_View_of_Tajikistan.jpg) |
| Kodak Eastman Double-X 5222 | `wikimedia` | Petra Gall | `CC0` | `1920x1523` | `7c74ed0df3e2` | [Link](https://commons.wikimedia.org/wiki/File:Petra_Gall_-_Self-portrait,_1985_-_01.jpg) |
