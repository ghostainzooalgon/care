# 🎵 EXODUS - Gestion Audio/Video : Comment le système résout le problème

## 📋 PROBLÈME IDENTIFIÉ

**Situation** : 
- **Vidéo source** : Contient de l'audio (voix, musique, etc.)
- **Animation Blender** : Rendu sans audio (juste les images)

**Question** : Comment EXODUS synchronise-t-il l'audio de la vidéo source avec l'animation rendue ?

---

## 🔧 SOLUTION EXODUS (3 ÉTAPES)

### **ÉTAPE 1 : SEGMENT 01 - Extraction de l'audio**

Le Segment 01 (`EXO_01_DNA_SCANNER.py`) extrait **DEUX choses séparément** :

1. **Les données visuelles** (poses, mouvements) → `mission_RAW.json`
2. **L'audio** → Transcription avec Whisper (pour référence), mais **l'audio original est préservé**

**Code clé** :
```python
# Dans EXO_01_DNA_SCANNER.py
def transcribe_audio(self, video_path: str) -> Dict:
    """
    Transcription audio avec Whisper (LOCAL - ZÉRO COÛT)
    """
    result = self.whisper_model.transcribe(str(video_path), ...)
    # L'audio original reste dans la vidéo source
```

**Résultat** : 
- `mission_RAW.json` contient les **mouvements** et la **transcription texte**
- L'**audio original** reste dans la vidéo source ou peut être extrait séparément

---

### **ÉTAPE 2 : SEGMENT 02 - Traitement de l'audio**

Le Segment 02 (`EXO_02_CORTEX_ADAPTER.py`) génère :

1. **Audio final** : `EXO_VOICE_FINAL.mp3` (audio traité/réécrit)
2. **Lip-sync** : `EXO_MISSION_READY.json` avec les `mouthCues` (phonèmes synchronisés)

**Emplacement de l'audio** :
- `02_ALPHARIUS_CORTEX/Final_Audio/EXO_VOICE_FINAL.mp3`
- Ou `02_ALPHARIUS_CORTEX/Voice_Samples/*.mp3` (fallback)

**Résultat** :
- Audio final prêt à être synchronisé
- Données de lip-sync (bouche) synchronisées frame par frame

---

### **ÉTAPE 3 : SEGMENT 03 - Fusion Audio + Animation**

Le Segment 03 (`EXO_03_BLENDER_WORKER.py`) fait **DEUX choses** :

#### **A) Pendant le rendu Blender** (lignes 907-962)

```python
def render_video(self, variant_id: int = 0):
    # 1. GESTION DE L'AUDIO (VITAL)
    # Cherche l'audio dans plusieurs emplacements :
    audio_path = None
    
    # Option 1 : Depuis mouth.metadata.soundFile
    mouth_metadata = self.mission_data.get('mouth', {}).get('metadata', {})
    if 'soundFile' in mouth_metadata:
        audio_path = Path(mouth_metadata['soundFile'])
    
    # Option 2 : Depuis Final_Audio/EXO_VOICE_FINAL.mp3 (chemin par défaut)
    if audio_path is None:
        default_audio = self.segment02_dir / "Final_Audio" / "EXO_VOICE_FINAL.mp3"
        if default_audio.exists():
            audio_path = default_audio
    
    # Option 3 : Depuis Voice_Samples/ (fallback)
    if audio_path is None:
        voice_samples = list((self.segment02_dir / "Voice_Samples").glob("*.mp3"))
        if voice_samples:
            audio_path = voice_samples[0]
    
    # Ajouter l'audio à la timeline Blender
    if audio_path and audio_path.exists():
        sound_strip = scene.sequence_editor.sequences.new_sound(
            name="EXO_Audio",
            filepath=str(audio_path.resolve()),
            channel=1,
            frame_start=1
        )
        audio_duration_frames = sound_strip.frame_final_duration
    else:
        print("[WARNING] Aucun fichier audio trouvé. Rendu sans audio.")
        audio_duration_frames = 0
    
    # 2. SYNCHRONISATION : Durée = max(audio, animation)
    motion_end_frame = max(frame.get('frame_number', 0) for frame in motion_data) + 1
    scene_end_frame = max(audio_duration_frames, motion_end_frame)
    
    scene.frame_start = 1
    scene.frame_end = scene_end_frame  # Durée synchronisée !
```

**Résultat du rendu Blender** :
- Vidéo avec animation + audio intégré (si audio trouvé)
- Durée synchronisée : prend le maximum entre durée audio et durée animation

#### **B) Post-production FFmpeg** (lignes 1036-1150)

Si Blender n'a pas trouvé d'audio, **FFmpeg le rajoute** :

```python
def post_prod_ghost(self, rendered_video_path: Path, variant_id: int = 0):
    """
    POST-PROD GHOST (FFMPEG)
    Fusion image (Blender) + son (audio source)
    """
    # Cherche l'audio (même logique que dans render_video)
    audio_path = None
    # ... recherche dans plusieurs emplacements ...
    
    if not audio_path or not audio_path.exists():
        print("[WARNING] Aucun fichier audio trouvé. Post-prod sans audio.")
        return rendered_video_path  # Retourne la vidéo sans audio
    
    # Commande FFmpeg pour fusionner
    cmd = [
        "ffmpeg",
        "-i", str(rendered_video_path.resolve()),  # Vidéo Blender (sans audio ou avec)
        "-i", str(audio_path.resolve()),  # Audio source
        "-map", "0:v",  # Vidéo de l'input 0
        "-map", "1:a",  # Audio de l'input 1
        "-c:v", "libx264",
        "-c:a", "aac",
        # ... autres paramètres ...
        str(output_path.resolve())
    ]
```

**Résultat final** :
- Vidéo avec animation + audio fusionné
- Synchronisation parfaite (même durée)

---

## 🎯 RÉSUMÉ : Comment EXODUS résout le problème

### **Scénario 1 : Vidéo avec audio → Animation avec audio**

1. **Segment 01** : Extrait l'audio de la vidéo source (transcription + préservation)
2. **Segment 02** : Traite l'audio → `EXO_VOICE_FINAL.mp3`
3. **Segment 03** :
   - **Rendu Blender** : Ajoute l'audio à la timeline → vidéo avec audio
   - **Post-prod FFmpeg** : Vérifie et fusionne si nécessaire

### **Scénario 2 : Animation sans audio → Ajout d'audio**

1. **Segment 01** : Extrait seulement les mouvements (pas d'audio)
2. **Segment 02** : Génère un audio externe → `EXO_VOICE_FINAL.mp3`
3. **Segment 03** :
   - **Rendu Blender** : Si audio trouvé → l'ajoute, sinon → rendu sans audio
   - **Post-prod FFmpeg** : **Fusionne l'audio** avec la vidéo rendue

### **Scénario 3 : Pas d'audio du tout**

1. **Segment 03** : 
   - Rendu Blender sans audio
   - Post-prod FFmpeg : Aucun audio trouvé → retourne la vidéo sans audio
   - **Aucun crash** : Le système continue sans audio

---

## 🔍 POINTS CLÉS DE LA SOLUTION

### **1. Recherche multi-niveaux de l'audio**

Le système cherche l'audio dans **3 emplacements** (par ordre de priorité) :

1. `mouth.metadata.soundFile` (dans `EXO_MISSION_READY.json`)
2. `02_ALPHARIUS_CORTEX/Final_Audio/EXO_VOICE_FINAL.mp3` (chemin par défaut)
3. `02_ALPHARIUS_CORTEX/Voice_Samples/*.mp3` (fallback)

### **2. Synchronisation automatique**

```python
# Durée = maximum entre audio et animation
scene_end_frame = max(audio_duration_frames, motion_end_frame)
```

**Résultat** : La vidéo finale a toujours la bonne durée (celle du plus long)

### **3. Double sécurité (Blender + FFmpeg)**

- **Blender** : Essaie d'ajouter l'audio pendant le rendu
- **FFmpeg** : Fusionne l'audio en post-production si Blender n'a pas trouvé

### **4. Gestion gracieuse des erreurs**

```python
if not audio_path or not audio_path.exists():
    print("[WARNING] Aucun fichier audio trouvé. Rendu sans audio.")
    # Continue sans crash
```

**Résultat** : Le système ne plante jamais, même sans audio

---

## 📊 FLUX COMPLET

```
VIDÉO SOURCE (avec audio)
    ↓
[SEGMENT 01] Extraction
    ├─→ Mouvements → mission_RAW.json
    └─→ Audio → Transcription Whisper (référence)
    
    ↓
[SEGMENT 02] Traitement
    ├─→ Audio traité → EXO_VOICE_FINAL.mp3
    └─→ Lip-sync → EXO_MISSION_READY.json
    
    ↓
[SEGMENT 03] Rendu + Fusion
    ├─→ [Blender] Animation + Audio (si trouvé)
    └─→ [FFmpeg] Fusion finale Audio + Vidéo
    
    ↓
VIDÉO FINALE (Animation + Audio synchronisés)
```

---

## ✅ CONCLUSION

**EXODUS résout le problème en** :

1. **Séparant** l'extraction audio et vidéo (Segment 01)
2. **Traitant** l'audio indépendamment (Segment 02)
3. **Fusionnant** automatiquement audio + animation (Segment 03)
4. **Synchronisant** les durées (max entre audio et animation)
5. **Gérant gracieusement** l'absence d'audio (pas de crash)

**Résultat** : Vidéo finale toujours synchronisée, avec ou sans audio ! 🎬✨

