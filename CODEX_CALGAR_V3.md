# 📜 CODEX_CALGAR_V3.md - LA BIBLE TECHNIQUE TERMINUS

> **PROTOCOLE CALGAR TERMINUS**  
> Documentation technique complète du système EXODUS V3

---

## 🎯 VISION GLOBALE

**EXODUS V3 - CALGAR TERMINUS** est la mutation totale du système EXODUS, éradiquant MediaPipe et migrant vers un système basé sur :
- **MoCap externe** (animations DeepMotion pré-générées)
- **Director Engine** (configuration sémantique via JSON)
- **Arsenal System** (Props dynamiques)

**OBJECTIF UNIQUE** : 300 000 USD en 30 jours via CPA. Tout le reste est secondaire.

---

## 🏗️ ARCHITECTURE V3

### Structure des Dossiers

```
drive_root/
├── 00_INPUT/              (Non utilisé en V3)
├── 01_BUFFER/
│   └── mission.json        (Décret sémantique Gemini)
├── 02_ASSETS/
│   ├── Animations/
│   │   └── mission_anim.glb  (Animation DeepMotion)
│   ├── Props/
│   │   ├── sword.glb
│   │   ├── shield.glb
│   │   └── ... (Props dynamiques)
│   └── Avatars/
│       └── avatar.glb        (Avatar cible)
└── 03_OUTPUT/
    ├── PREVIEW_RENDER.png    (Preview avant validation)
    └── EXO_MISSION_FINAL.mp4 (Rendu final)
```

---

## 📋 SEGMENT 01 V3 : LE VALIDATEUR

### Rôle

Le Segment 01 V3 ne fait **PAS** d'extraction de données. Il valide uniquement les munitions avant forge.

### Fichiers Vérifiés

1. **`02_ASSETS/Animations/mission_anim.glb`**
   - Animation MoCap pré-générée (DeepMotion)
   - Format : GLB (glTF Binary)
   - Vérifications :
     - Présence du fichier
     - Extension `.glb`
     - Taille > 0 bytes

2. **`01_BUFFER/mission.json`**
   - Décret sémantique généré par Gemini
   - Format : JSON valide
   - Vérifications :
     - Présence du fichier
     - Extension `.json`
     - Taille > 0 bytes
     - Syntaxe JSON valide
     - Structure dict (objet)

### Comportement

- ✅ **Succès** : Tous les fichiers présents et valides → Pipeline continue
- ❌ **Échec** : Fichier manquant ou invalide → **ARRÊT NET** avec erreur rouge

### Utilisation

```bash
python EXO_01_VALIDATOR_V3.py --drive-root /path/to/drive_root
```

---

## 🔨 SEGMENT 03 V3 : LA FORGE TERMINUS

### Rôle

Moteur de domination Blender avec 3 systèmes majeurs :
1. **Injection MoCap** : Transfert animation externe vers avatar
2. **Director Engine** : Configuration sémantique (vibe, caméra, moteur)
3. **Arsenal System** : Import dynamique Props

---

### 1. INJECTION MOCAP

#### Principe

L'animation est pré-générée par DeepMotion et stockée dans `mission_anim.glb`. Le Segment 03 importe cette animation et la transfère vers l'avatar cible.

#### Processus

1. **Import animation** : Charge `mission_anim.glb` dans collection temporaire
2. **Identification armature** : Trouve l'armature avec l'animation
3. **Extraction F-Curves** : Copie toutes les F-Curves (keyframes) de l'action
4. **Retargeting** : Crée nouvelle action pour l'avatar avec mêmes F-Curves
5. **Assignation** : Assigne l'action à l'armature de l'avatar
6. **Nettoyage** : Supprime objets temporaires

#### Code Clé

```python
def inject_mocap(self):
    # Import animation
    bpy.ops.import_scene.gltf(filepath=str(anim_path))
    
    # Trouver armature animée
    anim_armature = ...
    
    # Copier F-Curves
    source_action = anim_armature.animation_data.action
    target_action = bpy.data.actions.new(name=f"EXO_Mocap_{source_action.name}")
    
    # Copier keyframes
    for fcurve in source_action.fcurves:
        # Créer nouvelle F-Curve pour avatar
        # Copier tous les keyframes
        ...
    
    # Assigner à avatar
    self.armature.animation_data.action = target_action
```

---

### 2. DIRECTOR ENGINE

#### Principe

Le Director Engine lit les clés sémantiques depuis `mission.json` et configure automatiquement :
- **Post-process** (vibe)
- **Caméra** (camera_template)
- **Moteur rendu** (engine)

#### Clés Sémantiques

##### `vibe` (Post-process)

| Valeur | Effet |
|--------|-------|
| `dramatic` | Contraste élevé, saturation réduite |
| `vibrant` | Saturation augmentée |
| `cinematic` | Teinte chaude, contraste modéré |
| `default` | Pas d'ajustement |

##### `camera_template` (Configuration caméra)

| Valeur | Position | Rotation | Focal |
|--------|----------|----------|-------|
| `POV` | (0, -5, 1.6) | (1.4, 0, 0) | 35mm |
| `DRAMA` | (0, -8, 1.2) | (1.5, 0, 0) | 50mm |
| `ACTION` | (2, -6, 2) | (1.3, 0, 0.2) | 28mm |

##### `engine` (Moteur rendu)

| Valeur | Moteur | Usage |
|--------|--------|-------|
| `EEVEE` | Blender EEVEE | Vitesse (rendu rapide) |
| `CYCLES` | Cycles GPU | Extermination (qualité maximale) |

#### Code Clé

```python
def load_mission_data(self):
    with open(self.mission_json_path, 'r') as f:
        self.mission_data = json.load(f)
    
    # Extraction clés sémantiques
    self.vibe = self.mission_data.get("vibe", "default")
    self.camera_template = self.mission_data.get("camera_template", "POV")
    self.engine = self.mission_data.get("engine", "EEVEE")
```

---

### 3. ARSENAL SYSTEM

#### Principe

L'Arsenal System importe dynamiquement les Props depuis `02_ASSETS/Props/` basé sur la liste `prop_id` dans `mission.json`.

#### Format mission.json

```json
{
  "prop_id": ["sword", "shield", "helmet"]
}
```

#### Processus

1. **Extraction prop_id** : Lit liste depuis `mission.json`
2. **Import dynamique** : Pour chaque `prop_id`, importe `{prop_id}.glb`
3. **Renommage** : Renomme objets importés `PROP_{prop_id}_{nom_objet}`
4. **Gestion erreurs** : Continue si Prop manquant (warning)

#### Code Clé

```python
def import_props(self):
    prop_ids = self.mission_data.get("prop_id", [])
    
    for prop_id in prop_ids:
        prop_path = self.props_dir / f"{prop_id}.glb"
        
        if prop_path.exists():
            bpy.ops.import_scene.gltf(filepath=str(prop_path))
            # Renommer objets
            ...
```

---

### MODE PREVIEW

#### Principe

Avant le rendu final, le Segment 03 génère un `PREVIEW_RENDER.png` pour validation visuelle par l'Empereur.

#### Utilisation

```bash
blender --background --python EXO_03_BLENDER_WORKER_V3.py -- --preview-only
```

#### Output

- **Fichier** : `03_OUTPUT/PREVIEW_RENDER.png`
- **Format** : PNG 1080x1920 (format vertical)
- **Frame** : Frame 1 de l'animation

---

## 🎮 ORCHESTRATEUR V3 : MODE SEMI-AUTO

### Pipeline Complet

```
1. Segment 01 : Validation munitions
   ↓
2. Segment 03 Preview : Génération PREVIEW_RENDER.png
   ↓
3. Protocole du Juge Souverain : Attente commande VALIDATE
   ↓
4. Segment 03 Final : Rendu vidéo complet
```

### Protocole du Juge Souverain

L'orchestrateur s'arrête après le preview et demande validation :

```
[JUGE SOUVERAIN] Validation requise
[PREVIEW] Fichier généré : 03_OUTPUT/PREVIEW_RENDER.png

[QUESTION] Valider le rendu final ?
  - Tapez 'VALIDATE' pour lancer le rendu final
  - Tapez 'ABORT' pour annuler

Commande Empereur : 
```

### Utilisation

```bash
python EXO_PRIME_ORCHESTRATOR_V3.py --drive-root /path/to/drive_root
```

---

## 📊 FORMAT mission.json COMPLET

### Exemple Minimal

```json
{
  "vibe": "dramatic",
  "camera_template": "POV",
  "engine": "EEVEE"
}
```

### Exemple Complet

```json
{
  "vibe": "cinematic",
  "camera_template": "ACTION",
  "engine": "CYCLES",
  "prop_id": ["sword", "shield", "helmet", "cape"]
}
```

### Champs Requis

- **Aucun champ requis** : Tous ont des valeurs par défaut
- **Valeurs par défaut** :
  - `vibe`: `"default"`
  - `camera_template`: `"POV"`
  - `engine`: `"EEVEE"`
  - `prop_id`: `[]` (liste vide)

---

## 🔧 CONFIGURATION BLENDER

### Résolution

- **X** : 1080px
- **Y** : 1920px (format vertical)
- **FPS** : 60

### Moteurs

#### EEVEE
- **Samples** : 64 TAA
- **Usage** : Rendu rapide

#### CYCLES
- **Device** : GPU (CUDA/OPTIX)
- **Samples** : 128
- **Denoising** : Activé
- **Usage** : Qualité maximale

---

## 🚀 DÉPLOIEMENT

### Prérequis

1. **Blender** : Version 4.0+ installé
2. **Python** : 3.10+
3. **Dépendances** : `json5`, `pathlib2`

### Installation

```bash
pip install json5 pathlib2
```

### Structure Drive

Créer la structure complète sur Google Drive ou localement :

```
EXODUS_SYSTEM/
├── 01_BUFFER/
│   └── mission.json
├── 02_ASSETS/
│   ├── Animations/
│   │   └── mission_anim.glb
│   ├── Props/
│   │   └── (Props .glb)
│   └── Avatars/
│       └── avatar.glb
└── 03_OUTPUT/
```

---

## 📝 NOTES TECHNIQUES

### Retargeting MoCap

Le retargeting fonctionne si les noms des bones correspondent entre l'animation source et l'avatar cible. Si les noms diffèrent, il faudra mapper manuellement.

### Props Dynamiques

Les Props sont importés dans l'ordre de la liste `prop_id`. L'ordre peut affecter le rendu final si les Props se chevauchent.

### Preview vs Final

Le preview rend uniquement la frame 1. Le rendu final rend toutes les frames de l'animation (par défaut 250 frames).

---

**La Voie Royale est mon guide, les 300k sont mon objectif.**

*Codex généré automatiquement - Système EXODUS V3*

