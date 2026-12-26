"""Road 39 south side, read by eye from the 15 Oct 2026 strip (19 Aug 2026 at the east end) and the July 2026 side-window views (Latin text only).
The strip runs from east (x = 0) to west, because the south side is seen facing south."""
SIDE = {"title": "Road 39, south side", "dir": "south/", "off": -13.0, "flip": True, "batch": "", "walk1": "", "frames": "walk/south_2026_frames.json", "v": 3,
        "ext": [[45.4075072, 35.566777], [45.4076056, 35.5666978], [45.4077688, 35.5665643]],   # the road carried on past the end of its OSM line (from the 14 Aug 2026 drive), for the shops at the east end
       
        "drives": [("1 Nov 2025", ("vUr",), 0), ("25 Jul 2026", ("y0Z", "1YO", "lJL"), -2), ("19 Aug 2026", ("Ttz", "TuO"), 0), ("15 Oct 2026", ("CJI", "0Bs", "toK", "GeP"), 0), ("15 Oct 2026, side street", ("X15",), 0), ("15 Oct 2026, ahead", ("8Au", "EX8", "qFg", "Vcy", "CMI", "i9k", "TDr"), -12)]}
# side streets: OSM metres along the road, strip (south3d) pixel of the street's middle, OSM name
STREETS = [(1588.0, -2453, "109-10"), (1384.2, 12150, "109-14"), (1320.7, 16200, "109-16"), (1175.1, 27205, "Harem"), (920.3, 44250, "37"), (868.4, 48180, "111-36"), (815.7, 51500, "111-38"), (748.6, 56150, "111-42"),
           (649.8, 63650, "111-46"), (598.5, 66950, "111-48"), (412.8, 79750, "111-56"), (361.9, 83600, "111-60"), (311.2, 87230, "111-62")]
CUT = []
B = {"shop": "beauty"}; H = {"shop": "hairdresser"}; BB = {"shop": "hairdresser", "hairdresser": "barber"}; T = {"shop": "travel_agency"}; C = {"shop": "clothes"}; M = {"shop": "mobile_phone"}
R = {"amenity": "restaurant"}; F = {"amenity": "fast_food"}; CA = {"amenity": "cafe"}; X = {"amenity": "bureau_de_change"}; O = {"office": "company"}; E = {"office": "estate_agent"}; D = {"amenity": "dentist", "healthcare": "dentist"}
A = {"office": "airline"}; TB = {"shop": "tobacco"}; PC = {"amenity": "payment_centre"}; CR = {"amenity": "car_rental"}; PH = {"leisure": "sports_centre", "sport": "billiards"}
K = "Kurdish-only sign. Type the name, or leave it out."
P = "+964 "
# key, name, tags, level, strip x, y, options: ck=needs a look, two=really a second shop with the same name nearby, ku=Kurdish on the sign, ph=phone, node=existing OSM point, dr=tags to drop from that point, of=metres from the eastbound line (kiosks, buildings set back), al=metres to shift the point along the road, n=note
S = [
 # found with Mapillary's store signs (check_signs_far.py); the first two are past the end of the road's OSM line
 ("S99", "MAAD Center", {"shop": "copyshop"}, "0", -3493, 530, dict(ck=1, al=4, of=-21, n="OSM already has Maad Center, as tags on the building outline (way 775792905). Leave this one out, or take the shop tags off that building in iD first.")),
 ("S100", "Street Food", R, "0", -4184, 486, dict(ku=1, al=4, of=-20, n="The sign says Restaurant.")),
 ("S101", "Sizzle Burger", F | {"cuisine": "burger"}, "", 92715, 480, dict(of=-12, al=2, pic="29065993126369900", n="Black kiosk at the corner of street 111-64. It's in the gap in the street picture; use the photos.")),
 ("S102", "Beshkan Company", O, "", 26430, 330, dict(ku=1, ck=1, dash=1, pic="1146063191106391", n="Sign on the Harem street side of the corner building, above 80's. Which floor, and what do they do?")),
 # east end to street 109-14
 ("S01", "Jollai Nwê Sweets", {"shop": "pastry"}, "0", 1486, 464, dict(node=8274581462, ku=1)),
 ("S02", "Vet Plus", {"amenity": "veterinary"}, "0", 2430, 307, dict(ku=1)),
 ("S03", "Amez Beauty", B, "", 4836, 331, {}),
 ("S04", "Cavalli Beauty Clinic", B, "", 5357, 324, dict(ck=1, n="Cavalli has a second building 60 m west, next to Jersey Shop. Both had their signs up in August 2026. Is this one still open?")),
 ("S05", "Moda Mall", C, "", 7200, 377, dict(ck=1, n="The board on the door numbers the floors, and clothes are in every window. One clothes shop on several floors, or a mall with separate shops? If it's a mall, change the type.")),
 ("SK01", "", H, "0", 8086, 406, dict(ku=1, ck=1, ph=P+"772 195 0044;"+P+"770 958 1508", n=K + " The logo is a woman's head.")),
 ("S06", "Royal Jordanian", A, "0", 8560, 400, dict(ku=1)),
 ("SK02", "", {}, "1", 8486, 200, dict(ku=1, ck=1, n=K + " Purple and white sign above Royal Jordanian.")),
 ("S07", "Cavalli Beauty Clinic", B, "", 9400, 257, dict(ku=1, two=1, n="The dark building next to Jersey Shop.")),
 ("S08", "Jersey Shop", C, "0", 10186, 229, {}),
 ("S09", "B&B", {}, "0", 10671, 560, dict(ck=1, ku=1, pic="2066985314189127", n="Name read from the pole sign with coloured pencils, in front of the glass shop between Jersey Shop and Asya Travel. Is that this shop, and what does it sell?")),
 ("S10", "Asya Travel", T, "0", 11030, 480, {}),
 ("S11", "Best Zaman", M, "0", 11614, 481, dict(ku=1, ph=P+"770 448 0402;"+P+"750 448 0402", n="The small line says Best Zaman For Accessories.")),
 ("S12", "Waxy Beauty Studio", B, "1", 11657, 210, {}),
 # 109-14 to 109-16
 ("S13", "Shake.Shake", R, "0", 12886, 310, dict(n="The sign says Rest. & Cafe. Tables on the floor above as well.")),
 ("SK03", "", {}, "", 14130, 600, dict(ku=1, ck=1, n=K + " White board by the door just left of Bake for me by Renas. A van hides it in this picture; look at the photos.", pic="1637440497751338")),
 ("S14", "Bake for me by Renas", {"shop": "pastry"}, "0", 14507, 516, dict(ck=1, n="Cake shop? There are tables upstairs, so it may also be a café.")),
 ("S15", "Allay Zanst", {"shop": "copyshop"}, "0", 14779, 449, dict(ku=1)),
 ("SK04", "", E, "0", 15007, 420, dict(ku=1, ck=1, ph=P+"770 222 8608;"+P+"770 157 3145", n=K + " Pictures of houses and flats on the sign.")),
 ("S16", "Halwest VIP", C | {"clothes": "men"}, "0", 15530, 484, {}),
 # 109-16 to Harem
 ("S17", "Manolia", C, "0", 17057, 257, dict(n="The sign says For US Brands. Clothes and bags in the windows.")),
 ("SK05", "", D, "1", 17543, 529, dict(ku=1, ck=1, n=K + " Small tooth sign at the door between Manolia and Onex, and a tooth on a pole. Which floor?")),
 ("S18", "Best Onex", H, "0", 18107, 374, dict(ck=1, n="Gent's barber and ladies salon. Ground floor, or upstairs as well?")),
 ("S19", "Vibe Beauty", B, "", 19743, 489, {}),
 ("S20", "AsiaPay", PC, "0", 20264, 517, dict(ck=1, n="Can people pay bills here? Then keep payment centre. If it's only the company's office, use office=financial.")),
 ("S21", "Salon Elegance", H, "0", 20857, 503, {}),
 ("SK06", "", {"shop": "car_repair"}, "0", 21329, 446, dict(ku=1, ck=1, ph=P+"770 249 3335;"+P+"772 996 8810", n=K + " Hengst is the filter brand on the sign, not the shop's name. Oil and engine symbols; cars were being worked on inside.")),
 ("SK07", "", D, "", 21679, 560, dict(ku=1, ck=1, n=K + " Red tooth sign by the entrance, and another on an upper floor. Which floor?")),
 ("S22", "Aksaray", TB, "0", 22029, 403, dict(ku=1, n="The round logo says Aksaray Hookah.")),
 ("SK08", "", {}, "0", 22564, 417, dict(ku=1, ck=1, n=K + " Arabic script, with a green and blue arrow logo, and a lit pole sign. What do they do?")),
 ("S23", "Jibal Zone", M, "0", 22993, 389, dict(ku=1, ck=1, n="Phone and earphone posters. Papers were taped to the door in October 2026. Still open?")),
 ("S24", "Rossana Beauty", B, "1", 23079, 91, {}),
 ("S25", "Adela", C | {"clothes": "women"}, "0", 23347, 370, dict(ku=1, ck=1, n="OSM already has Adela Boutique, as tags on a building outline (way 1076985003) about 15 m east of here. If you add this point, take the shop tags off that building in iD, so it isn't there twice.")),
 ("S26", "Miracle Dental Clinic", D, "", 23681, 484, dict(ku=1, ck=1, ph=P+"771 108 7000", n="Board by the stairs. Which floor?")),
 ("S27", "Tania Beauty", B, "", 23757, 491, dict(ku=1, ck=1, ph=P+"751 878 0797", n="Board by the stairs, and a Tania sign high on the building. Which floor?")),
 ("S28", "City Star Bakery & Pastry", {"shop": "bakery"}, "0", 23886, 334, dict(ku=1)),
 ("S29", "FS Commando", {}, "0", 24214, 320, dict(ku=1, ck=1, n="What does it sell? The windows don't show it.")),
 ("S30", "Luxor", {}, "2", 23871, 56, dict(ku=1, ck=1, n="Gold Luxor logo with Kurdish text above the first floor. Which floor, and what do they do?")),
 ("S31", "Evar Balloon", {"shop": "party"}, "0", 24621, 380, {}),
 ("S32", "HC Aali Al-Sahab", O, "1", 24857, 284, dict(ku=1, ck=1, ph=P+"784 483 7374;"+P+"770 263 6436", n="Small Latin line on the sign. Type the Kurdish name too, and check the phone numbers.")),
 ("S33", "Payo", PC, "0", 25007, 377, dict(ck=1, n="Can people pay bills here? Then keep payment centre. If it's only an office, use office=financial.")),
 ("S34", "Khalid Naqshbandi", {"office": "lawyer"}, "2", 25043, 134, dict(ku=1, ph=P+"770 158 5513", n="Name from the ring around the logo.")),
 ("SK09", "", {"amenity": "doctors", "healthcare": "doctor"}, "2", 25548, 103, dict(ku=1, ck=1, n=K + " Dark sign with a round green logo. A doctor?")),
 ("S35", "80's", {}, "0", 25776, 383, dict(ku=1, ck=1, n="Opened after August 2026. Tables and stools inside. Café, restaurant or fast food?")),
 # Harem to Road 37
 ("S36", "Rozh Society", {"office": "ngo"}, "", 35993, 479, dict(ku=1, n="For people with disabilities, says the sign.")),
 ("SK10", "", {"office": "government"}, "", 40943, 456, dict(ku=1, ck=1, n=K + " Government building with flags.")),
 ("SK11", "", TB, "", 41900, 484, dict(ku=1, ck=1, of=-6, ph=P+"774 647 3560;"+P+"751 881 8574", n=K + " Kiosk selling cigarettes and vapes. Magic Bar and Vozol are brands.")),
 ("S37", "", {}, "", 42929, 471, dict(ck=1, of=-6, n="Red kiosk with no sign yet in October 2026. In use?")),
 # Road 37 to 111-36
 ("S38", "Italian Pasta", R | {"cuisine": "italian"}, "0", 46643, 360, dict(node=12201444401)),
 ("S39", "Nemat Ice Cream", {"amenity": "ice_cream"}, "0", 47321, 389, dict(ku=1)),
 ("SK12", "", {}, "", 46964, 239, dict(ku=1, ck=1, n=K + " HB logo on the upstairs windows. What do they do, and on which floor?")),
 # 111-36 to 111-38
 ("S40", "Top Design", {}, "", 49443, 563, dict(ku=1, ck=1, n="Sign by the door left of Rizzoli. Architect, interior designer or something else? Which floor?")),
 ("S41", "Rizzoli", F, "0", 49964, 427, dict(n="The banner says fast food.")),
 ("S42", "MQ Store", M, "0", 50564, 407, dict(n="Mobile accessories.")),
 ("S43", "Bevel", {}, "", 50960, 190, dict(ck=1, pic="1520933063387769", n="Sign with a drop logo on the building's west side, above MQ. Check the spelling, the floor and what they do.")),
 # 111-38 to 111-42
 ("S44", "Finger Chicken", F | {"cuisine": "chicken"}, "", 52507, 364, dict(of=-9, n="The big sign says Finger, the lower one Fingar.")),
 ("S45", "Dolphin Sea", F, "", 53643, 531, dict(ku=1, ck=1, of=-8, n="Food stand under a tent, by the statue. A fixed place, or only sometimes there?")),
 # 111-42 to 111-46
 ("S46", "Gulan Ice Cream", {"amenity": "ice_cream"}, "0", 56957, 420, dict(ku=1)),
 ("SK13", "", {}, "1", 57414, 320, dict(ku=1, ck=1, n=K + " Dark window board above Gulan, with a round logo.")),
 ("S47", "Amsho Travel & Trade", T, "0", 58064, 449, dict(ku=1, node=11842914965)),
 ("S48", "Biolab", O, "", 58357, 577, dict(ku=1, ck=1, n="Which floor, and what do they do? A big blue Kurdish sign next to it, above Amsho, may be theirs too.")),
 ("S49", "", {}, "", 58626, 327, dict(ck=1, n="Blue logo of a woman's head, no name seen. A salon? Leave it out if you don't know it.")),
 ("S50", "Suli Outdoor", {"shop": "outdoor"}, "0", 58750, 423, dict(ku=1, ck=1, n="Outdoor clothes and gear, as the name suggests?")),
 ("S51", "Cow Döner Pizza", F | {"cuisine": "kebab;pizza"}, "0", 59086, 460, dict(ph=P+"53 319 7327")),
 ("S52", "Madonna Salon", H, "1", 59000, 236, {}),
 ("S53", "Royal Hookah Store", TB, "0", 59514, 414, dict(ku=1, ph=P+"774 087 9123")),
 ("S54", "Bakhtyari 8 Ball", PH, "1", 59714, 157, dict(ck=1, n="The 8 is the ball in the logo. Which floor?")),
 ("S55", "Amir Collection", C | {"clothes": "men"}, "0", 59929, 550, dict(ck=1, n="A red notice hung on the door in July 2026. Still open?")),
 ("SK14", "", {"shop": "telecommunication"}, "0", 60243, 493, dict(ku=1, ck=1, n=K + " Fastlink is the network it sells.")),
 ("S56", "Zana Barber", BB, "0", 60486, 486, dict(ku=1, ph=P+"770 148 8496")),
 ("S57", "Shawani Paiz Cafeteria", CA, "1", 60407, 371, dict(ku=1, n="Its name is also on a small window on the ground floor.")),
 ("S58", "Miran", CR, "0", 61471, 379, dict(ku=1, ph=P+"770 158 1970")),
 ("SK15", "", X, "0", 61964, 560, dict(ku=1, ck=1, n=K + " Lit £ and $ signs in the window.")),
 ("S59", "Yara Oven", {"shop": "bakery"}, "0", 62514, 324, dict(ku=1, ck=1, n="Latin name from the orange banner; its first letters are partly hidden. Check it.")),
 ("SK16", "", {"shop": "dairy"}, "0", 63021, 253, dict(ku=1, ck=1, n=K + " Pictures of yoghurt, cheese and eggs. Dairy shop or mini market?")),
 # 111-46 to 111-48
 ("S60", "FlyErbil", A, "0", 64300, 396, dict(ck=1, n="FlyErbil and Star Air share this corner. Are they two offices, or one travel agency?")),
 ("S61", "Star Air", T, "0", 64657, 249, dict(ku=1, ck=1, n="A board by the door lists several airlines, so probably a travel agency. The same office as FlyErbil?")),
 ("SK17", "", {}, "", 64771, 394, dict(ku=1, ck=1, ph=P+"773 751 4000;"+P+"773 751 2000", n=K + " Green sign with a crown.")),
 ("S62", "4Him", C | {"clothes": "men"}, "0", 65036, 391, {}),
 ("S63", "Eyebrow Queen Academy & Tattoo", B | {"beauty": "eyebrow"}, "2", 65107, 153, dict(ck=1, n="Which floor?")),
 ("SK18", "", D, "1", 65343, 389, dict(ku=1, ck=1, n=K + " Tooth logo.")),
 ("SK19", "", {"office": "lawyer"}, "", 65360, 527, dict(ku=1, ck=1, n=K + " Board with scales by the stairs, next to Reza's. Which floor?")),
 ("S64", "Reza Beauty Salon", B, "1", 65586, 377, {}),
 ("SK20", "", {"shop": "fabric"}, "0", 65640, 480, dict(ku=1, ck=1, n=K + " Fabric or ready-made dresses in the window?")),
 ("SK21", "", {"shop": "e-cigarette"}, "0", 65857, 551, dict(ku=1, ck=1, ph=P+"770 002 9393", n=K + " Arabic script with a 3. Oxbar is a vape brand. Vapes or hookah?")),
 ("SK22", "", BB, "0", 65993, 551, dict(ku=1, ck=1, n=K + " Scissors in the logo.")),
 ("S65", "Cloud Travel", T, "0", 66243, 531, dict(ku=1, ph=P+"750 329 6969;"+P+"770 773 7370")),
 # 111-48 to 111-56
 ("SK23", "", E, "0", 67621, 686, dict(ku=1, ck=1, n=K + " Drawings of buildings on the glass, left of Ngin Boutique.")),
 ("S66", "Ngin Boutique", C | {"clothes": "women"}, "0", 68057, 479, {}),
 ("S67", "", T, "0", 68571, 690, dict(ck=1, n="Two banners outside in October 2026, one for Royal Jordanian. No name seen. New travel agency?")),
 ("SK24", "", E, "0", 68807, 414, dict(ku=1, ck=1, n=K + " Green sign with a building logo, and a poster of new flats by the door.")),
 ("S68", "Chivas Prost Shop", {"shop": "alcohol"}, "0", 69886, 540, dict(ku=1, ph=P+"770 155 0147")),
 ("S69", "Antinek Houses", {"shop": "antiques"}, "1", 69900, 357, dict(ku=1, ck=1, n="Spelled like this on the sign. Glass and china in the upstairs window. Antiques?")),
 ("S70", "Mykonos", F | {"cuisine": "pizza;burger"}, "0", 70243, 520, {}),
 ("S71", "Quartz Home", {}, "2", 70864, 131, dict(ck=1, n="Which floor, and what do they sell? Worktops, kitchens?")),
 ("S72", "Beauty by Rozina", B, "1", 70886, 414, {}),
 ("S73", "Princess Fashion", C | {"clothes": "women"}, "0", 70854, 531, dict(ku=1)),
 ("S74", "Traveline", T, "0", 71079, 517, {}),
 ("S75", "BB", {"shop": "cosmetics"}, "0", 71629, 431, dict(n="Cosmetics brands above the door, clothes on racks outside.")),
 ("S76", "Migros Market", {"shop": "convenience"}, "0", 72207, 453, dict(ph=P+"770 599 7333")),
 ("S77", "Diamond", {}, "1", 72243, 329, dict(ku=1, ck=1, n="The last letter on the big sign is broken; the green side sign says Diamond. What do they do?")),
 ("S78", "Hazem Abood", {"shop": "cosmetics"}, "0", 73743, 427, dict(ku=1, ck=1, node=7823877985, dr=["tourism"], n="OSM has this shop tagged as a hostel. Saving here changes it to cosmetics and removes the hostel tag. Right?")),
 ("S79", "Black Ball", PH, "2", 74024, 109, dict(ck=1, n="Snooker and billiards. Which floor?")),
 ("S80", "SHA for Men", C | {"clothes": "men"}, "0", 74164, 520, {}),
 ("S81", "LA Nutrition", {"shop": "nutrition_supplements"}, "0", 74464, 513, {}),
 ("S82", "Organic Juices", CA | {"cuisine": "juice"}, "0", 75293, 491, {}),
 ("S83", "Viewpoint Foundation", {}, "2", 75371, 141, dict(ck=1, n="Posters on the upper windows. Training, or a charity? Which floor?")),
 ("S84", "", B, "1", 75214, 367, dict(ck=1, ku=1, n="Beauty posters on the windows (Master Class), no name read. Type it, or leave it out.")),
 ("S85", "Shadman Fashion", {"shop": "clothes"}, "0", 75971, 469, dict(ku=1, node=13347123301)),
 ("S86", "Eat & Go", F | {"cuisine": "falafel;burger"}, "0", 76700, 464, {}),
 ("S87", "Amina Salon", H, "", 76950, 171, dict(ck=1, n="Curly writing on both sides of the building. Check the name (Amina, Anita?) and the floor.")),
 ("S88", "Kazhan Academy", {"amenity": "training"}, "", 77050, 571, dict(ku=1, ck=1, n="Small letters by the door, big K logo on the front. Check the name, the floor and what they teach.")),
 ("S89", "Ai Zone", M, "0", 77300, 393, dict(n="It moved here from the north side between July and October 2026.")),
 ("S90", "Salon Sam Baghdadi", H, "0", 78214, 393, {}),
 ("S91", "USA Barber", BB, "0", 78700, 436, {}),
 ("S92", "Prince Car Rental", CR, "0", 79200, 414, dict(ku=1, ph=P+"770 187 1110")),
 # 111-56 to 111-60
 ("S93", "Wsha Phone", M, "0", 80457, 571, dict(ku=1, ph=P+"770 481 7000;"+P+"770 152 8756")),
 ("S94", "Shyaw", O, "1", 80507, 200, dict(ku=1, ck=1, n="Red sign with ice cream tubs. A company office upstairs, or only an advert?")),
 ("S95", "iOne", M, "0", 81543, 414, dict(ku=1, two=1, n="A second iOne: the other is on the north side.")),
 ("S96", "Salon Gold", H, "1", 81543, 57, dict(ku=1)),
 ("SK25", "", D, "1", 82200, 81, dict(ku=1, ck=1, ph=P+"771 680 6667", n=K + " Tooth logo, next to Salon Gold.")),
 ("SK26", "", C | {"clothes": "women"}, "0", 82200, 474, dict(ku=1, ck=1, n=K + " Arabic script, with a drawing of a woman in a long red coat.")),
 ("SK27", "", {"amenity": "pharmacy", "healthcare": "pharmacy"}, "0", 82614, 446, dict(ku=1, ck=1, n=K + " Pharmacy with a purple cross.")),
 ("SK28", "", {"amenity": "doctors", "healthcare": "doctor"}, "1", 83071, 410, dict(ku=1, ck=1, n=K + " Long grey sign next to the pharmacy with three names. One practice, or three?")),
 # west of 111-60
 ("S97", "Relooking", B, "1", 84414, 120, dict(ku=1, ck=1, n="Beauty or skin clinic. Which floors?")),
 ("S98", "eSpace", {"shop": "electronics"}, "0", 84571, 430, {}),
]
OUT = ["Bakery with its shutters down (between Harem and Road 37)", "The shut shop with a broken S...BRESK sign", "New brick building beside Rizzoli (still being fitted out)", "Closed black kiosk by the statue", "Shops that face the side streets"]
# the picture was later extended to the east: every x above is counted from the old left edge
SHIFT = 5073
STREETS = [(a, x + SHIFT, n) for a, x, n in STREETS]; S = [(k, n, t, l, x + SHIFT, y, o) for k, n, t, l, x, y, o in S]

# ---------- 26 Dec 2026: every sign looked at again in the newest photos (15 Oct 2026, a few 19 Aug), Kurdish and Arabic names read by Claude, for Rawaz to check ----------
FA = {"shop": "fabric"}; DO = {"amenity": "doctors", "healthcare": "doctor"}; ph = lambda *n: ";".join(P + q for q in n)
S += [("SK29", "", D, "1", 83071 + SHIFT - 65, 410, dict(ku=1, n=K)), ("SK30", "", D, "1", 83071 + SHIFT - 130, 410, dict(ku=1, n=K))]   # the long grey sign over the pharmacy names three doctors
_ck = lambda n: dict(ck=1, n=n); _ok = lambda n="": dict(ck=0, n=n)
READ = {
 "S01": ("شیرینی جۆڵای نوێ", _ok("OSM has it already, so this updates that point.")), "S02": ("نەخۆشخانەی ڤێتنەری ڤێت پلەس", _ok()),
 "S03": ("", dict(lv="0")), "S04": ("", dict(lv="0", ck=0, n="The white and black building. Cavalli has a second building 60 m west, and both signs were still up on 15 October 2026.")),
 "S05": ("", dict(lv="0", ck=0, n="The board on the door gives a floor each to men, women and children, so it's one big clothes shop.")),
 "SK01": ("صالۆن زەیتون", _ok("A hairdresser for women, by its logo.")), "S06": ("الملكية الأردنية", _ok()),
 "SK02": ("کۆمپانیای ڕێگای گەشتڤان", dict(ck=0, tags=T, pic="@i9k1425", n="I read this name from the sign above Royal Jordanian. Check the spelling.")),
 "S07": ("کلینیکی جوانکاری کاڤاڵی", dict(lv="0", ck=0, n="The dark building next to Jersey Shop.")),
 "S09": ("پەڕاوگەی B&B", dict(ck=1, tags={"shop": "stationery"}, n="The pole sign says stationery and printing. Is it in the glass building between Jersey Shop and Asya Travel?")),
 "S11": ("بێست زەمان فۆن", _ok()), "S14": ("بەیک فۆر می بای ڕێناس", _ok("A cake shop. The white board next door is theirs too.")),
 "S15": ("ئاڵای زانست", _ok()), "SK04": ("نوسینگەی گوڵی جوان", _ok()), "SK05": ("پزیشکی ددان د. کۆچیار ڕۆستەم", dict(ck=0, ph=ph("770 381 3636"), n="I read this name from the tooth sign on the pole. The door is between Manolia and Onex.")),
 "S18": ("", _ok("Gent's barber and ladies salon.")), "S19": ("", dict(lv="0")), "S20": ("", _ck("Can people pay bills here? Then keep payment centre. If it's only the company's office, pick Company office.")),
 "SK06": ("سەنتەری بینایی", _ok("I read this name from the sign. Hengst is only the filter brand.")), "SK07": ("کلینیکی پسپۆڕی ددان د. ڕەوا جەمال عەبدول", _ck("I read this name from the red sign. Which floor?")),
 "S22": ("جیهانی نێرگەلەی ئەکسەرای", _ok()), "SK08": ("الشرقية المتحدة", _ck("I read this name from the sign. What do they do?")), "S23": ("جبال زون", dict(kl="ar", ck=1, n="The windows were covered with iPhone posters in October 2026. Is it still open?")),
 "S25": ("ئەدیلا", dict(name="Adela Boutique", ck=0, ph=ph("770 183 0404"), tags=C | {"clothes": "women"}, two=1, more="website=https://www.instagram.com/adela.suli/", n="OSM has it as tags on the building. Add it here, then use the correction that takes the shop tags off the building.")),
 "S26": ("", _ck("The board by the stairs also names د. دەرون سعید. Which floor?")), "S27": ("ئارایشتگای تانیا بیوتی", _ck("Board by the stairs. Which floor?")), "S28": ("فڕنی سەمون و شیرینی سیتی ستار", _ok()),
 "S29": ("ئێف ئێس", dict(name="FS Commando", ck=1, n="What does it sell?")), "S30": ("لوکسۆر گرووپ", dict(name="Luxor Group", ck=0, tags=O, pic="@8Au", n="The gold sign is under the second-floor windows.")),
 "S32": ("کۆمپانیای أعالي السحاب", dict(kl="ckb", ck=0, n="Lifts and escalators, says the sign.")), "S33": ("", _ck("Can people pay bills here? Then keep payment centre. If it's only an office, pick Company office.")),
 "S34": ("خالد النقشبندي", dict(kl="ar")), "SK09": ("د. تیشکۆ غفور فرج", _ok("I read this name from the sign. His specialty is too small to read.")), "S35": ("ئەیتیز", _ck("New since August 2026. Café, restaurant or fast food?")),
 "S102": ("کۆمپانیای بێشکان", dict(lv="1", ck=0, n="On the side of the corner building, which carries the same name.")),
 "S36": ("کۆمەڵەی ڕۆژ", dict(lv="0", n="For people with disabilities, says the sign.")), "SK10": ("بەڕێوبەرایەتی گشتی ئاوەدانکردنەوە و نیشتەجێکردنی سلێمانی", _ok("The board also names the directorate under it. Check the spelling.")),
 "SK11": ("جیهانی جگەرە", dict(lv="0", ck=0, n="Kiosk for cigarettes, hookah tobacco and phone cards.")), "S38": ("", _ok("OSM has the point 19 m too far east. This moves it into its building.")), "S39": ("بستنی نعمت", dict(kl="fa", n="The sign is in Persian.")),
 "SK12": ("هێزی هاوبەش", dict(name="HB", lv="1", ck=1, n="I read this from the upstairs windows. What do they do?")), "S40": ("تۆپ دیزاین", dict(ck=1, tags={"office": "engineer"}, n="The sign seems to say engineering consultants. Which floor?")),
 "S43": ("", dict(ck=1, n="Sign on the west side of MQ's building. Which floor, and what do they do?")), "S44": ("", dict(lv="0")), "S45": ("دۆلفین سی", _ck("Food stand under a tent, by the statue. A fixed place, or only sometimes there?")),
 "S46": ("دۆندرمەی گوڵان", _ok()), "SK13": ("کۆمپانیای دراگۆن", dict(ck=0, tags={"office": "lawyer"}, n="Scales and a gavel on the window, and contracts in the text, so a law office. Check the spelling.")),
 "S47": ("کۆمپانیای ئامشۆ", _ok()), "S48": ("کۆمپانیای بایۆلاب", dict(lv="1", ck=0, n="Supplies for laboratories, says the blue sign above Amsho. Their other sign is on the ground floor next door.")),
 "S50": ("", _ok()), "S53": ("مکتب رويل", dict(kl="ar")), "S55": ("", dict(ck=1, ph=ph("770 800 0143", "771 989 4524"), n="Still open?")),
 "SK14": ("ئاڵای نەورۆز تیلیکۆم", dict(name="Newroz Telecom, Fastlink", ck=0, n="I read this name from the sign. Check the spelling.")), "S56": ("سەرتاشخانەی زانا", _ok()), "S57": ("کافتریای شەوانی پاییز", _ok()),
 "S58": ("نوسینگەی میرانی حاجی یاسین", dict(name="Miran Car Rental")), "SK15": ("کۆمپانیای کاخان", _ok("Lit £ and $ signs in the window.")), "S59": ("فڕنی صمونی حجری یارا", _ok("Stone-oven bread. The orange banner says Yara Oven.")),
 "SK16": ("فرۆشگا و شیرەمەنی هانا", _ok("Yoghurt, cheese and cream, says the sign.")), "S60": ("", _ck("FlyErbil and Star Air share this ground floor. Two offices, or one travel agency? If it's one, leave the other out.")), "S61": ("", _ck("The same office as FlyErbil?")),
 "SK17": ("کۆمپانیای عەقاراتی شای بابان", dict(ck=1, tags=E, n="Real-estate company, says the sign. Ground floor or upstairs?")), "S63": ("", _ck("Which floor?")), "SK18": ("د. تاژان عوسمان بەرزنجی", _ok("I read this name from the sign.")),
 "SK19": ("نریمان احمد رشید", _ck("Lawyer's board by the stairs, next to Reza's. Which floor?")), "SK20": ("کوتاڵی گەڵا", _ok("The sign says fabric. Finished dresses stand in the window.")),
 "SK21": ("ماجد 3", dict(kl="ar", ck=0, n="The logo says Majd Brand Vape.")), "SK22": ("علي مدريد", _ok()), "S65": ("کڵاود تراڤڵ", _ok()), "SK24": ("کۆمپانیای عقاراتی موڵکی سلێمانی", _ok("I read this name from the sign.")),
 "S68": ("فرۆشگای پرۆست", _ok("CHIVAS is the biggest word on the sign, but the shop calls itself Prost Shop. Keep or shorten the English name.")), "S69": ("", _ok("Spelled like this on the sign. Vases, glass and china in the window.")), "S71": ("", _ck("What do they sell?")), "S73": ("أزياء الأميرات", _ok()), "S74": ("", {}),
 "S77": ("دایمۆند", dict(ck=0, tags={"shop": "interior_decoration"}, n="Wallpaper, wall panels, ceilings and parquet, says the green side sign.")), "S78": ("حازم عبود", dict(kl="ar", ck=0, n="OSM has this shop tagged as a hostel. This makes it cosmetics and takes the hostel tag off.")),
 "S79": ("", _ok("Snooker and billiards. The sign is on the second-floor balcony.")), "S83": ("", dict(ck=0, tags={"amenity": "training"}, n="The posters list languages, management and communication courses.")), "S85": ("شادمان فاشیۆن", _ok("OSM has it already, so this updates that point.")),
 "S87": ("", _ck("Curly writing on both sides of the building: Amina, Anika or Anita? And which floor?")), "S88": ("", _ck("Beauty courses, it seems. Which floor?")), "S92": ("", {}), "S93": ("ووشە فۆن", {}),
 "S94": ("کۆمپانیای دڵی گەرمیان", dict(name="Dli Garmian Company", more="brand=Shyaw", ck=0, n="Ice cream and dairy maker. Its brand, Shyaw, is on the upstairs windows.")), "S96": ("ئارایشتگەی گۆڵد", {}), "SK25": ("کلینیکی پزیشکی ددانی د. محمد احمد حاجی", dict(name="Dr. Mohammed Haji Dental Clinic", ck=0, n="I read this name from the windows.")),
 "SK26": ("كاف للأزياء", _ok()), "SK27": ("دەرمانخانەی چناران", _ok()), "SK28": ("د. یوسف جمال گوڵەیی", dict(ck=0, ph=ph("773 153 6363", "751 151 6363"), tags=DO | {"healthcare:speciality": "dermatology"}, n="Skin doctor. The long grey sign over the pharmacy names three doctors: he's the one on the right.")),
 "SK29": ("د. تروسکە فەرەیدون مجید", dict(ck=0, two=1, ph=ph("773 153 6363"), n="Dentist, in the middle of the long grey sign over the pharmacy.")), "SK30": ("د. تێشوو فەرەیدون مجید", dict(ck=0, ph=ph("773 153 6363"), n="Dentist, on the left of the long grey sign over the pharmacy. Check the spelling.")),
 "S97": ("", dict(ck=0, tags=DO | {"healthcare:speciality": "dermatology"}, n="Skin clinic of د. گوڵاڵە قادر کۆکۆیی, says the sign.")), "S100": ("", dict(n="Its sign was still up on 15 October 2026.")), "S101": ("", dict(lv="0")),
}
GONE = ["S99", "SK03", "S37", "S49", "S67", "S84", "SK23", "S101"]   # MAAD Center is in OSM on its building; SK03 is Bake for me's own board; the rest show no name
OUT += ["Sizzle Burger, a temporary kiosk (Rawaz, 26 Dec 2026)", "MAAD Center (in OSM already, on its building)", "Red kiosk, no sign (between Harem and Road 37)", "Blue logo of a woman's head next to Suli Outdoor, no name", "Travel agency left of موڵکی سلێمانی, no name seen", "Beauty posters above Organic Juices, no name", "Office with drawings of buildings, left of Ngin Boutique, no name readable"]
CLOSED = []   # the street picture here is from August and October 2026, and every shop in it was still there on 15 October
def _pic(q):   # "@i9k1425": that drive's photo nearest to that place along the road; "@8Au": the photo of its building
    import json
    if not str(q).startswith("@"): return q
    if q == "@8Au": return json.load(open("walk/south_building_photos.json"))["City Star"][0]
    return min((abs(v[1] - float(q[4:])), i) for i, v in json.load(open("walk/south_2026_frames.json")).items() if v[0][:3] == q[1:4])[1]
def _read():
    for k, name, tags, lv, x, y, o in S:
        if k in GONE: continue
        ku, c = READ.get(k, ("", {})); c = dict(c); r = (k, c.pop("name", name), c.pop("tags", tags), c.pop("lv", lv), x, y); o = {**o, **c}
        if "pic" in o: o["pic"] = _pic(o["pic"])
        if ku: o["kn"] = ku; o["n"] = o.get("n", "").replace(K, "I read this name from the sign. Check the spelling.").strip()
        assert not (o.get("n") or "").startswith(K), k
        yield (*r, {**o, "cd": "2026-08-19" if k == "SK05" else "2026-10-15"})   # the newest photo in which the shop can be seen
assert not (set(READ) | set(GONE)) - {q[0] for q in S}, (set(READ) | set(GONE)) - {q[0] for q in S}
S = list(_read())
# the earlier ones were uploaded on 26 Dec 2026: 193822812 (six) and 193823597 (Tania Beauty on floor 2)
# clean-up of the older points along the whole road, both sides (Rawaz, 26 Dec 2026, 17:53)
FIXES = [
 {
  "name": "Remove سه موونخانه (bakery)",
  "why": "The name only means bakery. Mardin Bakery, 12 m away, is in OSM at its real place.",
  "on": 1,
  "pic": "1785778715940866",
  "items": [
   {
    "t": "node",
    "id": 4678954396,
    "v": 4,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove maad store",
  "why": "Maad Center is in OSM on its own building. This second point stands 66 m away from it.",
  "on": 1,
  "pic": "1074865691745293",
  "items": [
   {
    "t": "node",
    "id": 3740038805,
    "v": 4,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove amay jola (bakery)",
  "why": "It stands at a house without a shop. Jollai Nwê Sweets, 32 m away, is in OSM at its real place.",
  "on": 1,
  "pic": "1074865691745293",
  "items": [
   {
    "t": "node",
    "id": 5953891986,
    "v": 3,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove Green Jet (money exchange)",
  "why": "It stands in the road by Wsha Phone, where no Green Jet sign shows. Green Jet Travel is in OSM on the north side.",
  "on": 1,
  "pic": "1260656866037454",
  "items": [
   {
    "t": "node",
    "id": 11656213522,
    "v": 3,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove Cheese Pizza",
  "why": "No sign with this name in your photos from November 2025 or 2026. Cloud Travel, Ali Madrid and Majid's vape shop are there now.",
  "on": 1,
  "pic": "2160878968133546",
  "items": [
   {
    "t": "node",
    "id": 5105662921,
    "v": 5,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove هيڤار (supermarket)",
  "why": "No sign with this name in your photos from November 2025 or 2026. Basoz Cosmetic, Chenar and Suli Pizza are there now.",
  "on": 1,
  "pic": "829552266284090",
  "items": [
   {
    "t": "node",
    "id": 5222905423,
    "v": 2,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove ايفار (convenience store)",
  "why": "No sign with this name in your photos from November 2025 or 2026. Kamal's office, Alyas and Fouad Barber are there now.",
  "on": 1,
  "pic": "4139668809617679",
  "items": [
   {
    "t": "node",
    "id": 11065547174,
    "v": 2,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove فلافل بنار 2 (falafel)",
  "why": "No sign with this name in your photos from November 2025 or 2026. Gulan Ice Cream is there now.",
  "on": 1,
  "pic": "1765083887912227",
  "items": [
   {
    "t": "node",
    "id": 5568844023,
    "v": 2,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove I Love Nutella",
  "why": "No sign with this name in your photos from November 2025 or 2026. Vibe Beauty and Best Onex are there now.",
  "on": 1,
  "pic": "1654311586423746",
  "items": [
   {
    "t": "node",
    "id": 6698998085,
    "v": 3,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove Barbera Cafe",
  "why": "No sign with this name in your photos from November 2025 or 2026. It stands in the road, between the office هەمووان and the parking.",
  "on": 1,
  "pic": "1352818033046103",
  "items": [
   {
    "t": "node",
    "id": 6070335485,
    "v": 3,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove Konkan Cafe",
  "why": "No sign with this name in your photos from November 2025 or 2026. It stands in the road in front of Kral Boutique and Bee Beauty.",
  "on": 1,
  "pic": "1018761021222887",
  "items": [
   {
    "t": "node",
    "id": 10243670905,
    "v": 3,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove Zhiannet Center (copy shop)",
  "why": "No sign with this name in your photos from November 2025 or 2026. It stands in the road between Bay Deniz and Bake for me.",
  "on": 1,
  "pic": "1637440497751338",
  "items": [
   {
    "t": "node",
    "id": 5530263323,
    "v": 3,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove Nafarga sim rishik (restaurant)",
  "why": "No sign with this name in your photos from November 2025 or 2026. Shawani Paiz Cafeteria, Zana Barber and Newroz Telecom are in that building now.",
  "on": 1,
  "pic": "2893305947709897",
  "items": [
   {
    "t": "node",
    "id": 6269602191,
    "v": 3,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove Zaneli Beauty Center",
  "why": "No sign with this name in your photos from November 2025 or 2026. eSpace and Relooking fill that building now.",
  "on": 1,
  "pic": "1840090700344867",
  "items": [
   {
    "t": "node",
    "id": 5908033285,
    "v": 2,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove two fast-food points without a name",
  "why": "Both stand in the middle of the road in front of Zhyar Fashion, with no name or other detail.",
  "on": 1,
  "pic": "1555161322173748",
  "items": [
   {
    "t": "node",
    "id": 7205584085,
    "v": 4,
    "gone": 1
   },
   {
    "t": "node",
    "id": 7205584185,
    "v": 3,
    "gone": 1
   }
  ]
 },
 {
  "name": "جبس الكرادة 3: date and address",
  "why": "Your own kiosk from 24 December. It went up before we added the date and the address.",
  "on": 1,
  "pic": "1711065296778840",
  "items": [
   {
    "t": "node",
    "id": 14516834181,
    "v": 2,
    "set": {
     "check_date": "2026-07-22",
     "addr:street": "شەقامی جەمال عیرفان ٣٩",
     "addr:street:en": "39 Jamal Erfan Street",
     "addr:city": "سلێمانی",
     "addr:postcode": "46001"
    }
   }
  ]
 },
 {
  "name": "Remove British Body (gym)?",
  "why": "No sign with this name in your photos from November 2025 or 2026. But the gym added itself in 2023, and it could be upstairs or at the back. Tick this if it has gone.",
  "on": 0,
  "pic": "1483035400395223",
  "items": [
   {
    "t": "node",
    "id": 10760046005,
    "v": 3,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove Dayholiday (travel company)?",
  "why": "No sign with this name in your photos from November 2025 or 2026. An office can be upstairs without a sign, so tick this only if you know it has gone.",
  "on": 0,
  "pic": "1735223831108455",
  "items": [
   {
    "t": "node",
    "id": 4936223424,
    "v": 3,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove GOBAN Architects?",
  "why": "No sign with this name in your photos from November 2025 or 2026. It stands in the road near iZone. An office can be upstairs without a sign.",
  "on": 0,
  "pic": "1248914894104739",
  "items": [
   {
    "t": "node",
    "id": 6030618685,
    "v": 4,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove GOLY SAN Co.?",
  "why": "No sign with this name in your photos from November 2025 or 2026. It stands behind Cavalli and Amez, so it may be on the street behind.",
  "on": 0,
  "pic": "3574541582711452",
  "items": [
   {
    "t": "node",
    "id": 6485089385,
    "v": 3,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove ICON reklam?",
  "why": "Mapped as an artwork in the road by Maad Center. It looks like an advertising board, and none shows in the photos.",
  "on": 0,
  "pic": "1683181396913746",
  "items": [
   {
    "t": "node",
    "id": 5605100721,
    "v": 3,
    "gone": 1
   }
  ]
 },
 {
  "name": "Remove the point تەلاری هەژان?",
  "why": "The building itself has this name now. The point says holiday flat, with a phone number and opening hours. Tick this if no flats are rented out there.",
  "on": 0,
  "pic": "2586204191853486",
  "items": [
   {
    "t": "node",
    "id": 6871861785,
    "v": 3,
    "gone": 1
   }
  ]
 }
]
# uploaded by Rawaz on 26 Dec 2026, 17:13 to 17:15 (changesets 193821570, 193821623 and 193821633): shop key -> OSM node
DONE = {"SK29": 14522826100, "S100": 14522832514, "S01": 8274581462, "S02": 14522832515, "S03": 14522832516, "S04": 14522832517, "S05": 14522832518, "SK01": 14522832519, "SK02": 14522832520, "S06": 14522832521, "S07": 14522832522, "S08": 14522832523, "S09": 14522832524, "S10": 14522832525, "S11": 14522832526, "S12": 14522832527, "S13": 14522832528, "S14": 14522832529, "S15": 14522832530, "SK04": 14522832531, "S16": 14522832532, "S17": 14522832533, "SK05": 14522832534, "S18": 14522832535, "S19": 14522832536, "S20": 14522832537, "S21": 14522832538, "SK06": 14522832539, "SK07": 14522832540, "S22": 14522832541, "SK08": 14522832542, "S23": 14522832543, "S24": 14522832544, "S25": 14522832545, "S26": 14522832546, "S27": 14522832547, "S28": 14522832549, "S30": 14522832548, "S29": 14522832550, "S31": 14522832551, "S32": 14522832552, "S33": 14522832553, "S34": 14522832554, "SK09": 14522832555, "S35": 14522832556, "S102": 14522832557, "S36": 14522832558, "SK10": 14522832559, "SK11": 14522832560, "S38": 12201444401, "SK12": 14522832561, "S39": 14522832562, "S40": 14522832563, "S41": 14522832564, "S42": 14522832565, "S43": 14522832566, "S44": 14522832567, "S45": 14522832568, "S46": 14522832569, "SK13": 14522832570, "S47": 11842914965, "S48": 14522831555, "S50": 14522831556, "S52": 14522831557, "S51": 14522831558, "S53": 14522831559, "S54": 14522831560, "S55": 14522831561, "SK14": 14522831562, "S57": 14522831563, "S56": 14522831564, "S58": 14522831565, "SK15": 14522831566, "S59": 14522831567, "SK16": 14522831568, "S60": 14522831569, "S61": 14522831570, "SK17": 14522831571, "S62": 14522831572, "S63": 14522831573, "SK19": 14522831575, "SK18": 14522831574, "S64": 14522831576, "SK20": 14522831577, "SK21": 14522831578, "SK22": 14522831579, "S65": 14522831580, "S66": 14522831581, "SK24": 14522831582, "S68": 14522831583, "S69": 14522831584, "S70": 14522831585, "S73": 14522831586, "S72": 14522831588, "S71": 14522831587, "S74": 14522831589, "S75": 14522831590, "S76": 14522831591, "S77": 14522831592, "S78": 7823877985, "S79": 14522831593, "S80": 14522831594, "S81": 14522831595, "S82": 14522831596, "S83": 14522831597, "S85": 13347123301, "S86": 14522831598, "S87": 14522831599, "S88": 14522831600, "S89": 14522844101, "S90": 14522844102, "S91": 14522844103, "S92": 14522844104, "S93": 14522844105, "S94": 14522844106, "S95": 14522844107, "S96": 14522844108, "SK26": 14522844110, "SK25": 14522844109, "SK27": 14522844111, "SK30": 14522844112, "SK28": 14522827264, "S97": 14522827265, "S98": 14522827266}
