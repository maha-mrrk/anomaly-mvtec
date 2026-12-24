# -*- coding: utf-8 -*-
from fpdf import FPDF
import os

OUT = r"C:\Users\HP\anomaly-mvtec\report\article_ieee_anomalies_mvtec.pdf"

class IEEEPaper(FPDF):
    def __init__(self):
        super().__init__(orientation='P', unit='mm', format='A4')
        self.set_margins(16, 18, 16)
        self.set_auto_page_break(False)
        self.col_w = 84
        self.gap = 10
        self.left_x = 16
        self.right_x = 16 + 84 + 10
        self.col = 0
        self.y_start = 18
        self.y_bottom = 277
        self.cur_y = 18
        font_dir = r"C:\Windows\Fonts"
        self.add_font('TNR', '', os.path.join(font_dir, 'times.ttf'))
        self.add_font('TNR', 'B', os.path.join(font_dir, 'timesbd.ttf'))
        self.add_font('TNR', 'I', os.path.join(font_dir, 'timesi.ttf'))
        self.add_font('TNR', 'BI', os.path.join(font_dir, 'timesbi.ttf'))
        self.body_font = 'TNR'
        self.add_page()

    def set_col(self, col, y=None):
        self.col = col
        x = self.left_x if col == 0 else self.right_x
        if y is None:
            y = self.cur_y
        self.set_xy(x, y)
        self.cur_y = y

    def new_col_or_page(self):
        if self.col == 0:
            self.set_col(1, self.y_start)
        else:
            self.add_page()
            # After first page, use normal top margin
            self.y_start = 18
            self.set_col(0, self.y_start)

    def ensure_space(self, h):
        if self.cur_y + h > self.y_bottom:
            self.new_col_or_page()
            return True
        return False

    def _justify_line(self, line, x, y, w, lh, size, style):
        self.set_font(self.body_font, style, size)
        words = line.split()
        if len(words) == 1:
            self.set_xy(x, y); self.cell(w, lh, line, align='L'); return
        total_words_w = sum(self.get_string_width(wd) for wd in words)
        gap = (w - total_words_w) / (len(words) - 1)
        if gap > 6:
            self.set_xy(x, y); self.cell(w, lh, line, align='L'); return
        cx = x
        for wd in words:
            self.set_xy(cx, y)
            self.cell(self.get_string_width(wd), lh, wd, align='L')
            cx += self.get_string_width(wd) + gap

    def write_para(self, text, size=9, style='', align='J', indent=3, lh=4.0, space_after=1.5):
        self.set_font(self.body_font, style, size)
        x0 = self.left_x if self.col == 0 else self.right_x
        words = text.replace('\n', ' ').split()
        if not words:
            self.cur_y += space_after; return
        line = ''; first_line = True
        for word in words:
            test = (line + ' ' + word).strip()
            self.set_font(self.body_font, style, size)
            cur_w = (self.col_w - indent) if first_line else self.col_w
            if self.get_string_width(test) <= cur_w:
                line = test
            else:
                if self.cur_y + lh > self.y_bottom:
                    self.new_col_or_page(); x0 = self.left_x if self.col == 0 else self.right_x; first_line = False
                cur_w = (self.col_w - indent) if first_line else self.col_w
                cur_x = x0 + (indent if first_line else 0)
                if align == 'J' and len(line.split()) > 1:
                    self._justify_line(line, cur_x, self.cur_y, cur_w, lh, size, style)
                else:
                    self.set_xy(cur_x, self.cur_y); self.set_font(self.body_font, style, size); self.cell(cur_w, lh, line, align='L')
                self.cur_y += lh
                line = word; first_line = False
                x0 = self.left_x if self.col == 0 else self.right_x
        if line:
            if self.cur_y + lh > self.y_bottom:
                self.new_col_or_page(); x0 = self.left_x if self.col == 0 else self.right_x; first_line = False
            cur_w = (self.col_w - indent) if first_line else self.col_w
            cur_x = x0 + (indent if first_line else 0)
            self.set_xy(cur_x, self.cur_y); self.set_font(self.body_font, style, size); self.cell(cur_w, lh, line, align='L')
            self.cur_y += lh
        self.cur_y += space_after

    def section_heading(self, title, num=None):
        self.ensure_space(10); self.cur_y += 1.5
        self.set_font(self.body_font, 'B', 10)
        x = self.left_x if self.col == 0 else self.right_x
        self.set_xy(x, self.cur_y)
        label = f"{num}. {title.upper()}" if num else title.upper()
        self.cell(self.col_w, 5, label, align='C')
        self.cur_y += 7

    def sub_heading(self, title):
        self.ensure_space(8)
        self.set_font(self.body_font, 'I', 9)
        x = self.left_x if self.col == 0 else self.right_x
        self.set_xy(x, self.cur_y); self.cell(self.col_w, 5, title, align='L'); self.cur_y += 6

    def add_table(self, headers, rows, col_widths, caption=None, size=7.2, lh=3.6):
        h = (len(rows) + 2) * lh + 10
        if self.cur_y + h > self.y_bottom and h < (self.y_bottom - self.y_start):
            self.new_col_or_page()
        x0 = self.left_x if self.col == 0 else self.right_x
        if caption:
            self.set_font(self.body_font, 'I', 7.5)
            if self.cur_y + 8 > self.y_bottom:
                self.new_col_or_page(); x0 = self.left_x if self.col == 0 else self.right_x
            self.set_xy(x0, self.cur_y); self.multi_cell(self.col_w, 3.5, caption, align='C'); self.cur_y = self.get_y() + 1
        if self.cur_y + lh > self.y_bottom:
            self.new_col_or_page(); x0 = self.left_x if self.col == 0 else self.right_x
        self.set_font(self.body_font, 'B', size)
        cx = x0
        for i, htxt in enumerate(headers):
            self.set_xy(cx, self.cur_y); self.cell(col_widths[i], lh, htxt, border='TB', align='C'); cx += col_widths[i]
        self.cur_y += lh
        self.set_font(self.body_font, '', size)
        for row in rows:
            if self.cur_y + lh > self.y_bottom:
                self.new_col_or_page(); x0 = self.left_x if self.col == 0 else self.right_x
                self.set_font(self.body_font, 'B', size); cx = x0
                for i, htxt in enumerate(headers):
                    self.set_xy(cx, self.cur_y); self.cell(col_widths[i], lh, htxt, border='TB', align='C'); cx += col_widths[i]
                self.cur_y += lh; self.set_font(self.body_font, '', size)
            cx = x0
            for i, cell in enumerate(row):
                self.set_xy(cx, self.cur_y); self.cell(col_widths[i], lh, str(cell), border=0, align=('L' if i == 0 else 'C')); cx += col_widths[i]
            self.cur_y += lh
        self.set_xy(x0, self.cur_y); self.cell(sum(col_widths), 0, '', border='T'); self.cur_y += 2.5

    def add_ref(self, num, text):
        size=7.5; lh=3.4; prefix=f'[{num}] '
        self.set_font(self.body_font, '', size)
        x0 = self.left_x if self.col == 0 else self.right_x
        indent=6; words=text.split(); line=prefix; first=True
        for word in words:
            test=(line+' '+word).strip(); cur_w=self.col_w if first else (self.col_w-indent)
            if self.get_string_width(test) <= cur_w: line=test
            else:
                if self.cur_y+lh>self.y_bottom: self.new_col_or_page(); x0=self.left_x if self.col==0 else self.right_x
                cx=x0 if first else (x0+indent); self.set_xy(cx,self.cur_y); self.set_font(self.body_font,'',size); self.cell(cur_w,lh,line,align='L')
                self.cur_y+=lh; line=word; first=False
        if line:
            if self.cur_y+lh>self.y_bottom: self.new_col_or_page(); x0=self.left_x if self.col==0 else self.right_x
            cx=x0 if first else (x0+indent); self.set_xy(cx,self.cur_y); self.set_font(self.body_font,'',size); self.cell(self.col_w if first else (self.col_w-indent),lh,line,align='L')
            self.cur_y+=lh
        self.cur_y+=0.5

def build():
    pdf = IEEEPaper()

    # ---------- TITLE BLOCK ----------
    pdf.set_font('TNR', 'B', 16)
    pdf.set_xy(16, 18)
    pdf.multi_cell(178, 7, "Détection d'anomalies industrielles sur MVTec AD :\ncomparaison de VAE, SimSiam et DINO", align='C')
    y = pdf.get_y() + 2
    pdf.set_font('TNR', '', 10)
    pdf.set_xy(16, y)
    pdf.cell(178, 5, "Projet anomaly-mvtec  |  Décembre 2026", align='C')
    y = pdf.get_y() + 8

    pdf.set_font('TNR', 'B', 8)
    pdf.set_xy(16, y)
    pdf.cell(12, 3.8, "Résumé - ", align='L')
    pdf.set_font('TNR', 'I', 8)
    abs_text = ("Ce travail présente une étude comparative de méthodes d'apprentissage profond pour la détection d'anomalies visuelles industrielles sur le jeu de données MVTec AD (catégories carpet, screw, cable). Nous évaluons une ligne de base statistique, un autoencodeur variationnel (VAE), SimSiam (appris à partir de zéro et initialisé sur ImageNet), un ResNet-18 gelé pré-entraîné et un extracteur DINO ViT-S/8 avec banque mémoire de patchs. DINO obtient les meilleures performances (AUROC image 0,974, AUROC pixel 0,990, AUPRO 0,962 en moyenne), surpassant nettement le VAE (0,626 / 0,914). Nous analysons aussi la robustesse adversariale (FGSM, PGD) et les compromis de déploiement embarqué (quantification INT8, réduction de banque, pruning), montrant qu'une configuration compacte (ViT-S/16 + INT8 + banque 25 %) réduit la latence d'un facteur 25 pour une baisse d'AUROC image de 0,082.")
    pdf.set_xy(28, y)
    pdf.multi_cell(166, 3.8, abs_text, align='J')
    y = pdf.get_y() + 1.5
    pdf.set_font('TNR', 'BI', 8)
    pdf.set_xy(16, y); pdf.cell(16, 3.8, "Mots-clés - ", align='L')
    pdf.set_font('TNR', 'I', 8)
    pdf.set_xy(32, y)
    pdf.multi_cell(162, 3.8, "détection d'anomalies, MVTec AD, VAE, SimSiam, DINO, vision industrielle, robustesse adversariale, quantification.", align='L')
    y_body_start = pdf.get_y() + 4
    pdf.set_draw_color(0,0,0)
    pdf.line(16, y_body_start-2, 194, y_body_start-2)

    pdf.y_start = y_body_start; pdf.cur_y = y_body_start; pdf.col = 0; pdf.set_xy(pdf.left_x, pdf.cur_y)

    # I
    pdf.section_heading('Introduction', 'I')
    pdf.write_para("L'inspection visuelle automatique est un enjeu majeur de l'industrie manufacturière : un défaut non détecté peut entraîner des coûts de rappel, des risques de sécurité et une atteinte à l'image de marque, tandis qu'une fausse alarme provoque des rebuts inutiles et des arrêts de ligne. Dans les chaînes de production modernes, la variabilité des défauts et la rareté des exemples anormaux rendent l'approche supervisée classique difficile à généraliser.")
    pdf.write_para("La détection d'anomalies vise à apprendre un modèle du comportement normal et à signaler tout écart, sans nécessiter d'exemples exhaustifs de défauts. Cette formulation est particulièrement adaptée aux environnements industriels où les images nominales sont abondantes mais les défauts sont rares, divers et coûteux à étiqueter.")
    pdf.write_para("Dans ce contexte, nous comparons plusieurs familles d'approches sur MVTec AD [1], une référence du domaine : une baseline statistique, un modèle génératif (VAE), des méthodes auto-supervisées de représentation (SimSiam) et un extracteur fondationnel auto-supervisé (DINO). L'étude couvre trois axes : (i) performance de détection image et pixel, (ii) robustesse face aux attaques adversariales, (iii) compromis précision / latence / mémoire pour un déploiement embarqué. L'objectif n'est pas seulement de maximiser l'AUROC, mais d'évaluer la viabilité pratique d'un système d'inspection : calibration des seuils, coût mémoire, latence d'inférence et comportement sous perturbations adversariales.")
    pdf.write_para("Nos contributions sont les suivantes : (1) un banc d'essai unifié comparant cinq familles de méthodes sur trois catégories MVTec AD aux granularités image et pixel ; (2) une évaluation de la robustesse adversariale (FGSM/PGD) et de défenses simples ; (3) une analyse de compromis edge orientée déploiement (quantification, réduction de banque, pruning, changement de backbone).")

    # II
    pdf.section_heading('Travaux connexes', 'II')
    pdf.write_para("Les approches de détection d'anomalies industrielles se regroupent en trois grandes familles. Les méthodes par reconstruction (autoencodeurs, VAE [2]) supposent qu'un modèle entraîné sur le normal reconstruit mal les zones anormales ; l'erreur de reconstruction sert alors de score. Elles sont simples à déployer mais peuvent sur-reconstruire certains défauts, surtout lorsqu'ils sont petits ou de faible contraste.")
    pdf.write_para("Les méthodes par représentation apprennent des embeddings discriminants. SimSiam [3] utilise une architecture siamoise sans paires négatives, ce qui simplifie l'entraînement auto-supervisé. DINO [4] apprend des features de Vision Transformer (ViT) auto-supervisées riches en information spatiale et sémantique. Les représentations pré-entraînées sur ImageNet constituent aussi une base forte pour le transfert vers l'inspection industrielle.")
    pdf.write_para("Les méthodes à banque mémoire, telles que PatchCore [5] et PaDiM [6], comparent les patchs de test à une distribution ou une banque de patchs nominaux et obtiennent d'excellents résultats sur MVTec AD. Notre pipeline DINO s'inscrit dans cette famille. Enfin, la robustesse adversariale face aux attaques de type FGSM [8] et PGD [7] ainsi que la compression (quantification, pruning) sont des préoccupations croissantes pour l'inspection en bord de ligne, où les ressources matérielles et la sûreté du système sont contraintes.")

    # III
    pdf.section_heading('Méthodologie', 'III')
    pdf.sub_heading('A. Données et protocole')
    pdf.write_para("Nous utilisons MVTec AD [1] avec trois catégories représentatives : carpet (texture), screw (objet petit), cable (objet structuré). Ces catégories couvrent des profils de défauts variés (irrégularités de texture, petits défauts locaux, anomalies structurelles). L'entraînement n'utilise que les images nominales (train/good), conformément au cadre non supervisé. L'évaluation se fait sur le jeu de test, qui contient des images nominales et défectueuses avec masques au pixel.")
    pdf.write_para("Les images sont redimensionnées à 128x128 pour le VAE et 224x224 pour les modèles basés sur ResNet/DINO, puis normalisées. Les scores d'anomalie sont agrégés au niveau image (max ou moyenne selon la méthode) et au niveau pixel (carte de chaleur). La graine est fixée à 42 pour la reproductibilité. Les expériences ont été menées sous PyTorch, avec accélération GPU Colab lorsque disponible.")

    pdf.sub_heading('B. Modèles évalués')
    pdf.write_para("Baseline. Score image = écart à la moyenne des pixels nominaux ; carte pixel = différence absolue locale. Cette baseline vérifie la difficulté réelle de la tâche et sert de plancher.")
    pdf.write_para("VAE convolutionnel. Encodeur-décodeur entraîné sur les images normales avec perte de reconstruction (MSE) et divergence KL pondérée (beta = 0,01). Le score image est l'erreur de reconstruction globale ; la carte pixel provient de l'erreur spatiale reconstruite. L'ablation sur beta n'a pas montré d'effet net clair, ce qui suggère que le facteur limitant est surtout la capacité du modèle et la nature des défauts.")
    pdf.write_para("SimSiam. Réseau siamois ResNet entraîné avec perte de similarité cosinus (stop-gradient) en deux variantes : apprentissage from scratch et initialisation ImageNet. Le score d'anomalie dérive de la distance dans l'espace latent. Cette comparaison permet d'isoler l'effet du pré-entraînement.")
    pdf.write_para("ResNet-18 ImageNet gelé. Extracteur de features pré-entraîné, sans ajustement, utilisé comme référence de transfert. Il permet de mesurer le gain apporté par un entraînement spécifique à la tâche.")
    pdf.write_para("DINO ViT-S/8. Features de patchs extraites d'un ViT-S/8 pré-entraîné par DINO. Une banque mémoire des patchs nominaux est construite ; le score pixel est la distance au plus proche voisin (k=1) dans la banque, le score image est l'agrégation du score maximal. Cette approche suit l'esprit de PatchCore [5] mais utilise des features DINO sans réseau de projection spécifique à la tâche.")

    pdf.sub_heading('C. Métriques')
    pdf.write_para("Nous rapportons l'AUROC image (détection au niveau image), l'AUROC pixel (localisation) et l'AUPRO (Per-Region Overlap moyen par région de défaut, calculé jusqu'à un FPR pixel de 0,3), métrique plus adaptée aux petites régions. Pour la robustesse, nous mesurons aussi le TPR (taux de défauts détectés) au seuil calibré et le taux de défauts masqués sous attaque. Pour le déploiement, nous reportons la taille du modèle, la taille de la banque, la latence totale et la latence par composante (encodeur / k-NN).")

    pdf.sub_heading('D. Détails d\'implémentation')
    pdf.write_para("Le VAE est entraîné uniquement sur les images normales avec une optimisation Adam et un suivi de la perte de validation pour sélectionner le meilleur point de contrôle. Pour SimSiam, deux régimes sont comparés : entraînement from scratch sur la catégorie cible et initialisation ImageNet, afin d'évaluer l'apport du pré-entraînement. Pour DINO, le backbone ViT-S/8 est gelé ; les features de patchs sont extraites sans fine-tuning, puis indexées dans une banque mémoire. La recherche du plus proche voisin est réalisée en distance dans l'espace des features.")
    pdf.write_para("Les attaques adversariales sont appliquées sur les images de test avec un budget de perturbation Linf borné. FGSM est une attaque à un pas, tandis que PGD est itérative et plus forte. Les défenses évaluées sont volontairement simples (flou gaussien en prétraitement pour DINO, débruiteur pour VAE) afin de mesurer un niveau de robustesse de base. Pour l'edge, nous comparons la quantification dynamique INT8, la réduction de la banque mémoire, le pruning structuré et le remplacement du backbone par ViT-S/16.")

    # IV
    pdf.section_heading('Résultats expérimentaux', 'IV')
    pdf.sub_heading('A. Performance de détection')
    pdf.write_para("Le tableau I synthétise les résultats moyens sur les trois catégories. DINO domine largement avec une AUROC image de 0,974, une AUROC pixel de 0,990 et une AUPRO de 0,962. Le ResNet-18 ImageNet gelé constitue une base de transfert solide (0,916 image), confirmant l'intérêt des features pré-entraînées. SimSiam atteint 0,761 (scratch) et 0,743 (ImageNet) en image, avec une meilleure localisation pixel (0,949 pour la variante ImageNet) qu'en classification image, ce qui suggère des features localement utiles mais un score image mal calibré.")

    pdf.add_table(
        headers=["Modèle", "Img", "Pix", "PRO"],
        rows=[
            ["Baseline (moy.)", "0,420", "0,831", "0,540"],
            ["VAE (beta=0,01)", "0,626", "0,914", "0,672"],
            ["SimSiam scratch", "0,761", "0,921", "-"],
            ["SimSiam ImageNet", "0,743", "0,949", "-"],
            ["ResNet-18 gelé", "0,916", "0,977", "-"],
            ["DINO ViT-S/8 (k=1)", "0,974", "0,990", "0,962"],
        ],
        col_widths=[40, 14, 14, 16],
        caption="Tableau I. Moyenne sur carpet, screw, cable (AUROC image/pixel, AUPRO)."
    )

    pdf.write_para("Le VAE améliore nettement la baseline en localisation (0,914 vs 0,831) mais reste limité en détection image (0,626). Son échec est surtout marqué sur screw (0,631 en image mais difficulté sur les défauts fins), où les filets et petits défauts locaux sont difficiles à reconstruire de manière discriminante. La baseline obtient une AUROC image de 0,420, proche ou inférieure au hasard sur certaines catégories, ce qui valide la non-trivialité du benchmark.")

    pdf.add_table(
        headers=["Modèle", "carpet", "screw", "cable", "moy."],
        rows=[
            ["Baseline", "0,395", "0,230", "0,635", "0,420"],
            ["VAE (beta=0,01)", "0,547", "0,631", "0,699", "0,626"],
            ["SimSiam scratch", "0,872", "0,564", "0,847", "0,761"],
            ["SimSiam IN", "0,511", "0,810", "0,909", "0,743"],
            ["ResNet-18 gelé", "0,920", "0,898", "0,930", "0,916"],
            ["DINO ViT-S/8", "0,997", "0,943", "0,983", "0,974"],
        ],
        col_widths=[30, 13, 13, 13, 13],
        caption="Tableau II. AUROC image par catégorie."
    )

    pdf.write_para("L'analyse par catégorie montre que DINO est presque saturé sur carpet (0,997) et cable (0,983), mais reste plus faible sur screw (0,943), catégorie où les défauts sont petits et locaux. SimSiam scratch apprend bien les textures de carpet (0,872) mais échoue sur screw (0,564), tandis que l'initialisation ImageNet inverse cette tendance (0,810 sur screw, 0,511 sur carpet), ce qui illustre le biais induit par le pré-entraînement. Le ResNet-18 gelé offre la performance la plus homogène entre catégories.")
    pdf.write_para("Le diagnostic de l'échec SimSiam est instructif : la distance de score des images défectueuses est plus faible que celle des normales, ce qui inverse le signal attendu. Ce comportement est cohérent avec un effondrement dimensionnel partiel de l'espace de représentation, où le modèle ne conserve pas suffisamment d'information discriminante pour séparer normal et anomalie.")

    pdf.sub_heading('B. Robustesse adversariale')
    pdf.write_para("Nous évaluons la robustesse sous attaques de norme Linf : FGSM [8] (eps = 4/255, 8/255) et PGD [7] (eps = 2/255, 4/255, 8/255). Le tableau III montre que DINO, bien que le plus performant en nominal, est vulnérable au PGD : l'AUROC image chute de 0,974 à 0,290 (eps=4/255) et le taux de défauts masqués atteint 84,8 %. À eps=8/255, l'AUROC remonte à 0,348 (avec 86,7 % de défauts masqués), ce qui traduit une non-monotonie possible liée à une optimisation incomplète ; les valeurs PGD doivent donc être lues comme des bornes inférieures de robustesse. FGSM produit une augmentation apparente de l'AUROC de DINO, hypothèse qui pourrait être liée au bruit haute fréquence, mais non vérifiée ici (absence de témoin bruit aléatoire).")

    pdf.add_table(
        headers=["Modèle", "Propre", "PGD2", "PGD4", "Masq."],
        rows=[
            ["DINO", "0,974", "0,459", "0,290", "84,8%"],
            ["DINO+flou", "0,952", "0,475", "0,285", "83,5%"],
            ["SimSiam-IN", "0,743", "0,144", "0,242", "94,2%"],
            ["VAE", "0,626", "0,499", "0,404", "73,2%"],
            ["VAE-débruit.", "0,569", "0,469", "0,385", "64,0%"],
        ],
        col_widths=[28, 14, 14, 14, 14],
        caption="Tableau III. AUROC image sous PGD et défauts masqués (PGD 4/255)."
    )

    pdf.write_para("Les défenses simples testées (flou gaussien en entrée pour DINO, débruiteur pour VAE) n'apportent pas de gain significatif sous PGD. Le VAE est moins sensible en valeur relative mais part d'une performance nominale trop faible pour un usage industriel. Ces résultats soulignent la nécessité de défenses adversariales dédiées (entraînement adversarial, détection d'entrée suspecte, randomisation) avant tout déploiement en environnement exposé.")

    pdf.sub_heading('C. Compromis déploiement embarqué')
    pdf.write_para("Le tableau IV présente les compromis mesurés sur DINO. La référence FP32 (ViT-S/8 + banque complète) requiert 352 Mo et 3,2 s par image (dont environ 2,5 s pour la recherche k-NN). La quantification INT8 dynamique réduit le modèle de 87 Mo à 23 Mo avec une perte négligeable (-0,002 AUROC). La réduction de la banque est le levier principal sur la latence : 25 % de la banque conserve 0,960 d'AUROC image pour 1,2 s.")

    pdf.add_table(
        headers=["Variante", "AUROC", "Mo", "ms"],
        rows=[
            ["FP32 (réf.)", "0,974", "352", "3208"],
            ["INT8 dynamique", "0,972", "288", "3085"],
            ["Banque 25 %", "0,960", "153", "1206"],
            ["Banque 10 %", "0,949", "113", "851"],
            ["ViT-S/16", "0,945", "153", "300"],
            ["S/16+INT8+25%", "0,892", "40", "129"],
            ["Pruning L1 30 %", "0,977", "352", "3021"],
        ],
        col_widths=[36, 16, 14, 18],
        caption="Tableau IV. Compromis précision / taille / latence (DINO)."
    )

    pdf.write_para("La configuration la plus compacte (ViT-S/16 + INT8 + banque 25 %) atteint 40 Mo et 129 ms, soit x25 en latence, au prix d'une baisse d'AUROC image de 0,082 (0,892). Le pruning non structuré (L1) 30/50 % ne réduit pas la taille sérialisée ni significativement la latence dans notre implémentation, ce qui est cohérent avec l'absence de bénéfice matériel sans format sparse dédié ; la performance reste toutefois préservée.")

    pdf.write_para("Ces mesures montrent que le goulot d'étranglement principal est la recherche k-NN dans la banque de patchs. La réduction de banque apporte un gain net (x2,7 de latence totale avec 25 % de banque), mais le changement de backbone vers ViT-S/16 réduit encore davantage la latence (x11 environ par rapport à la référence sur la configuration mesurée). Les leviers les plus efficaces sont donc la combinaison banque réduite + backbone plus compact, complétée par l'INT8. Une piste complémentaire serait l'approximation du k-NN (FAISS, product quantization) ou la coreset selection comme dans PatchCore [5].")

    pdf.sub_heading('D. Calibration et explicabilité')
    pdf.write_para("Au-delà de l'AUROC, un système industriel doit fixer un seuil de décision. Nous avons calibré les scores de DINO par mise à l'échelle de Platt [9] et mesuré l'Expected Calibration Error (ECE) [10]. La calibration améliore nettement la fiabilité des probabilités : l'ECE passe de 0,180 à 0,037 sur carpet, de 0,380 à 0,045 sur screw et de 0,192 à 0,044 sur cable. En revanche, l'AUROC n'est pas modifiée, ce qui confirme que la calibration agit sur la fiabilité des scores, pas sur la séparabilité.")
    pdf.write_para("Le choix du seuil reste un compromis métier. Sur screw, un seuil P95 (objectif faible taux de fausses alarmes) donne TPR=0,89 et FPR=0,05, tandis que P99 donne TPR=0,55 et FPR=0,00. Les cartes d'anomalie (heatmaps) complètent cette analyse : DINO produit des cartes plus nettes et mieux localisées, cohérentes avec son AUPRO élevé (0,962), alors que le VAE présente un recouvrement normal/anormal important.")

    # V
    pdf.section_heading('Discussion', 'V')
    pdf.write_para("Les résultats confirment la supériorité des features auto-supervisées de type DINO pour l'inspection industrielle, en accord avec la littérature récente. Trois enseignements principaux se dégagent. D'abord, la qualité des représentations pré-entraînées prime : ResNet-18 gelé surpasse déjà SimSiam entraîné sur le domaine. Ensuite, la localisation pixel est souvent plus facile que la décision image (VAE, SimSiam), ce qui impose un soin particulier sur l'agrégation du score image. Enfin, la performance nominale ne garantit pas la robustesse : DINO s'effondre sous PGD, ce qui représente un risque si le système est exposé à des entrées manipulées.")
    pdf.write_para("D'un point de vue industriel, le choix du modèle dépend du contexte. Pour une inspection hors ligne à haute précision, DINO ViT-S/8 FP32 est préférable. Pour une contrainte temps réel, la variante ViT-S/16 + INT8 + banque réduite offre un bon compromis. Pour un scénario où la mémoire est critique, la quantification INT8 du backbone est un gain immédiat avec perte quasi nulle.")
    pdf.write_para("Limites. L'étude porte sur trois catégories ; une validation sur les 15 catégories de MVTec AD renforcerait les conclusions. Les résultats proviennent d'une seule exécution (graine fixée), avec un effectif normal limité sur carpet (28 images de test normales), des résolutions différentes selon les modèles (128x128 pour VAE, 224x224 pour les autres) et un protocole de test contenant environ 75 % d'images défectueuses, ce qui diffère d'un flux de production réel. Les mesures de latence sont réalisées en environnement CPU/Colab et doivent être confirmées sur cible embarquée réelle (Jetson, NPU, etc.). Les défenses adversariales évaluées sont élémentaires ; des défenses certifiées, l'entraînement adversarial ou la détection d'entrées adversariales restent à explorer. Enfin, la dérive de domaine (changement d'éclairage, caméra, lot matière) n'a pas été évaluée.")

    pdf.write_para("Sur le plan méthodologique, cette étude montre aussi l'intérêt d'un protocole d'évaluation multi-critères. Un seul score AUROC image peut masquer des défauts importants : mauvaise localisation, seuil instable, latence excessive ou vulnérabilité adversariale. Pour un usage industriel, la fiche de décision doit inclure au minimum l'AUROC image/pixel, l'AUPRO, le TPR au seuil opérationnel, la latence, l'empreinte mémoire et un test de robustesse.")

    # VI
    pdf.section_heading('Conclusion', 'VI')
    pdf.write_para("Nous avons comparé cinq familles de méthodes de détection d'anomalies sur MVTec AD (carpet, screw, cable). DINO ViT-S/8 avec banque mémoire offre le meilleur compromis précision/localisation (0,974 AUROC image, 0,990 pixel, 0,962 AUPRO), devant ResNet-18 gelé (0,916) et le VAE (0,626). L'analyse adversariale révèle cependant une forte vulnérabilité au PGD (AUROC 0,290 à eps=4/255, 84,8 % de défauts masqués), non résolue par des défenses simples.")
    pdf.write_para("L'étude de déploiement montre qu'une réduction combinée (backbone plus petit, INT8, banque 25 %) permet de diviser la latence par 25 (3,2 s -> 129 ms) avec une dégradation maîtrisée (AUROC 0,892). Les travaux futurs porteront sur l'extension aux 15 catégories, l'entraînement adversarial, la calibration robuste des seuils, et l'optimisation ONNX/TensorRT sur cible edge réelle.")

    # REFERENCES
    pdf.section_heading('Références')
    refs = [
        "P. Bergmann, M. Fauser, D. Sattlegger, and C. Steger, \"MVTec AD - A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection,\" in Proc. IEEE/CVF CVPR, 2019, pp. 9592-9600.",
        "D. P. Kingma and M. Welling, \"Auto-Encoding Variational Bayes,\" in Proc. ICLR, 2014.",
        "X. Chen and K. He, \"Exploring Simple Siamese Representation Learning,\" in Proc. IEEE/CVF CVPR, 2021, pp. 15750-15758.",
        "M. Caron et al., \"Emerging Properties in Self-Supervised Vision Transformers,\" in Proc. IEEE/CVF ICCV, 2021, pp. 9650-9660.",
        "K. Roth et al., \"Towards Total Recall in Industrial Anomaly Detection,\" in Proc. IEEE/CVF CVPR, 2022, pp. 14318-14328.",
        "T. Defard, A. Setkov, A. Loesch, and R. Audigier, \"PaDiM: A Patch Distribution Modeling Framework for Anomaly Detection and Localization,\" in ICPR Workshops, 2021.",
        "A. Madry, A. Makelov, L. Schmidt, D. Tsipras, and A. Vladu, \"Towards Deep Learning Models Resistant to Adversarial Attacks,\" in Proc. ICLR, 2018.",
        "I. J. Goodfellow, J. Shlens, and C. Szegedy, \"Explaining and Harnessing Adversarial Examples,\" in Proc. ICLR, 2015.",
        "J. C. Platt, \"Probabilistic Outputs for Support Vector Machines and Comparisons to Regularized Likelihood Methods,\" in Advances in Large Margin Classifiers, MIT Press, 1999, pp. 61-74.",
        "C. Guo, G. Pleiss, Y. Sun, and K. Q. Weinberger, \"On Calibration of Modern Neural Networks,\" in Proc. ICML, 2017, pp. 1321-1330.",
    ]
    for i, r in enumerate(refs, 1):
        pdf.add_ref(i, r)

    # footer
    total = pdf.page_no()
    for page_num in range(1, total + 1):
        pdf.page = page_num
        pdf.set_xy(16, 285)
        pdf.set_font('TNR', '', 8)
        pdf.cell(178, 4, f"Page {page_num} / {total}", align='C')

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    pdf.output(OUT)
    print(f"OK: {OUT}")
    print(f"Pages: {pdf.page_no()}")

if __name__ == '__main__':
    build()
