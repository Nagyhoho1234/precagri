#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Mass-translate precision agriculture question banks and chapter content
from English to Hungarian using a rule-based translation engine.

Contains 100+ domain-specific English-to-Hungarian term mappings for
precision agriculture, plus structural translation for question banks.

Adapted from the Hidroinformatics mass_translate.py.

Usage:
    python mass_translate.py                          # translate all question banks
    python mass_translate.py --chapters 1 2 3         # translate specific chapters
    python mass_translate.py --input my_qbank.json    # translate a specific file
"""
import json
import re
import os
import sys
import argparse

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)

# ═══════════════════════════════════════════════════════════════════
# EXACT MATCH TRANSLATIONS (loaded from JSON files if available)
# ═══════════════════════════════════════════════════════════════════

EXACT = {}


def load_exact_translations():
    """Load exact translations from JSON files in the translations directory."""
    tdir = os.path.join(PROJECT_DIR, "precagri-tutor", "data", "translations")
    if os.path.isdir(tdir):
        for fn in os.listdir(tdir):
            if fn.endswith("_tr.json"):
                with open(os.path.join(tdir, fn), "r", encoding="utf-8") as f:
                    d = json.load(f)
                EXACT.update(d)
        print(f"Loaded {len(EXACT)} exact translations from {tdir}")


# ═══════════════════════════════════════════════════════════════════
# PRECISION AGRICULTURE TERMINOLOGY DICTIONARY
# English → Hungarian (100+ terms)
# Order: longer multi-word phrases first, then shorter/single words
# ═══════════════════════════════════════════════════════════════════

TERMS = [
    # ── Multi-word phrases (longest first to avoid partial matches) ──

    # Variable Rate Technology & Application
    ("variable rate application", "változó dózisú kijuttatás"),
    ("Variable rate application", "Változó dózisú kijuttatás"),
    ("variable rate technology", "változó dózisú technológia"),
    ("Variable rate technology", "Változó dózisú technológia"),
    ("variable rate seeding", "változó dózisú vetés"),
    ("variable rate fertilization", "változó dózisú trágyázás"),
    ("variable rate irrigation", "változó dózisú öntözés"),
    ("variable rate spraying", "változó dózisú permetezés"),
    ("variable rate lime application", "változó dózisú meszezés"),

    # Precision Agriculture core concepts
    ("precision agriculture", "precíziós mezőgazdaság"),
    ("Precision Agriculture", "Precíziós mezőgazdaság"),
    ("Precision agriculture", "Precíziós mezőgazdaság"),
    ("precision farming", "precíziós gazdálkodás"),
    ("Precision farming", "Precíziós gazdálkodás"),
    ("precision livestock farming", "precíziós állattenyésztés"),
    ("site-specific management", "helyspecifikus kezelés"),
    ("Site-specific management", "Helyspecifikus kezelés"),
    ("site-specific crop management", "helyspecifikus növénytermesztés"),
    ("prescription map", "kijuttatási térkép"),
    ("Prescription map", "Kijuttatási térkép"),
    ("application map", "kijuttatási térkép"),
    ("management zone", "kezelési zóna"),
    ("Management zone", "Kezelési zóna"),
    ("management zones", "kezelési zónák"),

    # Yield and Harvest
    ("yield monitor", "hozammérő"),
    ("Yield monitor", "Hozammérő"),
    ("yield monitoring", "hozammérés"),
    ("yield map", "hozamtérkép"),
    ("Yield map", "Hozamtérkép"),
    ("yield maps", "hozamtérképek"),
    ("yield mapping", "hozamtérképezés"),
    ("yield variability", "hozamvariabilitás"),
    ("yield potential", "hozampotenciál"),
    ("yield estimation", "hozambecslés"),
    ("yield prediction", "hozam-előrejelzés"),
    ("yield gap", "hozamrés"),
    ("yield loss", "hozamveszteség"),
    ("harvest index", "betakarítási index"),
    ("combine harvester", "kombájn"),

    # Soil
    ("soil sampling", "talajmintavétel"),
    ("Soil sampling", "Talajmintavétel"),
    ("soil sample", "talajminta"),
    ("soil samples", "talajminták"),
    ("soil analysis", "talajvizsgálat"),
    ("soil testing", "talajvizsgálat"),
    ("soil fertility", "talajtermékenység"),
    ("soil moisture", "talajnedvesség"),
    ("Soil moisture", "Talajnedvesség"),
    ("soil moisture sensor", "talajnedvesség-szenzor"),
    ("soil organic matter", "talaj szervesanyag-tartalom"),
    ("soil organic carbon", "talaj szerves szén"),
    ("soil compaction", "talajtömörödés"),
    ("soil conductivity", "talajvezetőképesség"),
    ("soil electrical conductivity", "talaj elektromos vezetőképessége"),
    ("apparent electrical conductivity", "látszólagos elektromos vezetőképesség"),
    ("soil texture", "talajszerkezet"),
    ("soil type", "talajtípus"),
    ("soil pH", "talaj pH"),
    ("soil nutrient", "talaj tápanyag"),
    ("soil nutrients", "talaj tápanyagok"),
    ("soil map", "talajtérkép"),
    ("soil mapping", "talajtérképezés"),
    ("soil survey", "talajfelmérés"),
    ("soil profile", "talajszelvény"),
    ("soil horizon", "talajszint"),
    ("soil erosion", "talajerózió"),
    ("Soil erosion", "Talajerózió"),
    ("soil health", "talajegészség"),
    ("soil water content", "talajvíztartalom"),
    ("field capacity", "szántóföldi vízkapacitás"),
    ("wilting point", "hervadáspont"),

    # Remote Sensing & Imaging
    ("remote sensing", "távérzékelés"),
    ("Remote sensing", "Távérzékelés"),
    ("satellite imagery", "műholdfelvétel"),
    ("satellite image", "műholdfelvétel"),
    ("multispectral imaging", "multispektrális képalkotás"),
    ("hyperspectral imaging", "hiperspektrális képalkotás"),
    ("thermal imaging", "termális képalkotás"),
    ("thermal infrared", "termális infravörös"),
    ("near-infrared", "közeli infravörös"),
    ("normalized difference vegetation index", "normalizált differenciált vegetációs index"),
    ("Normalized Difference Vegetation Index", "Normalizált differenciált vegetációs index"),
    ("vegetation index", "vegetációs index"),
    ("Vegetation index", "Vegetációs index"),
    ("vegetation indices", "vegetációs indexek"),
    ("leaf area index", "levélfelületi index"),
    ("Leaf area index", "Levélfelületi index"),
    ("crop canopy", "növényállomány"),
    ("Crop canopy", "Növényállomány"),
    ("canopy cover", "lombkorona-fedettség"),
    ("canopy reflectance", "lombkorona-reflexió"),
    ("spectral reflectance", "spektrális reflexió"),
    ("spectral signature", "spektrális jellemző"),
    ("ground truth", "terepi referencia"),
    ("ground truthing", "terepi ellenőrzés"),

    # GPS / GNSS / Navigation
    ("global positioning system", "globális helymeghatározó rendszer"),
    ("Global Positioning System", "Globális helymeghatározó rendszer"),
    ("global navigation satellite system", "globális műholdas navigációs rendszer"),
    ("real-time kinematic", "valós idejű kinematikus"),
    ("Real-Time Kinematic", "Valós idejű kinematikus"),
    ("differential GPS", "differenciális GPS"),
    ("Differential GPS", "Differenciális GPS"),
    ("auto-steering", "automata kormányzás"),
    ("auto-guidance", "automata vezetés"),
    ("guidance system", "vezetési rendszer"),
    ("lightbar", "fénycsík"),
    ("pass-to-pass accuracy", "sávról sávra pontosság"),
    ("swath width", "munkaszélesség"),

    # UAV / Drones
    ("unmanned aerial vehicle", "pilóta nélküli légi jármű"),
    ("Unmanned Aerial Vehicle", "Pilóta nélküli légi jármű"),
    ("unmanned aircraft system", "pilóta nélküli légijármű-rendszer"),
    ("drone survey", "drónos felmérés"),
    ("aerial survey", "légi felmérés"),
    ("flight planning", "repülési terv"),
    ("photogrammetry", "fotogrammetria"),
    ("orthomosaic", "ortomozaik"),
    ("point cloud", "pontfelhő"),
    ("digital surface model", "digitális felszínmodell"),

    # Crop Protection & Agronomy
    ("crop protection", "növényvédelem"),
    ("Crop protection", "Növényvédelem"),
    ("crop rotation", "vetésforgó"),
    ("Crop rotation", "Vetésforgó"),
    ("crop scouting", "növényállomány-felderítés"),
    ("weed detection", "gyomfelismerés"),
    ("weed mapping", "gyomtérképezés"),
    ("weed management", "gyomszabályozás"),
    ("pest management", "kártevő-kezelés"),
    ("pest detection", "kártevő-felismerés"),
    ("disease detection", "betegségfelismerés"),
    ("plant stress", "növényi stressz"),
    ("plant health", "növényegészség"),
    ("nitrogen management", "nitrogéngazdálkodás"),
    ("nutrient management", "tápanyag-gazdálkodás"),
    ("Nutrient management", "Tápanyag-gazdálkodás"),
    ("nutrient uptake", "tápanyag-felvétel"),
    ("fertilizer recommendation", "trágyázási javaslat"),
    ("fertilizer application", "trágyakijuttatás"),
    ("crop growth model", "növénynövekedési modell"),
    ("crop growth stage", "növényfejlődési stádium"),
    ("growing season", "tenyészidőszak"),
    ("phenological stage", "fenológiai stádium"),
    ("biomass estimation", "biomassza-becslés"),
    ("chlorophyll content", "klorofilltartalom"),

    # Irrigation
    ("drip irrigation", "csepegtető öntözés"),
    ("Drip irrigation", "Csepegtető öntözés"),
    ("center pivot", "körforgó öntözőrendszer"),
    ("sprinkler irrigation", "szórófejes öntözés"),
    ("irrigation scheduling", "öntözési ütemezés"),
    ("water use efficiency", "vízhasználati hatékonyság"),
    ("evapotranspiration", "evapotranszspiráció"),
    ("Evapotranspiration", "Evapotranszspiráció"),
    ("crop water demand", "növény vízigénye"),
    ("deficit irrigation", "hiányöntözés"),

    # GIS & Spatial
    ("geographic information system", "térinformatikai rendszer"),
    ("Geographic Information System", "Térinformatikai rendszer"),
    ("spatial variability", "térbeli variabilitás"),
    ("Spatial variability", "Térbeli variabilitás"),
    ("spatial resolution", "térbeli felbontás"),
    ("temporal resolution", "időbeli felbontás"),
    ("spatial interpolation", "térbeli interpoláció"),
    ("geostatistics", "geostatisztika"),
    ("Geostatistics", "Geostatisztika"),
    ("kriging", "krigelés"),
    ("Kriging", "Krigelés"),
    ("semivariogram", "szemivariogram"),
    ("inverse distance weighting", "inverz távolságsúlyozás"),
    ("digital elevation model", "digitális domborzatmodell"),
    ("Digital Elevation Model", "Digitális domborzatmodell"),
    ("coordinate system", "koordináta-rendszer"),
    ("coordinate reference system", "koordináta-vonatkoztatási rendszer"),

    # Data & Technology
    ("decision support system", "döntéstámogató rendszer"),
    ("Decision support system", "Döntéstámogató rendszer"),
    ("farm management information system", "gazdaságirányítási információs rendszer"),
    ("Farm Management Information System", "Gazdaságirányítási információs rendszer"),
    ("on-board computer", "fedélzeti számítógép"),
    ("data logger", "adatrögzítő"),
    ("data acquisition", "adatgyűjtés"),
    ("data processing", "adatfeldolgozás"),
    ("machine learning", "gépi tanulás"),
    ("Machine learning", "Gépi tanulás"),
    ("deep learning", "mélytanulás"),
    ("Deep learning", "Mélytanulás"),
    ("artificial intelligence", "mesterséges intelligencia"),
    ("Artificial intelligence", "Mesterséges intelligencia"),
    ("neural network", "neurális hálózat"),
    ("random forest", "véletlen erdő"),
    ("support vector machine", "tartóvektor-gép"),
    ("image classification", "képosztályozás"),
    ("object detection", "objektumdetekció"),
    ("edge computing", "peremszámítás"),
    ("cloud computing", "felhőalapú számítás"),
    ("Internet of Things", "dolgok internete"),
    ("internet of things", "dolgok internete"),

    # ISOBUS / Standards
    ("task controller", "feladatvezérlő"),
    ("implement control", "munkagép-vezérlés"),
    ("section control", "szekciószabályozás"),
    ("Section control", "Szekciószabályozás"),
    ("overlap reduction", "átfedéscsökkentés"),
    ("headland management", "fordulósáv-kezelés"),
    ("tramline", "technológiai nyomvonal"),

    # Economics & Sustainability
    ("return on investment", "megtérülés"),
    ("Return on investment", "Megtérülés"),
    ("cost-benefit analysis", "költség-haszon elemzés"),
    ("input optimization", "inputoptimalizálás"),
    ("environmental impact", "környezeti hatás"),
    ("Environmental impact", "Környezeti hatás"),
    ("carbon footprint", "szénlábnyom"),
    ("Carbon footprint", "Szénlábnyom"),
    ("sustainable agriculture", "fenntartható mezőgazdaság"),
    ("Sustainable agriculture", "Fenntartható mezőgazdaság"),
    ("sustainability", "fenntarthatóság"),
    ("Sustainability", "Fenntarthatóság"),
    ("traceability", "nyomon követhetőség"),
    ("food safety", "élelmiszerbiztonság"),
    ("farm economics", "gazdálkodás-gazdaságtan"),

    # ── Single-word terms ──
    ("NDVI", "NDVI"),
    ("GNSS", "GNSS"),
    ("RTK", "RTK"),
    ("ISOBUS", "ISOBUS"),
    ("LiDAR", "LiDAR"),
    ("GIS", "GIS"),
    ("GPS", "GPS"),
    ("UAV", "UAV"),
    ("IoT", "IoT"),
    ("fertilizer", "műtrágya"),
    ("Fertilizer", "Műtrágya"),
    ("herbicide", "herbicid"),
    ("Herbicide", "Herbicid"),
    ("pesticide", "peszticid"),
    ("Pesticide", "Peszticid"),
    ("fungicide", "fungicid"),
    ("Fungicide", "Fungicid"),
    ("insecticide", "inszekticid"),
    ("nitrogen", "nitrogén"),
    ("Nitrogen", "Nitrogén"),
    ("phosphorus", "foszfor"),
    ("Phosphorus", "Foszfor"),
    ("potassium", "kálium"),
    ("Potassium", "Kálium"),
    ("micronutrient", "mikroelem"),
    ("micronutrients", "mikroelemek"),
    ("macronutrient", "makroelem"),
    ("macronutrients", "makroelemek"),
    ("sensor", "szenzor"),
    ("Sensor", "Szenzor"),
    ("sensors", "szenzorok"),
    ("actuator", "beavatkozó"),
    ("actuators", "beavatkozók"),
    ("tillage", "talajművelés"),
    ("Tillage", "Talajművelés"),
    ("no-till", "direktvetés"),
    ("irrigation", "öntözés"),
    ("Irrigation", "Öntözés"),
    ("sprayer", "permetező"),
    ("Sprayer", "Permetező"),
    ("nozzle", "szórófej"),
    ("nozzles", "szórófejek"),
    ("seeder", "vetőgép"),
    ("planter", "vetőgép"),
    ("combine", "kombájn"),
    ("tractor", "traktor"),
    ("Tractor", "Traktor"),
    ("implement", "munkagép"),
    ("implements", "munkagépek"),
    ("agronomy", "agronómia"),
    ("Agronomy", "Agronómia"),
    ("agronomist", "agronómus"),
    ("phenology", "fenológia"),
    ("Phenology", "Fenológia"),
    ("topography", "domborzat"),
    ("Topography", "Domborzat"),
    ("georeference", "georeferencia"),
    ("georeferencing", "georeferálás"),
    ("orthorectification", "ortorektifikálás"),
    ("bandwidth", "sávszélesség"),
    ("wavelength", "hullámhossz"),
    ("reflectance", "reflexió"),
    ("Reflectance", "Reflexió"),
    ("transmittance", "transzmittancia"),
    ("absorbance", "abszorbancia"),
    ("calibration", "kalibráció"),
    ("Calibration", "Kalibráció"),
    ("validation", "validáció"),
    ("Validation", "Validáció"),
    ("interpolation", "interpoláció"),
    ("Interpolation", "Interpoláció"),
    ("extrapolation", "extrapoláció"),
    ("resolution", "felbontás"),
    ("Resolution", "Felbontás"),
    ("accuracy", "pontosság"),
    ("Accuracy", "Pontosság"),
    ("precision", "precízió"),
    ("Precision", "Precízió"),
    ("threshold", "küszöbérték"),
    ("Threshold", "Küszöbérték"),
    ("algorithm", "algoritmus"),
    ("Algorithm", "Algoritmus"),
    ("dataset", "adathalmaz"),
    ("Dataset", "Adathalmaz"),
    ("workflow", "munkafolyamat"),
    ("Workflow", "Munkafolyamat"),
    ("raster", "raszter"),
    ("Raster", "Raszter"),
    ("vector", "vektor"),
    ("Vector", "Vektor"),
    ("polygon", "poligon"),
    ("Polygon", "Poligon"),
    ("shapefile", "shapefile"),
    ("buffer", "puffer"),
    ("Buffer", "Puffer"),
    ("pixel", "pixel"),
    ("bandwidth", "sávszélesség"),
]


def apply_terms(text):
    """Apply term replacements to text."""
    result = text
    for eng, hun in TERMS:
        if " " in eng or "-" in eng:
            result = result.replace(eng, hun)
        else:
            result = re.sub(r"\b" + re.escape(eng) + r"\b", hun, result)
    return result


# ═══════════════════════════════════════════════════════════════════
# TRANSLATION FUNCTIONS
# ═══════════════════════════════════════════════════════════════════

def is_numeric_or_code(text):
    """Check if text is purely numeric, a code, or very short technical."""
    t = text.strip()
    if re.match(r"^[\d.,\-–+<>~≈°/\s%]+$", t):
        return True
    if re.match(
        r"^[\d.,]+\s*(m|km|mm|cm|m²|km²|ha|t|kg|g|mg|l|ml|"
        r"MB|GB|TB|ppm|%|°C|bar|kPa|MPa)$",
        t,
    ):
        return True
    if re.match(r"^\.\w+$", t):  # file extensions
        return True
    if re.match(r"^EPSG:\d+$", t):
        return True
    if len(t) <= 3 and t.isalnum():
        return True
    return False


def tr(text):
    """Translate English text to Hungarian."""
    if not text or not isinstance(text, str):
        return text

    # 1. Check exact match
    if text in EXACT:
        return EXACT[text]

    # 2. Short numeric/technical values stay unchanged
    if is_numeric_or_code(text):
        return text

    # 3. Apply term replacements
    result = apply_terms(text)
    if result != text:
        return result

    # 4. Return original (untranslated) -- needs LLM pass for full translation
    return text


def tr_opt(opt):
    """Translate MCQ option preserving A)/B)/C)/D) prefix."""
    m = re.match(r"^([A-D]\)\s*)(.*)", opt)
    if m:
        return m.group(1) + tr(m.group(2))
    return tr(opt)


def translate_question(q):
    """Translate one question dict."""
    t = q.get("type", "mcq")
    r = {"type": t}

    if t == "mcq":
        r["question"] = tr(q["question"])
        r["options"] = [tr_opt(o) for o in q["options"]]
        r["correct"] = q["correct"]
        r["explanation"] = tr(q.get("explanation", ""))
    elif t == "true_false":
        r["question"] = tr(q["question"])
        r["correct"] = q["correct"]
        r["explanation"] = tr(q.get("explanation", ""))
    elif t == "fill_blank":
        r["question"] = tr(q["question"])
        r["correct"] = tr(q["correct"])
        r["explanation"] = tr(q.get("explanation", ""))
    elif t == "essay":
        r["question"] = tr(q["question"])
        r["correct"] = tr(q.get("correct", ""))
        r["explanation"] = tr(q.get("explanation", ""))
    else:
        # Unknown type: translate what we can
        for key in q:
            if key == "type":
                continue
            if isinstance(q[key], str):
                r[key] = tr(q[key])
            elif isinstance(q[key], list):
                r[key] = [tr(item) if isinstance(item, str) else item for item in q[key]]
            else:
                r[key] = q[key]

    return r


def process_chapter(ch_num, input_dir, output_dir):
    """Process one chapter's question bank."""
    infile = os.path.join(input_dir, f"ch{ch_num:02d}.json")
    outfile = os.path.join(output_dir, f"ch{ch_num:02d}.json")

    if not os.path.exists(infile):
        print(f"  ch{ch_num:02d}: SKIPPED (file not found: {infile})")
        return 0

    with open(infile, "r", encoding="utf-8") as f:
        en = json.load(f)

    hu = [translate_question(q) for q in en]

    # Count translated (question text changed)
    translated = sum(
        1 for i in range(len(en))
        if hu[i].get("question") != en[i].get("question")
    )

    os.makedirs(output_dir, exist_ok=True)
    with open(outfile, "w", encoding="utf-8") as f:
        json.dump(hu, f, ensure_ascii=False, indent=2)

    print(f"  ch{ch_num:02d}: {translated}/{len(en)} questions translated -> {outfile}")
    return translated


def main():
    parser = argparse.ArgumentParser(
        description="Translate PA question banks from English to Hungarian"
    )
    parser.add_argument(
        "--chapters",
        nargs="+",
        type=int,
        default=list(range(1, 21)),
        help="Chapter numbers to translate (default: 1-20)",
    )
    parser.add_argument(
        "--input-dir",
        default=os.path.join(PROJECT_DIR, "precagri-tutor", "data", "qbank_parts"),
        help="Input directory with English question bank JSON files",
    )
    parser.add_argument(
        "--output-dir",
        default=os.path.join(PROJECT_DIR, "precagri-tutor", "data", "qbank_parts_hu"),
        help="Output directory for Hungarian translations",
    )
    parser.add_argument(
        "--input",
        help="Translate a single JSON file instead of chapter banks",
    )
    args = parser.parse_args()

    load_exact_translations()

    if args.input:
        # Single file mode
        with open(args.input, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            result = [translate_question(q) for q in data]
        else:
            result = translate_question(data)
        outfile = args.input.replace(".json", "_hu.json")
        with open(outfile, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"Translated -> {outfile}")
        return

    # Batch mode
    print(f"Translating chapters: {args.chapters}")
    print(f"Input:  {args.input_dir}")
    print(f"Output: {args.output_dir}")
    print(f"Terms in dictionary: {len(TERMS)}")
    print()

    total = 0
    total_questions = 0
    for ch in args.chapters:
        count = process_chapter(ch, args.input_dir, args.output_dir)
        total += count

    print(f"\nTotal questions with term replacements: {total}")
    print(
        "Note: Full sentence translation requires an LLM pass. "
        "This script handles terminology substitution only."
    )


if __name__ == "__main__":
    main()
