# 🎮 PARCOURS UTILISATEUR EXODUS V3 - CALGAR TERMINUS

> **Guide pas à pas pour utiliser EXODUS V3**  
> De la préparation à la génération de la vidéo finale

---

## 📋 PRÉREQUIS

### Logiciels Installés

- ✅ **Blender 4.0+** : Installé et accessible depuis la ligne de commande
- ✅ **Python 3.10+** : Installé avec pip
- ✅ **FFmpeg** : (Optionnel, pour post-production)

### Dépendances Python

```bash
pip install json5 pathlib2
```

---

## 🗂️ ÉTAPE 1 : PRÉPARATION DE LA STRUCTURE

### 1.1 Créer la Structure de Dossiers

Créer la structure suivante (localement ou sur Google Drive) :

```
EXODUS_SYSTEM/
├── 01_BUFFER/
├── 02_ASSETS/
│   ├── Animations/
│   ├── Props/
│   └── Avatars/
└── 03_OUTPUT/
```

**Sur Windows** :
```powershell
mkdir EXODUS_SYSTEM
cd EXODUS_SYSTEM
mkdir 01_BUFFER, 02_ASSETS, 03_OUTPUT
cd 02_ASSETS
mkdir Animations, Props, Avatars
```

**Sur Linux/Mac** :
```bash
mkdir -p EXODUS_SYSTEM/{01_BUFFER,02_ASSETS/{Animations,Props,Avatars},03_OUTPUT}
```

---

## 📦 ÉTAPE 2 : PRÉPARER LES FICHIERS REQUIS

### 2.1 Animation MoCap (mission_anim.glb)

**Source** : DeepMotion ou autre outil MoCap

**Action** :
1. Générer votre animation MoCap
2. Exporter au format `.glb` (glTF Binary)
3. Renommer en `mission_anim.glb`
4. Placer dans : `02_ASSETS/Animations/mission_anim.glb`

**Vérification** :
```bash
# Vérifier que le fichier existe
ls 02_ASSETS/Animations/mission_anim.glb
```

---

### 2.2 Avatar (avatar.glb)

**Action** :
1. Préparer votre avatar 3D avec armature
2. Exporter au format `.glb`
3. Renommer en `avatar.glb`
4. Placer dans : `02_ASSETS/Avatars/avatar.glb`

**Important** : L'avatar doit avoir une armature compatible avec l'animation MoCap.

**Vérification** :
```bash
# Vérifier que le fichier existe
ls 02_ASSETS/Avatars/avatar.glb
```

---

### 2.3 Mission JSON (mission.json)

**Action** : Créer le fichier `01_BUFFER/mission.json`

**Format Minimal** :
```json
{
  "vibe": "default",
  "camera_template": "POV",
  "engine": "EEVEE"
}
```

**Format Complet (avec Props)** :
```json
{
  "vibe": "dramatic",
  "camera_template": "ACTION",
  "engine": "CYCLES",
  "prop_id": ["sword", "shield", "helmet"]
}
```

**Options Disponibles** :

| Champ | Valeurs | Description |
|-------|---------|-------------|
| `vibe` | `default`, `dramatic`, `vibrant`, `cinematic` | Post-process |
| `camera_template` | `POV`, `DRAMA`, `ACTION` | Configuration caméra |
| `engine` | `EEVEE`, `CYCLES` | Moteur rendu |
| `prop_id` | `["sword", "shield", ...]` | Liste Props (optionnel) |

**Vérification** :
```bash
# Vérifier que le fichier existe et est valide
cat 01_BUFFER/mission.json
```

---

### 2.4 Props (Optionnel)

Si vous utilisez des Props dans `mission.json` :

**Action** :
1. Préparer vos Props au format `.glb`
2. Nommer selon `prop_id` : `{prop_id}.glb`
3. Placer dans : `02_ASSETS/Props/{prop_id}.glb`

**Exemple** :
- `mission.json` contient `"prop_id": ["sword", "shield"]`
- Placer `sword.glb` et `shield.glb` dans `02_ASSETS/Props/`

**Vérification** :
```bash
# Vérifier que les Props existent
ls 02_ASSETS/Props/
```

---

## ✅ ÉTAPE 3 : VALIDATION DES MUNITIONS

### 3.1 Lancer le Validateur

**Commande** :
```bash
python 01_EYE_INQUISITION/EXO_01_VALIDATOR_V3.py --drive-root /chemin/vers/EXODUS_SYSTEM
```

**Sur Windows** :
```powershell
python 01_EYE_INQUISITION\EXO_01_VALIDATOR_V3.py --drive-root C:\chemin\vers\EXODUS_SYSTEM
```

**Sur Colab** :
```python
!python EXO_01_VALIDATOR_V3.py --drive-root /content/drive/MyDrive/EXODUS_SYSTEM
```

### 3.2 Résultat Attendu

**✅ Succès** :
```
[✅ OK] Animation validée : 1234.56 KB
[✅ OK] Mission JSON validé : 0.45 KB
[✅ VALIDATION COMPLÈTE] Toutes les munitions sont prêtes
```

**❌ Échec** :
```
[❌ ERREUR ROUGE] Animation manquante : 02_ASSETS/Animations/mission_anim.glb
[❌ ARRÊT NET] Pipeline interrompu - Animation manquante
```

**Action si Échec** :
- Vérifier les chemins des fichiers
- Vérifier les noms exacts des fichiers
- Corriger et relancer la validation

---

## 🎬 ÉTAPE 4 : LANCEMENT DU PIPELINE COMPLET

### 4.1 Lancer l'Orchestrateur

**Commande** :
```bash
python EXO_PRIME_ORCHESTRATOR_V3.py --drive-root /chemin/vers/EXODUS_SYSTEM
```

**Sur Windows** :
```powershell
python EXO_PRIME_ORCHESTRATOR_V3.py --drive-root C:\chemin\vers\EXODUS_SYSTEM
```

**Sur Colab** :
```python
!python EXO_PRIME_ORCHESTRATOR_V3.py --drive-root /content/drive/MyDrive/EXODUS_SYSTEM
```

### 4.2 Déroulement Automatique

L'orchestrateur va exécuter automatiquement :

**Phase 1 : Validation** (Segment 01)
```
[SEGMENT 01] Validation des munitions
[INFO] Exécution : python EXO_01_VALIDATOR_V3.py...
[SUCCESS] Segment 01 terminé - Munitions validées
```

**Phase 2 : Preview** (Segment 03 Preview)
```
[SEGMENT 03] Forge TERMINUS - Mode Preview
[INFO] Exécution Blender : blender.exe...
[INJECTION MOCAP] Début du transfert d'animation...
[SUCCESS] Animation injectée : 45 F-Curves
[ARSENAL SYSTEM] 3 Prop(s) importé(s)
[SUCCESS] Preview généré : 03_OUTPUT/PREVIEW_RENDER.png
```

**Phase 3 : Validation Empereur** (Protocole du Juge Souverain)
```
[JUGE SOUVERAIN] Validation requise
[PREVIEW] Fichier généré : 03_OUTPUT/PREVIEW_RENDER.png

[QUESTION] Valider le rendu final ?
  - Tapez 'VALIDATE' pour lancer le rendu final
  - Tapez 'ABORT' pour annuler

Commande Empereur : 
```

### 4.3 Validation Visuelle

**Action** :
1. Ouvrir `03_OUTPUT/PREVIEW_RENDER.png`
2. Vérifier :
   - ✅ Avatar animé correctement
   - ✅ Props positionnés correctement
   - ✅ Caméra bien configurée
   - ✅ Post-process (vibe) appliqué

**Si Satisfait** :
- Taper `VALIDATE` et appuyer sur Entrée

**Si Non Satisfait** :
- Taper `ABORT` et appuyer sur Entrée
- Modifier `mission.json` (vibe, camera_template, etc.)
- Relancer depuis l'Étape 4

### 4.4 Rendu Final

**Si Validation Reçue** :
```
[VALIDATION] Ordre reçu - Lancement rendu final
[SEGMENT 03] Forge TERMINUS - Rendu Final
[INFO] Exécution Blender : blender.exe...
[RENDU FINAL] Début du rendu vidéo...
[SUCCESS] Rendu final terminé : 03_OUTPUT/EXO_MISSION_FINAL.mp4
[SUCCESS] Pipeline TERMINUS terminé avec succès
```

**Durée** : Variable selon :
- Moteur rendu (EEVEE = rapide, CYCLES = lent mais qualité)
- Nombre de frames
- Complexité de la scène

---

## 📁 ÉTAPE 5 : RÉSULTATS

### 5.1 Fichiers Générés

**Preview** :
- `03_OUTPUT/PREVIEW_RENDER.png` : Image preview (frame 1)

**Rendu Final** :
- `03_OUTPUT/EXO_MISSION_FINAL.mp4` : Vidéo complète 1080x1920@60fps

### 5.2 Vérification

**Action** :
1. Ouvrir `EXO_MISSION_FINAL.mp4`
2. Vérifier :
   - ✅ Animation fluide
   - ✅ Qualité visuelle
   - ✅ Durée correcte
   - ✅ Audio (si présent)

---

## 🔄 PARCOURS RAPIDE (RÉSUMÉ)

```
1. Préparer Structure
   └─> Créer dossiers EXODUS_SYSTEM/...

2. Préparer Fichiers
   ├─> mission_anim.glb → 02_ASSETS/Animations/
   ├─> avatar.glb → 02_ASSETS/Avatars/
   ├─> mission.json → 01_BUFFER/
   └─> Props (optionnel) → 02_ASSETS/Props/

3. Valider
   └─> python EXO_01_VALIDATOR_V3.py --drive-root ...

4. Lancer Pipeline
   └─> python EXO_PRIME_ORCHESTRATOR_V3.py --drive-root ...

5. Valider Preview
   └─> Taper VALIDATE ou ABORT

6. Récupérer Résultat
   └─> 03_OUTPUT/EXO_MISSION_FINAL.mp4
```

---

## 💡 CONSEILS PRO

### Performance

- **Tests** : Utiliser `"engine": "EEVEE"` pour rendu rapide
- **Final** : Utiliser `"engine": "CYCLES"` pour qualité maximale

### Itération

- **Workflow recommandé** :
  1. Preview avec EEVEE (rapide)
  2. Ajuster mission.json si nécessaire
  3. Preview avec CYCLES (vérifier qualité)
  4. Rendu final avec CYCLES

### Props

- **Commencez simple** : 1-2 Props d'abord
- **Ajoutez progressivement** : Tester après chaque ajout
- **Limite recommandée** : < 10 Props par mission

---

## 🆘 DÉPANNAGE RAPIDE

| Problème | Solution |
|----------|----------|
| "Animation manquante" | Vérifier `02_ASSETS/Animations/mission_anim.glb` |
| "Mission JSON manquant" | Vérifier `01_BUFFER/mission.json` et syntaxe JSON |
| "Avatar introuvable" | Vérifier `02_ASSETS/Avatars/avatar.glb` |
| "Blender non trouvé" | Installer Blender 4.0+ et ajouter au PATH |
| Preview OK mais Final échoue | Vérifier logs Blender, réduire Props |

---

## 📚 DOCUMENTATION COMPLÉMENTAIRE

- **CODEX_CALGAR_V3.md** : Bible technique complète
- **ARSENAL_LEXICON.md** : Liste complète des Props
- **USER_MANUAL_V3.md** : Guide opérationnel détaillé
- **EXO_MANIFEST_LOG.md** : Journal des modifications

---

**La Voie Royale est mon guide, les 300k sont mon objectif.**

*Parcours Utilisateur généré automatiquement - Système EXODUS V3*

