# 📖 USER_MANUAL_V3.md - GUIDE OPÉRATIONNEL

> **PROTOCOLE CALGAR TERMINUS**  
> Guide complet pour l'utilisation du système EXODUS V3

---

## 🎯 PRÉREQUIS

### Logiciels Requis

1. **Blender** : Version 4.0+ installé
2. **Python** : 3.10+
3. **FFmpeg** : Pour post-production (optionnel)

### Dépendances Python

```bash
pip install json5 pathlib2
```

---

## 📁 PRÉPARATION DU DRIVE

### Structure Requise

Créer la structure suivante sur Google Drive ou localement :

```
EXODUS_SYSTEM/
├── 01_BUFFER/
│   └── mission.json        (À créer)
├── 02_ASSETS/
│   ├── Animations/
│   │   └── mission_anim.glb  (À placer)
│   ├── Props/
│   │   └── (Props .glb)      (Optionnel)
│   └── Avatars/
│       └── avatar.glb        (À placer)
└── 03_OUTPUT/
    └── (Généré automatiquement)
```

### Fichiers Requis

1. **`mission_anim.glb`** : Animation MoCap pré-générée (DeepMotion)
   - **Emplacement** : `02_ASSETS/Animations/mission_anim.glb`
   - **Format** : GLB (glTF Binary)
   - **Source** : DeepMotion ou autre outil MoCap

2. **`avatar.glb`** : Avatar cible pour l'animation
   - **Emplacement** : `02_ASSETS/Avatars/avatar.glb`
   - **Format** : GLB avec armature
   - **Requis** : Doit avoir une armature compatible

3. **`mission.json`** : Décret sémantique (configuration)
   - **Emplacement** : `01_BUFFER/mission.json`
   - **Format** : JSON valide
   - **Création** : Voir section suivante

---

## 📝 CRÉATION DE mission.json

### Format Minimal

```json
{
  "vibe": "default",
  "camera_template": "POV",
  "engine": "EEVEE"
}
```

### Format Complet

```json
{
  "vibe": "dramatic",
  "camera_template": "ACTION",
  "engine": "CYCLES",
  "prop_id": ["sword", "shield", "helmet"]
}
```

### Champs Disponibles

#### `vibe` (Post-process)

| Valeur | Description |
|--------|-------------|
| `default` | Pas d'ajustement |
| `dramatic` | Contraste élevé, saturation réduite |
| `vibrant` | Saturation augmentée |
| `cinematic` | Teinte chaude, contraste modéré |

#### `camera_template` (Configuration caméra)

| Valeur | Description |
|--------|-------------|
| `POV` | Point of View (proche, angle bas) |
| `DRAMA` | Angle dramatique (distance moyenne) |
| `ACTION` | Angle dynamique (distance variable) |

#### `engine` (Moteur rendu)

| Valeur | Description |
|--------|-------------|
| `EEVEE` | Rendu rapide (recommandé pour tests) |
| `CYCLES` | Qualité maximale (recommandé pour final) |

#### `prop_id` (Props dynamiques)

Liste des Props à importer (optionnel) :

```json
{
  "prop_id": ["sword", "shield", "helmet"]
}
```

Voir `ARSENAL_LEXICON.md` pour la liste complète des Props disponibles.

---

## 🚀 UTILISATION

### Mode Automatique (Orchestrateur)

#### Étape 1 : Préparer les Fichiers

1. Placer `mission_anim.glb` dans `02_ASSETS/Animations/`
2. Placer `avatar.glb` dans `02_ASSETS/Avatars/`
3. Créer `mission.json` dans `01_BUFFER/`

#### Étape 2 : Lancer l'Orchestrateur

```bash
python EXO_PRIME_ORCHESTRATOR_V3.py --drive-root /path/to/EXODUS_SYSTEM
```

#### Étape 3 : Validation

L'orchestrateur va :
1. Valider les munitions (Segment 01)
2. Générer le preview (Segment 03 Preview)
3. Demander validation : Tapez `VALIDATE` ou `ABORT`

#### Étape 4 : Rendu Final

Si validation reçue, le rendu final sera généré dans `03_OUTPUT/EXO_MISSION_FINAL.mp4`

---

### Mode Manuel (Segments Individuels)

#### Segment 01 : Validation

```bash
python 01_EYE_INQUISITION/EXO_01_VALIDATOR_V3.py --drive-root /path/to/EXODUS_SYSTEM
```

**Résultat** :
- ✅ Succès : Pipeline peut continuer
- ❌ Échec : Fichier manquant → Arrêt net

#### Segment 03 : Preview

```bash
blender --background --python 03_LEGION_FORGE/EXO_03_BLENDER_WORKER_V3.py -- --drive-root /path/to/EXODUS_SYSTEM --preview-only
```

**Résultat** : `03_OUTPUT/PREVIEW_RENDER.png`

#### Segment 03 : Rendu Final

```bash
blender --background --python 03_LEGION_FORGE/EXO_03_BLENDER_WORKER_V3.py -- --drive-root /path/to/EXODUS_SYSTEM
```

**Résultat** : `03_OUTPUT/EXO_MISSION_FINAL.mp4`

---

## 🔧 DÉPANNAGE

### Erreur : "Animation manquante"

**Cause** : `mission_anim.glb` introuvable

**Solution** :
1. Vérifier que le fichier existe dans `02_ASSETS/Animations/`
2. Vérifier le nom exact : `mission_anim.glb`
3. Vérifier les permissions d'accès

### Erreur : "Mission JSON manquant"

**Cause** : `mission.json` introuvable ou invalide

**Solution** :
1. Vérifier que le fichier existe dans `01_BUFFER/`
2. Vérifier la syntaxe JSON (utiliser un validateur JSON)
3. Vérifier que c'est un objet (dict) et non une liste

### Erreur : "Avatar introuvable"

**Cause** : `avatar.glb` introuvable

**Solution** :
1. Vérifier que le fichier existe dans `02_ASSETS/Avatars/`
2. Vérifier le nom : `avatar.glb` ou `default.glb`
3. Vérifier que le fichier contient une armature

### Erreur : "Blender non trouvé"

**Cause** : Blender non installé ou non dans PATH

**Solution** :
1. Installer Blender 4.0+
2. Ajouter Blender au PATH système
3. Ou spécifier le chemin complet dans le code

### Preview Généré mais Rendu Final Échoue

**Cause** : Problème avec l'animation ou les Props

**Solution** :
1. Vérifier que l'animation est compatible avec l'avatar
2. Vérifier que les Props n'ont pas de collisions
3. Vérifier les logs Blender pour erreurs détaillées

---

## 📊 WORKFLOW RECOMMANDÉ

### Workflow Complet

1. **Préparation** :
   - Générer animation MoCap (DeepMotion)
   - Préparer avatar .glb
   - Créer mission.json

2. **Validation** :
   - Lancer Segment 01 pour valider les munitions
   - Corriger les erreurs si nécessaire

3. **Preview** :
   - Lancer Segment 03 Preview
   - Vérifier PREVIEW_RENDER.png
   - Ajuster mission.json si nécessaire

4. **Rendu Final** :
   - Lancer orchestrateur ou Segment 03 Final
   - Attendre rendu complet
   - Vérifier EXO_MISSION_FINAL.mp4

---

## 💡 CONSEILS

### Performance

- **EEVEE** : Utiliser pour tests rapides (préview, itérations)
- **CYCLES** : Utiliser pour rendu final (qualité maximale)

### Props

- Limiter le nombre de Props (< 10 recommandé)
- Tester avec peu de Props d'abord, puis ajouter progressivement

### Animation

- S'assurer que l'animation source a les mêmes noms de bones que l'avatar
- Si retargeting échoue, vérifier la compatibilité des armatures

---

## 📞 SUPPORT

### Documentation Complémentaire

- **CODEX_CALGAR_V3.md** : Bible technique complète
- **ARSENAL_LEXICON.md** : Inventaire des Props
- **EXO_MANIFEST_LOG.md** : Journal des modifications

### Logs

Les logs sont affichés dans la console. En cas d'erreur, vérifier :
- Les messages d'erreur détaillés
- Les chemins de fichiers
- Les permissions d'accès

---

**La Voie Royale est mon guide, les 300k sont mon objectif.**

*User Manual généré automatiquement - Système EXODUS V3*

