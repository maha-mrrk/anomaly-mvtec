# -*- coding: utf-8 -*-
"""
Génère une présentation PowerPoint qui explique le projet anomaly-mvtec.
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Cm
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

ROOT = r"C:\Users\HP\anomaly-mvtec"
FIG = os.path.join(ROOT, "results", "figures")
OUT = os.path.join(ROOT, "report", "presentation_projet_anomalies_mvtec.pptx")

prs = Presentation()
prs.slide_width = Inches(13.333)  # widescreen
prs.slide_height = Inches(7.5)

BRAND = RGBColor(0x1F, 0x4E, 0x79)
ACCENT = RGBColor(0x2E, 0x75, 0xB6)
GREEN = RGBColor(0x2E, 0x7D, 0x32)
RED = RGBColor(0xC6, 0x28, 0x28)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x22, 0x22, 0x22)
MUTED = RGBColor(0x44, 0x44, 0x44)


def add_bg(slide, color=RGBColor(0xFB, 0xFC, 0xFE)):
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = color


def add_title_bar(slide, title, subtitle=None):
    # top bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.0))
    bar.fill.solid()
    bar.fill.fore_color.rgb = BRAND
    bar.line.fill.background()
    tx = slide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(12), Inches(0.5))
    p = tx.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE
    if subtitle:
        p2 = tx.text_frame.add_paragraph()
        p2.text = subtitle
        p2.font.size = Pt(14)
        p2.font.color.rgb = RGBColor(0xD6, 0xE6, 0xF5)


def add_bullets(slide, items, left=0.6, top=1.3, width=12.0, height=5.6, font_size=18, color=DARK, level=0):
    tx = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tx.text_frame
    tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        # support tuples (text, level)
        if isinstance(it, tuple):
            text, lvl = it
        else:
            text, lvl = it, 0
        p.text = text
        p.level = lvl
        p.font.size = Pt(font_size if lvl == 0 else max(14, font_size - 2))
        p.font.color.rgb = color
        p.space_after = Pt(6)
    return tx


def add_body_slide(title, bullets, subtitle=None, notes=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    add_bg(slide)
    add_title_bar(slide, title, subtitle)
    add_bullets(slide, bullets)
    if notes:
        slide.notes_slide.notes_text_frame.text = notes
    return slide


def add_image(slide, path, left, top, width=None, height=None):
    if not os.path.exists(path):
        tx = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(4), Inches(0.5))
        tx.text_frame.paragraphs[0].text = f"[image manquante: {os.path.basename(path)}]"
        tx.text_frame.paragraphs[0].font.size = Pt(10)
        tx.text_frame.paragraphs[0].font.color.rgb = RED
        return None
    kwargs = {"left": Inches(left), "top": Inches(top)}
    if width:
        kwargs["width"] = Inches(width)
    if height:
        kwargs["height"] = Inches(height)
    return slide.shapes.add_picture(path, **kwargs)


def add_table(slide, headers, rows, left, top, width, col_widths=None):
    cols = len(headers)
    rcount = len(rows) + 1
    table_shape = slide.shapes.add_table(rcount, cols, Inches(left), Inches(top), Inches(width), Inches(0.4 * rcount))
    table = table_shape.table
    if col_widths:
        for i, w in enumerate(col_widths):
            table.columns[i].width = Inches(w)
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = BRAND
        para = cell.text_frame.paragraphs[0]
        para.font.bold = True
        para.font.size = Pt(11)
        para.font.color.rgb = WHITE
        para.alignment = PP_ALIGN.CENTER
    for r, row in enumerate(rows, start=1):
        for c, val in enumerate(row):
            cell = table.cell(r, c)
            cell.text = str(val)
            para = cell.text_frame.paragraphs[0]
            para.font.size = Pt(10)
            para.font.color.rgb = DARK
            para.alignment = PP_ALIGN.CENTER
            if r % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(0xEB, 0xF3, 0xFB)
    return table_shape


def add_kpi_box(slide, label, value, left, top, width=2.2, height=1.0, fill=RGBColor(0xEB, 0xF5, 0xFB)):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = fill
    box.line.color.rgb = RGBColor(0xB0, 0xD0, 0xC8)
    tf = box.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    p.text = value
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = BRAND
    p.alignment = PP_ALIGN.CENTER
    p2 = tf.add_paragraph()
    p2.text = label
    p2.font.size = Pt(10)
    p2.font.color.rgb = MUTED
    p2.alignment = PP_ALIGN.CENTER
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE


# -------------------- SLIDE 1: TITLE --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, BRAND)
# decorative block
decor = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.5), 0, Inches(4.833), prs.slide_height)
decor.fill.solid()
decor.fill.fore_color.rgb = RGBColor(0x16, 0x3E, 0x64)
decor.line.fill.background()

tx = slide.shapes.add_textbox(Inches(0.8), Inches(2.0), Inches(8.0), Inches(1.5))
tf = tx.text_frame
p = tf.paragraphs[0]
p.text = "Détection d'anomalies industrielles sur MVTec AD"
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = WHITE

p2 = tf.add_paragraph()
p2.text = "VAE • SimSiam • DINO ViT — calibration, robustesse adversariale & déploiement edge"
p2.font.size = Pt(18)
p2.font.color.rgb = RGBColor(0xD6, 0xE6, 0xF5)
p2.space_before = Pt(10)

tx2 = slide.shapes.add_textbox(Inches(0.8), Inches(4.2), Inches(7.5), Inches(2.0))
tf2 = tx2.text_frame
p = tf2.paragraphs[0]
p.text = "Projet : anomaly-mvtec  |  Catégories : carpet, screw, cable"
p.font.size = Pt(14)
p.font.color.rgb = RGBColor(0xD6, 0xE6, 0xF5)
p = tf2.add_paragraph()
p.text = "Dépôt : github.com/maha-mrrk/anomaly-mvtec  •  Exécution : Google Colab (GPU Tesla T4)"
p.font.size = Pt(14)
p.font.color.rgb = RGBColor(0xD6, 0xE6, 0xF5)
p = tf2.add_paragraph()
p.text = "Livrables : notebooks reproductibles + src modulaire + résultats CSV/figures + rapport"
p.font.size = Pt(14)
p.font.color.rgb = RGBColor(0xD6, 0xE6, 0xF5)

# -------------------- SLIDE 2: CONTEXTE --------------------
add_body_slide(
    "1. Contexte & objectif",
    [
        "Contexte industriel : un défaut non détecté coûte cher (rappels, sécurité, image de marque) ; une fausse alarme aussi (rebuts inutiles, arrêts de ligne).",
        "Problème : détecter des anomalies visuelles à partir d'images, avec peu ou pas d'exemples défectueux à l'entraînement (apprentissage sur images normales).",
        "Objectifs du projet :",
        ("Construire un pipeline de détection d'anomalies image + localisation pixel (heatmap).", 1),
        ("Comparer 3 familles : génératif (VAE), auto-supervisé (SimSiam), features pré-entraînées (DINO ViT).", 1),
        ("Évaluer avec des métriques standard (AUROC image/pixel, AUPRO) sur 3 catégories MVTec.", 1),
        ("Étudier la calibration des scores et le choix du seuil de décision (contexte métier).", 1),
        ("Tester la robustesse adversariale (FGSM/PGD) et des défenses.", 1),
        ("Évaluer le compromis performance / coût pour un déploiement edge (taille, latence).", 1),
    ],
    subtitle="Détecter, localiser, décider de façon fiable"
)

# -------------------- SLIDE 3: DATASET --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, "2. Dataset : MVTec Anomaly Detection (AD)", "3 catégories sélectionnées : carpet (texture), screw (objet), cable (objet)")
add_bullets(slide, [
    "Structure MVTec par catégorie : train/good (normales) ; test/good + test/<defaut> ; ground_truth/<defaut>/*_mask.png.",
    "Entraînement : uniquement sur images normales (pas de défauts vus à l'apprentissage).",
    "Split : train/val_normal = 80/20 sur train/good (seed=42). Test = test officiel MVTec.",
    "Prétraitement : Resize 128×128 (VAE/SimSiam) ou 224×224 (DINO, entrée ViT). ToTensor ; normalisation ImageNet pour les backbones pré-entraînés.",
    "Masques : redimensionnés en nearest-neighbor, binarisés (>0) pour l'évaluation pixel.",
    "Cas particulier : screw est en niveaux de gris → converti en RGB (3 canaux) pour un pipeline unifié.",
], left=0.6, top=1.3, width=7.2, height=5.5, font_size=16)
add_table(slide,
    ["Catégorie", "Type", "Train (good)", "Val normal", "Test normal", "Test défaut"],
    [
        ["carpet", "texture", "224", "56", "28", "89"],
        ["screw",  "objet",   "256", "64", "41", "119"],
        ["cable",  "objet",   "192", "48", "58", "92"],
    ],
    left=8.1, top=1.8, width=4.8, col_widths=[1.0,0.8,0.8,0.8,0.8,0.8])
tx = slide.shapes.add_textbox(Inches(8.1), Inches(4.2), Inches(4.8), Inches(2.5))
tf = tx.text_frame
p = tf.paragraphs[0]
p.text = "Pourquoi ces 3 catégories ?"
p.font.bold = True; p.font.size = Pt(14); p.font.color.rgb = BRAND
for t in ["• carpet : texture périodique (défauts subtils de surface)", "• screw : petit objet, défauts fins/localisés", "• cable : objet structuré, plusieurs types de défauts"]:
    pp = tf.add_paragraph(); pp.text = t; pp.font.size = Pt(12); pp.font.color.rgb = DARK

# -------------------- SLIDE 4: STRUCTURE REPO --------------------
add_body_slide(
    "3. Structure du projet (repo)",
    [
        "anomaly-mvtec/",
        ("src/ : code réutilisable (modules Python)", 1),
        ("  config.py — chemins (Drive/Colab), seed, device, préparation des données (tar.xz)", 2),
        ("  data.py — list_train_val, list_test, MVTecDataset (image + masque)", 2),
        ("  scoring.py — lissage gaussien, score image (max / top-k%), predict_maps", 2),
        ("  metrics.py — image_auroc, pixel_auroc, AUPRO, evaluate(), log_result()", 2),
        ("  models/vae.py — ConvVAE + vae_loss (reconstruction + β·KL)", 2),
        ("  models/simsiam.py — augmentations, TwoViews, SimSiam (ResNet-18), loss cosine", 2),
        ("  models/dino.py — DinoDetector (ViT gelé, banque mémoire, k-NN patch)", 2),
        ("  attacks.py — (vide, attaques implémentées dans le notebook 06)", 2),
        ("notebooks/ : 00_setup → 08_results (pipeline complet, exécutable sur Colab)", 1),
        ("results/ : CSV (métriques/ablations/attaques/edge) + figures (heatmaps, courbes)", 1),
        ("report/ : rapport PDF + présentation", 1),
        ("Environnement : Python, PyTorch/torchvision, scikit-learn, scikit-image, pandas, matplotlib.", 1),
    ],
    subtitle="Code modulaire + notebooks d'expérimentation + résultats traçables"
)

# -------------------- SLIDE 5: PIPELINE --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, "4. Pipeline global & métriques", "Principe commun à tous les modèles")
add_bullets(slide, [
    "1) Entraîner / préparer un modèle sur des images NORMALES uniquement.",
    "2) Pour une image test : produire une carte d'anomalie (H×W) → score élevé = zone suspecte.",
    "3) Post-traitement : lissage gaussien (σ=4) pour réduire le bruit des cartes.",
    "4) Score image = agrégation de la carte : max (ou moyenne du top-k%).",
    "5) Seuil τ → décision ANORMAL / NORMAL (choix du seuil = enjeu métier).",
    "6) Évaluation :",
    ("AUROC image : capacité à classer images normales vs anormales (indépendant du seuil).", 1),
    ("AUROC pixel : capacité à localiser les pixels défectueux (vs masque ground-truth).", 1),
    ("AUPRO : overlap par région de défaut (PRO) jusqu'à FPR=30% — mieux pour petits défauts.", 1),
], left=0.6, top=1.3, width=7.0, height=5.5, font_size=16)
# pipeline diagram
shapes = slide.shapes
labels = ["Image test", "Modèle\n(normal)", "Carte\nd'anomalie", "Lissage σ", "Score\nimage", "Décision"]
x0 = 7.8
for i, lab in enumerate(labels):
    top = 1.6 + i * 0.9
    box = shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x0), Inches(top), Inches(2.0), Inches(0.6))
    box.fill.solid()
    box.fill.fore_color.rgb = RGBColor(0xE8, 0xF1, 0xFA) if i < 5 else RGBColor(0xE8, 0xF5, 0xE9)
    box.line.color.rgb = ACCENT
    tf = box.text_frame; tf.clear()
    p = tf.paragraphs[0]; p.text = lab; p.font.size = Pt(12); p.font.bold = True
    p.font.color.rgb = BRAND; p.alignment = PP_ALIGN.CENTER
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    if i < len(labels)-1:
        arr = shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(x0+0.85), Inches(top+0.62), Inches(0.3), Inches(0.26))
        arr.fill.solid(); arr.fill.fore_color.rgb = ACCENT; arr.line.fill.background()

# -------------------- SLIDE 6: BASELINE --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, "5. Baseline : image moyenne des normales", "Référence simple (sanity check)")
add_bullets(slide, [
    "Idée : calculer la moyenne pixel-par-pixel des images d'entraînement normales.",
    "Score d'anomalie : |image - moyenne| (écart absolu), puis carte moyennée sur les canaux.",
    "Aucun apprentissage : juste une référence pour valider le pipeline et les métriques.",
    "Résultats (AUROC image / pixel / AUPRO) :",
    ("carpet : 0.395 / 0.715 / 0.460", 1),
    ("screw  : 0.230 / 0.878 / 0.628", 1),
    ("cable  : 0.635 / 0.901 / 0.532  → moyenne image 0.42", 1),
    "Constat : très faible en détection image (≈ hasard, voire pire sur carpet/screw car la moyenne floute la structure).",
    "La localisation pixel est meilleure que le hasard car les défauts créent des écarts locaux, mais insuffisante pour décider au niveau image.",
], left=0.6, top=1.3, width=11.5, height=5.5, font_size=17)

# -------------------- SLIDE 7: VAE --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, "6. Modèle génératif : VAE convolutionnel", "Reconstruire le normal → les défauts se reconstruisent mal")
add_bullets(slide, [
    "Architecture (128×128) : encodeur 5 conv stride-2 (128→4), latent z_dim=128 (μ, logvar), décodeur symétrique, sortie Sigmoid.",
    "Perte : L = MSE_reconstruction (somme/image) + β · KL(q(z|x) || N(0,I)).",
    "Score : carte d'anomalie = erreur de reconstruction moyenne par pixel (|x - x̂|² sur canaux).",
    "Entraînement : 150 époques, Adam lr=1e-3, batch 32, uniquement normales. Ablation β ∈ {0.001, 0.01, 0.1}.",
    "Résultats (β=0.01, retenu) :",
    ("carpet 0.547 img / 0.853 pix / 0.511 AUPRO", 1),
    ("screw  0.631 / 0.975 / 0.891", 1),
    ("cable  0.699 / 0.914 / 0.615  → moyenne 0.626 / 0.914 / 0.672", 1),
    "Lecture : bonne localisation pixel, mais détection image limitée (le VAE reconstruit parfois « trop bien », même les défauts).",
], left=0.6, top=1.3, width=6.8, height=5.5, font_size=15)
add_image(slide, os.path.join(FIG, "vae_training.png"), left=7.6, top=1.3, width=5.4)
add_image(slide, os.path.join(FIG, "vae_examples.png"), left=7.6, top=4.3, width=5.4)

# -------------------- SLIDE 8: SIMSIAM --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, "7. Auto-supervisé : SimSiam (ResNet-18)", "Apprendre des représentations de normales sans labels")
add_bullets(slide, [
    "Backbone ResNet-18 (stem+layer1-4), projecteur MLP 3 couches (512), prédicteur MLP 2 couches (128).",
    "Deux vues augmentées d'une même image normale → aligner p1 avec z2 (cosine), stop-gradient sur z (évite l'effondrement).",
    "Augmentations « douces » (pas de flip/rotation, pas de cutout/bruit fort) : l'orientation compte (cable) et on ne veut pas imiter des défauts.",
    "Deux régimes : scratch vs pré-entraîné ImageNet. 50 époques, batch 32, lr 1e-3 (scratch) / 1e-4 (ImageNet).",
    "Scoring : banque mémoire des embeddings/patchs normaux (layer3) + distance k-NN (k=1,3,5) + score mapmax.",
    "Résultats (meilleur par image : mapmax) :",
    ("Scratch  : carpet 0.872 / screw 0.564 / cable 0.847  (moy. 0.761)", 1),
    ("ImageNet : carpet 0.511 / screw 0.810 / cable 0.909  (moy. 0.743)", 1),
    "Limite : instable selon catégorie (carpet difficile), sensible aux hyperparamètres/au collapse.",
], left=0.6, top=1.3, width=6.8, height=5.5, font_size=14)
add_image(slide, os.path.join(FIG, "simsiam_collapse.png"), left=7.6, top=1.3, width=5.4)
tx = slide.shapes.add_textbox(Inches(7.6), Inches(4.6), Inches(5.4), Inches(2.4))
tf = tx.text_frame
p = tf.paragraphs[0]; p.text = "Surveillance du collapse : std des embeddings (doit rester proche de la référence 1/√dim)."; p.font.size = Pt(11); p.font.color.rgb = MUTED
p = tf.add_paragraph(); p.text = "Scoring au niveau patch (layer3) pour la localisation + k-NN pour le score image."; p.font.size = Pt(11); p.font.color.rgb = MUTED

# -------------------- SLIDE 9: DINO --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, "8. Méthode principale : DINO ViT-S/8 (frozen)", "Features auto-supervisées puissantes + banque mémoire k-NN")
add_bullets(slide, [
    "Modèle : ViT-S/8 pré-entraîné DINO (facebookresearch/dino), gelé (aucun entraînement).",
    "Extraction : tokens de patch du dernier bloc (sans CLS) → features par patch (B, N, D).",
    "Banque mémoire : tous les patchs des images normales d'entraînement (référence du « normal »).",
    "Score patch = distance k-NN (k=1,3,5) au patch normal le plus proche (cosine/L2 via cdist).",
    "Carte d'anomalie : reshape en grille (28×28 pour ViT-S/8 @224) puis upsample bilinéaire à 224×224.",
    "Avantage : pas de backprop d'entraînement, très bonne généralisation des features DINO.",
    "Résultats (k=1) :",
    ("carpet 0.997 img / 0.995 pix / 0.981 AUPRO", 1),
    ("screw  0.943 / 0.992 / 0.964", 1),
    ("cable  0.983 / 0.982 / 0.942  → moyenne 0.974 / 0.990 / 0.962", 1),
    "k=1 légèrement meilleur/équivalent : k plus grand n'apporte pas de gain ici.",
], left=0.6, top=1.3, width=6.8, height=5.5, font_size=14)
add_image(slide, os.path.join(FIG, "dino_examples_carpet.png"), left=7.6, top=1.3, width=5.4)
add_image(slide, os.path.join(FIG, "dino_examples_screw.png"), left=7.6, top=4.4, width=5.4)

# -------------------- SLIDE 10: COMPARAISON --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, "9. Comparaison des résultats", "Tableau principal (moyenne sur carpet/screw/cable)")
add_table(slide,
    ["Modèle", "Img AUROC (moy.)", "Pix AUROC (moy.)", "AUPRO (moy.)", "Remarque"],
    [
        ["Baseline (image moyenne)", "0.420", "0.831", "0.540", "Référence très faible (image)"],
        ["VAE (β=0.01)", "0.626", "0.914", "0.672", "Localise bien, décide mal"],
        ["SimSiam (scratch)", "0.761", "0.921", "—", "Bon sur carpet, faible sur screw"],
        ["SimSiam (ImageNet)", "0.743", "0.949", "—", "Bon sur screw/cable, faible sur carpet"],
        ["ResNet-18 ImageNet (gelé)", "0.916", "0.977", "—", "Fort baseline de features"],
        ["DINO ViT-S/8 (k=1)", "0.974", "0.990", "0.962", "Meilleur globalement"],
    ],
    left=0.6, top=1.5, width=12.0, col_widths=[3.0,1.5,1.5,1.2,4.8])
add_image(slide, os.path.join(FIG, "final_comparison.png"), left=0.8, top=4.2, width=5.2)
tx = slide.shapes.add_textbox(Inches(6.3), Inches(4.3), Inches(6.5), Inches(2.5))
tf = tx.text_frame
p = tf.paragraphs[0]; p.text = "Lecture"; p.font.bold = True; p.font.size = Pt(16); p.font.color.rgb = BRAND
for t in [
    "• DINO domine en image et pixel sur les 3 catégories (surtout carpet 0.997).",
    "• Les features pré-entraînées (ResNet ImageNet, DINO) battent largement VAE/scratch.",
    "• VAE : utile pour la localisation mais reconstruit trop bien certains défauts.",
    "• SimSiam : sensible à la catégorie et au régime (scratch vs ImageNet).",
]:
    pp = tf.add_paragraph(); pp.text = t; pp.font.size = Pt(13); pp.font.color.rgb = DARK

# -------------------- SLIDE 11: ABLATIONS --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, "10. Ablations", "Impact des hyperparamètres clés")
add_bullets(slide, ["VAE — β (poids KL) : β=0.01 meilleur compromis (moy. img 0.626).", 
                    "DINO — k (voisins) : k=1 très légèrement meilleur, k=3/5 quasi identiques.", 
                    "SimSiam — scratch vs ImageNet : dépend de la catégorie (texture vs objet)."], left=0.6, top=1.3, width=12, height=0.8, font_size=14)
add_table(slide,
    ["VAE (img AUROC)", "carpet", "screw", "cable"],
    [["β=0.001","0.603","0.579","0.706"],["β=0.01 (choisi)","0.547","0.631","0.699"],["β=0.1","0.584","0.609","0.701"]],
    left=0.6, top=2.2, width=4.0, col_widths=[1.6,0.8,0.8,0.8])
add_table(slide,
    ["DINO (img AUROC)", "carpet", "screw", "cable"],
    [["k=1 (choisi)","0.997","0.943","0.983"],["k=3","0.998","0.936","0.980"],["k=5","0.998","0.931","0.978"]],
    left=4.9, top=2.2, width=4.0, col_widths=[1.6,0.8,0.8,0.8])
add_table(slide,
    ["SimSiam (img/mapmax)", "carpet", "screw", "cable"],
    [["Scratch","0.872","0.564","0.847"],["ImageNet","0.511","0.810","0.909"]],
    left=9.2, top=2.2, width=3.6, col_widths=[1.6,0.7,0.7,0.6])
tx = slide.shapes.add_textbox(Inches(0.6), Inches(4.5), Inches(12.0), Inches(2.2))
tf = tx.text_frame
p = tf.paragraphs[0]; p.text = "Conclusions ablations"; p.font.bold = True; p.font.size = Pt(15); p.font.color.rgb = BRAND
for t in [
    "• VAE : le β change peu le pixel-AUROC mais influence l'équilibre reconstruction/KL ; β trop petit → KL peu régularisé.",
    "• DINO : la frontière de décision est déjà bien capturée par le 1er voisin ; augmenter k lisse mais n'aide pas.",
    "• SimSiam : le pré-entraînement ImageNet aide les objets (screw/cable) mais nuit à carpet (texture spécifique) ; inverse pour scratch.",
]:
    pp = tf.add_paragraph(); pp.text = t; pp.font.size = Pt(13); pp.font.color.rgb = DARK

# -------------------- SLIDE 12: CALIBRATION / SEUILS --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, "11. T9 — Calibration des scores & choix du seuil", "Passer d'un score continu à une décision fiable")
add_bullets(slide, [
    "But : choisir un seuil τ opérationnel et rendre le score interprétable comme probabilité.",
    "Règles de seuil :",
    ("P95 / P99 sur validation normale : contrôle le taux de fausses alarmes (FPR ≈ 5% / 1%).", 1),
    ("Youden (sur calibration) : maximise TPR-FPR (compromis).", 1),
    "Calibration : Platt scaling (régression logistique sur score de calib) → probabilité p(anomalie).",
    "Métriques : ECE (Expected Calibration Error), Brier score (avant/après Platt).",
    "Observation clé : DINO est performant mais mal calibré brut (ECE ~0.18-0.38) → Platt corrige très bien (ECE ~0.04).",
    "VAE : scores peu séparables et mal calibrés ; Platt améliore l'ECE mais le Brier reste élevé (pouvoir discriminant limité).",
], left=0.6, top=1.3, width=6.6, height=5.5, font_size=14)
add_table(slide,
    ["Modèle", "Cat.", "ECE brut", "ECE Platt", "Brier brut", "Brier Platt"],
    [["DINO","cable","0.192","0.044","0.125","0.059"],
     ["DINO","carpet","0.180","0.037","0.066","0.018"],
     ["DINO","screw","0.380","0.045","0.272","0.087"],
     ["VAE","cable","0.292","0.055","0.295","0.215"],
     ["VAE","carpet","0.531","0.030","0.482","0.181"],
     ["VAE","screw","0.375","0.041","0.333","0.184"]],
    left=7.3, top=1.5, width=5.7, col_widths=[0.9,0.8,0.8,0.9,0.9,1.0])
add_image(slide, os.path.join(FIG, "t9_reliability.png"), left=7.3, top=4.1, width=5.7)

# -------------------- SLIDE 13: XAI --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, "12. Explicabilité (XAI) : heatmaps & cas d'erreur", "Où le modèle regarde-t-il ? Quand se trompe-t-il ?")
add_bullets(slide, [
    "XAI « naturelle » du pipeline : la carte d'anomalie (distance k-NN / erreur de reconstruction) sert d'explication spatiale.",
    "Visualisation : image originale + heatmap superposée + masque ground-truth.",
    "Analyse par cas (DINO, seuil P99) :",
    ("TP (vrai positif) : défaut détecté et localisé sur la zone défectueuse.", 1),
    ("TN (vrai négatif) : image normale, carte faible/ diffuse.", 1),
    ("FP (fausse alarme) : zones normales atypiques activent la carte (variations légitimes).", 1),
    ("FN (défaut manqué) : défaut très subtil / similaire au normal → distance faible.", 1),
    "Exemples DINO (P99) : carpet TP très élevé (TPR≈0.99, FPR≈4.3%) ; screw plus dur (TPR≈0.65 à P99, défauts fins).",
    "Intérêt métier : l'opérateur voit où est le défaut suspect → décision plus interprétable qu'un simple score.",
], left=0.6, top=1.3, width=6.6, height=5.5, font_size=14)
add_image(slide, os.path.join(FIG, "t9_cases_dino_carpet.png"), left=7.4, top=1.3, width=5.6)
add_image(slide, os.path.join(FIG, "t9_cases_dino_screw.png"), left=7.4, top=4.4, width=5.6)

# -------------------- SLIDE 14: ADVERSARIAL --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, "13. T11 — Robustesse adversariale", "Un attaquant peut-il masquer un défaut ?")
add_bullets(slide, [
    "Menace : perturbation petite, imperceptible (budget ε en norme L∞) qui minimise le score d'anomalie → le défaut passe pour normal.",
    "Attaques sur le score différentiable (attack_score = max de la carte) :",
    ("FGSM : 1 pas dans la direction -sign(∇x score), ε = 4/255, 8/255.", 1),
    ("PGD : itératif (10 pas, α=2/255), projection L∞, redémarrage, ε = 2/255, 4/255, 8/255.", 1),
    "Mesures : AUROC image avant/après ; TPR (défauts détectés) ; « défauts masqués » = baisse de TPR sous attaque.",
    "Résultats (moyenne catégories, état propre) :",
    ("DINO : 0.974 → 0.348 (PGD 8/255), TPR 0.913 → 0.124, 86.7% défauts masqués.", 1),
    ("SimSiam-ImageNet : 0.743 → 0.475, 73.8% masqués (déjà fragile au propre).", 1),
    ("VAE : 0.626 → 0.299, 93.9% masqués (et faible au propre).", 1),
    "Conclusion : modèles très vulnérables au PGD, même DINO (pourtant excellent au propre).",
], left=0.6, top=1.3, width=6.8, height=5.5, font_size=13)
add_image(slide, os.path.join(FIG, "t11_attack_curves.png"), left=7.6, top=1.3, width=5.4)
add_image(slide, os.path.join(FIG, "t11_example.png"), left=7.6, top=4.4, width=5.4)

# -------------------- SLIDE 15: DEFENSES --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, "14. T11 — Défenses testées", "Denoising VAE & flou d'entrée (DINO)")
add_bullets(slide, [
    "Défense A — VAE débruiteur : VAE entraîné avec bruit gaussien (σ=0.05) en entrée, cible = image propre (nettoyage).",
    "Défense B — DINO + flou d'entrée : flou gaussien (kernel=5, σ=1.0) avant l'extraction de features (différentiable → l'attaque le « voit »).",
    "Résultats :",
    ("VAE-dén. : AUROC propre 0.569 (baisse vs 0.626) ; sous PGD 8/255 = 0.281 (pas de gain réel).", 1),
    ("DINO+flou : AUROC propre 0.952 (légère baisse vs 0.974) ; sous PGD 8/255 = 0.239 (pire).", 1),
    "Lecture : défenses simples insuffisantes contre un attaquant adaptatif (qui optimise à travers la défense).",
    "Pistes : adversarial training, randomisation plus forte, certified defenses, détection d'inputs adverses, ensembles.",
], left=0.6, top=1.3, width=7.0, height=5.5, font_size=15)
add_table(slide,
    ["Modèle", "Propre (img)", "PGD 4/255", "PGD 8/255", "Masqués (PGD8)"],
    [["DINO","0.974","0.290","0.348","86.7%"],
     ["DINO + flou","0.952","0.285","0.239","88.1%"],
     ["VAE","0.626","0.404","0.299","93.9%"],
     ["VAE débruiteur","0.569","0.385","0.281","86.8%"]],
    left=7.8, top=2.0, width=5.1, col_widths=[1.5,0.8,0.8,0.8,1.2])

# -------------------- SLIDE 16: EDGE --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, "15. T12 — Déploiement edge (compression)", "Compromis performance / taille / latence (DINO)")
add_bullets(slide, [
    "Contrainte : déployer sur matériel limité (mémoire, latence, pas de GPU puissant).",
    "Leviers évalués sur DINO :",
    ("Quantification INT8 dynamique (poids linéaires) : modèle 86.7MB → 23.1MB.", 1),
    ("Sous-échantillonnage de la banque mémoire (100% → 25% → 10%) : gros gain latence k-NN.", 1),
    ("Architecture plus petite : ViT-S/16 (patchs plus gros, grille 14×14) au lieu de S/8.", 1),
    ("Pruning (30/50%) : peu d'effet observé (structure/implémentation) sur la taille réelle/latence ici.", 1),
    "Mesures : AUROC image/pixel, taille modèle+banque (MB), latence (CPU, ms/image : ViT + kNN).",
], left=0.6, top=1.3, width=6.7, height=2.6, font_size=13)
add_table(slide,
    ["Variante", "Img AUROC", "Taille (MB)", "Latence (ms)", "Taille ×", "Latence ×"],
    [["FP32 (réf.)","0.974","351.7","3208","1.0","1.0"],
     ["INT8 dynamique","0.972","288.0","3085","0.82","0.96"],
     ["Banque 25%","0.960","153.0","1206","0.44","0.38"],
     ["Banque 10%","0.949","113.2","851","0.32","0.27"],
     ["ViT-S/16","0.945","152.9","300","0.44","0.09"],
     ["S/16 + INT8 + banque 25%","0.892","39.6","129","0.11","0.04"],
     ["Pruning 50%","0.978","351.7","2997","1.0","0.93"]],
    left=0.6, top=4.0, width=8.2, col_widths=[2.4,0.8,0.9,1.0,0.8,0.8])
add_image(slide, os.path.join(FIG, "t12_tradeoff.png"), left=9.0, top=1.5, width=4.0)

# -------------------- SLIDE 17: SYNTHESE --------------------
add_body_slide(
    "16. Synthèse, limites & pistes",
    [
        "Ce qui marche le mieux : DINO ViT-S/8 + k-NN sur banque mémoire de patchs normaux.",
        ("AUROC image 0.974 / pixel 0.990 / AUPRO 0.962 en moyenne ; quasi parfait sur carpet.", 1),
        "Leçons principales :",
        ("Les features pré-entraînées (self-supervised) >> VAE reconstr. pour ce problème.", 1),
        ("Le seuil est un choix métier : P99 = peu de fausses alarmes, mais peut rater des défauts (screw).", 1),
        ("Un bon AUROC ne veut pas dire score calibré → Platt scaling nécessaire pour des probabilités.", 1),
        ("Les détecteurs sont vulnérables aux attaques adversariales (PGD masque la majorité des défauts).", 1),
        ("Le déploiement edge impose un compromis : S/16+INT8+banque25% = ×25 plus léger/rapide mais -0.082 AUROC.", 1),
        "Limites : 3 catégories seulement, pas de test sur toutes les 15 MVTec ; attaques white-box ; pruning peu effectif tel qu'implémenté ; latence mesurée CPU.",
        "Pistes : PatchCore/Padim/EfficientAD, calibration par catégorie, adversarial training, quantification ONNX/ TensorRT, évaluation sur plus de catégories et conditions réelles.",
    ],
    subtitle="Bilan du projet"
)

# -------------------- SLIDE 18: REPRO --------------------
add_body_slide(
    "17. Reproductibilité & exécution",
    [
        "Prérequis : Google Colab (GPU T4 recommandé) + Google Drive contenant les archives MVTec.",
        "Données : archives .tar.xz placées dans MyDrive/anomaly_mvtec/data/ (carpet, screw, cable).",
        "Installation / setup :",
        ("Ouvrir notebooks/00_setup (monte Drive, clone le repo, pip install -r requirements.txt).", 1),
        ("prepare_data() extrait les archives vers /content/mvtec et crée les dossiers checkpoints.", 1),
        "Ordre d'exécution des notebooks :",
        ("01_data.ipynb — exploration du dataset (splits, visualisation).", 1),
        ("02_eval_sanity.ipynb — validation du pipeline (oracle/aléatoire/baseline).", 1),
        ("02b_vae.ipynb — entraînement VAE + ablation β.", 1),
        ("03_simsiam.ipynb — SimSiam scratch/ImageNet + scoring k-NN.", 1),
        ("04_dino.ipynb — DINO ViT-S/8 + banque mémoire + ablation k.", 1),
        ("05_calib_xai.ipynb — seuils, calibration Platt, heatmaps succès/échecs.", 1),
        ("06_adversarial.ipynb — FGSM/PGD + défenses (VAE débruiteur, DINO+flou).", 1),
        ("07_edge.ipynb — quantification, pruning, réduction banque, ViT-S/16.", 1),
        ("08_results.ipynb — agrégation des résultats finaux (tableaux/figures).", 1),
        "Sorties : results/*.csv, results/figures/*.png, checkpoints sur Drive (persistants).",
        "Code clé : src/config.py (chemins/seed), src/data.py (splits), src/scoring.py, src/metrics.py, src/models/*.",
    ],
    subtitle="Comment relancer le projet de bout en bout"
)

# -------------------- SLIDE 19: ANNEXES --------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, "Annexe — Détails techniques utiles")
add_bullets(slide, [
    "Métriques :",
    ("Image AUROC = roc_auc_score(labels, scores_image).", 1),
    ("Pixel AUROC = roc_auc_score(masques.flatten(), cartes.flatten()).", 1),
    ("AUPRO = aire sous courbe PRO vs FPR, limitée à FPR ≤ 0.3 (normalisée).", 1),
    ("ECE = somme_b (|acc(b)-conf(b)| * n_b/N) avec 5 bins ; Brier = mean((p-y)^2).", 1),
    "Implémentation :",
    ("DinoDetector : torch.hub facebookresearch/dino:main, get_intermediate_layers(n=1) pour les patch tokens.", 1),
    ("k-NN calculé par blocs (chunk=1024) pour éviter la saturation mémoire GPU.", 1),
    ("SimSiam : loss = 0.5*D(p1,z2)+0.5*D(p2,z1), D = -cosine_similarity(p, z.detach()).", 1),
    ("VAE : MSE somme/image + β*KL ; carte = MSE par pixel moyenne sur canaux.", 1),
    "Hyperparamètres principaux :",
    ("VAE: z=128, β=0.01, 150 epochs, Adam 1e-3, bs=32, img 128.", 1),
    ("SimSiam: dim=512, pred_hidden=128, 50 epochs, bs=32, lr 1e-3/1e-4, img 128.", 1),
    ("DINO: ViT-S/8, img 224, grille 28×28, k=1, banque = tous patchs normaux.", 1),
    "Fichiers de résultats clés : final_main_table.csv, final_ablation_*.csv, final_t9_thresholds.csv, final_t11_summary.csv, final_t12_summary.csv.",
], left=0.6, top=1.3, width=12.0, height=5.6, font_size=14)

# save
prs.save(OUT)
print("saved:", OUT)
print("slides:", len(prs.slides))
