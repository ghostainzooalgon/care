#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EXO_03_BLENDER_WORKER_V3.py - Segment 03 V3 : LA FORGE TERMINUS
Système EXODUS V3 - CALGAR TERMINUS
Moteur de domination Blender avec MoCap, Director Engine, Arsenal System

PROTOCOLE CALGAR TERMINUS :
- Injection MoCap : Transfert animation .glb externe vers avatar
- Director Engine : Lecture clés sémantiques (vibe, camera_template, engine)
- Arsenal System : Import dynamique Props depuis 02_ASSETS/Props/
- Mode Semi-Auto : Génère PREVIEW_RENDER.png avant rendu final
"""

import bpy
import sys
import argparse
import subprocess
import hashlib
import random
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import json
import mathutils
from mathutils import Vector, Quaternion


class EXOForgeV3:
    """
    Forge TERMINUS V3 - Moteur de domination Blender
    """
    
    def __init__(self, drive_root: Optional[str] = None):
        """
        Initialise la Forge TERMINUS
        
        DOCTRINE DE L'ANCRE UNIQUE :
        - ASSETS_DIR = drive_root / "02_ASSETS" (Animations, Props, Avatars)
        - DATA_DIR = drive_root / "01_BUFFER" (mission.json)
        - OUTPUT_DIR = drive_root / "03_OUTPUT" (rendus finaux)
        """
        # GESTION DES ARGUMENTS : Parser sys.argv après le séparateur --
        if drive_root is None:
            if '--' in sys.argv:
                args_after_separator = sys.argv[sys.argv.index('--') + 1:]
                parser = argparse.ArgumentParser(description="EXO Blender Worker V3 - TERMINUS")
                parser.add_argument(
                    "--drive-root",
                    type=str,
                    default=None,
                    help="Racine du système de fichiers (ancre unique)"
                )
                parser.add_argument(
                    "--preview-only",
                    action="store_true",
                    help="Mode preview uniquement (génère PREVIEW_RENDER.png)"
                )
                args = parser.parse_args(args_after_separator)
                drive_root = args.drive_root
                self.preview_only = args.preview_only
            else:
                self.preview_only = False
        else:
            self.preview_only = False
        
        # DÉTERMINATION DE LA RACINE (L'ANCRE)
        if drive_root is None:
            default_colab_root = Path("/content/drive/MyDrive/EXODUS_SYSTEM")
            if default_colab_root.exists():
                drive_root = str(default_colab_root)
                print(f"[INFO] Drive Root détecté automatiquement (Colab) : {drive_root}")
            else:
                drive_root = str(Path(__file__).parent.parent.resolve())
                print(f"[WARNING] Colab non détecté, utilisation du chemin local : {drive_root}")
        else:
            print(f"[INFO] Drive Root fourni via argument : {drive_root}")
        
        # CONSTANTES DE CHEMINS
        self.drive_root = Path(drive_root)
        self.ASSETS_DIR = self.drive_root / "02_ASSETS"
        self.DATA_DIR = self.drive_root / "01_BUFFER"
        self.OUTPUT_DIR = self.drive_root / "03_OUTPUT"
        
        # Chemins spécifiques
        self.animations_dir = self.ASSETS_DIR / "Animations"
        self.props_dir = self.ASSETS_DIR / "Props"
        self.avatars_dir = self.ASSETS_DIR / "Avatars"
        self.mission_json_path = self.DATA_DIR / "mission.json"
        
        # Création des dossiers
        self.ASSETS_DIR.mkdir(parents=True, exist_ok=True)
        self.DATA_DIR.mkdir(parents=True, exist_ok=True)
        self.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        self.animations_dir.mkdir(parents=True, exist_ok=True)
        self.props_dir.mkdir(parents=True, exist_ok=True)
        self.avatars_dir.mkdir(parents=True, exist_ok=True)
        
        # Données de mission (sera chargé)
        self.mission_data = None
        
        # Références Blender
        self.armature = None
        self.camera = None
        
        # Director Engine : Paramètres depuis JSON
        self.vibe = "default"
        self.camera_template = "POV"
        self.engine = "EEVEE"
        
        print("=" * 80)
        print("[EXO FORGE V3] - CALGAR TERMINUS")
        print("=" * 80)
        print(f"  RACINE (ANCRE)     : {self.drive_root}")
        print(f"  ASSETS_DIR         : {self.ASSETS_DIR}")
        print(f"  DATA_DIR           : {self.DATA_DIR}")
        print(f"  OUTPUT_DIR         : {self.OUTPUT_DIR}")
        print(f"  Mode Preview       : {self.preview_only}")
        print("=" * 80)
    
    def load_mission_data(self):
        """
        Charge mission.json et extrait les clés sémantiques
        """
        print(f"[INFO] Chargement mission.json : {self.mission_json_path}")
        
        if not self.mission_json_path.exists():
            raise FileNotFoundError(f"[ERROR] Mission JSON introuvable : {self.mission_json_path}")
        
        with open(self.mission_json_path, 'r', encoding='utf-8') as f:
            self.mission_data = json.load(f)
        
        # Director Engine : Extraction des clés sémantiques
        self.vibe = self.mission_data.get("vibe", "default")
        self.camera_template = self.mission_data.get("camera_template", "POV")
        self.engine = self.mission_data.get("engine", "EEVEE")
        
        print(f"[DIRECTOR ENGINE] vibe: {self.vibe}")
        print(f"[DIRECTOR ENGINE] camera_template: {self.camera_template}")
        print(f"[DIRECTOR ENGINE] engine: {self.engine}")
        
        return self.mission_data
    
    def setup_scene(self):
        """
        Configure la scène Blender selon Director Engine
        - Résolution : 1080x1920 (format vertical)
        - FPS : 60
        - Moteur : EEVEE ou Cycles selon JSON
        - Post-process selon vibe
        """
        print("[INFO] Configuration de la scène Blender...")
        
        # Nettoyage
        bpy.ops.object.select_all(action='SELECT')
        bpy.ops.object.delete(use_global=False)
        
        scene = bpy.context.scene
        
        # Résolution verticale
        scene.render.resolution_x = 1080
        scene.render.resolution_y = 1920
        scene.render.resolution_percentage = 100
        scene.render.fps = 60
        
        # Director Engine : Choix du moteur
        if self.engine.upper() == "CYCLES":
            scene.render.engine = 'CYCLES'
            
            # RÉVEIL BRUTAL GPU (FORCE CUDA)
            prefs = bpy.context.preferences
            prefs.addons['cycles'].preferences.compute_device_type = 'CUDA'
            
            # Activer tous les devices CUDA
            for device in prefs.addons['cycles'].preferences.devices:
                if device.type == 'CUDA':
                    device.use = True
                else:
                    device.use = False
            
            scene.cycles.device = 'GPU'
            scene.cycles.samples = 128
            scene.cycles.use_denoising = True
            print("[DIRECTOR ENGINE] Moteur : CYCLES (Extermination)")
            print("[FORCE CUDA] Accélération GPU activée")
        else:
            scene.render.engine = 'BLENDER_EEVEE'
            scene.eevee.taa_render_samples = 64
            print("[DIRECTOR ENGINE] Moteur : EEVEE (Vitesse)")
        
        # Director Engine : Post-process selon vibe
        self._apply_vibe_postprocess(scene)
        
        # Format sortie
        scene.render.image_settings.file_format = 'PNG'
        scene.render.image_settings.color_mode = 'RGBA'
        
        print("[SUCCESS] Scène configurée")
    
    def _apply_vibe_postprocess(self, scene):
        """
        Applique le post-process selon le vibe (Director Engine)
        """
        print(f"[DIRECTOR ENGINE] Application vibe : {self.vibe}")
        
        # Activer les nodes de compositing
        scene.use_nodes = True
        tree = scene.node_tree
        
        # Nettoyer les nodes existants
        for node in tree.nodes:
            tree.nodes.remove(node)
        
        # Nodes de base
        render_layer = tree.nodes.new(type='CompositorNodeRLayers')
        composite = tree.nodes.new(type='CompositorNodeComposite')
        
        # Positionner
        render_layer.location = (-300, 0)
        composite.location = (300, 0)
        
        # Lier
        tree.links.new(render_layer.outputs[0], composite.inputs[0])
        
        # Ajustements selon vibe
        if self.vibe == "dramatic":
            # Contraste élevé, saturation légèrement réduite
            color_correct = tree.nodes.new(type='CompositorNodeColorBalance')
            color_correct.location = (0, 0)
            color_correct.lift = [1.0, 0.95, 0.9]
            color_correct.gamma = [1.1, 1.05, 1.0]
            tree.links.new(render_layer.outputs[0], color_correct.inputs[1])
            tree.links.new(color_correct.outputs[0], composite.inputs[0])
            print("[VIBE] Dramatic : Contraste élevé")
        
        elif self.vibe == "vibrant":
            # Saturation augmentée
            color_correct = tree.nodes.new(type='CompositorNodeColorBalance')
            color_correct.location = (0, 0)
            color_correct.gain = [1.2, 1.2, 1.15]
            tree.links.new(render_layer.outputs[0], color_correct.inputs[1])
            tree.links.new(color_correct.outputs[0], composite.inputs[0])
            print("[VIBE] Vibrant : Saturation augmentée")
        
        elif self.vibe == "cinematic":
            # Teinte légèrement chaude, contraste modéré
            color_correct = tree.nodes.new(type='CompositorNodeColorBalance')
            color_correct.location = (0, 0)
            color_correct.lift = [1.0, 0.98, 0.96]
            color_correct.gamma = [1.05, 1.0, 0.95]
            tree.links.new(render_layer.outputs[0], color_correct.inputs[1])
            tree.links.new(color_correct.outputs[0], composite.inputs[0])
            print("[VIBE] Cinematic : Teinte chaude")
        
        else:
            print("[VIBE] Default : Pas d'ajustement")
    
    def import_avatar(self):
        """
        Importe l'avatar depuis Avatars/
        """
        print("[INFO] Import de l'avatar...")
        
        # Chercher avatar.glb ou default.glb
        avatar_path = self.avatars_dir / "avatar.glb"
        if not avatar_path.exists():
            avatar_path = self.avatars_dir / "default.glb"
        
        if not avatar_path.exists():
            raise FileNotFoundError(f"[ERROR] Avatar introuvable dans {self.avatars_dir}")
        
        print(f"[INFO] Import avatar : {avatar_path.name}")
        bpy.ops.import_scene.gltf(filepath=str(avatar_path))
        
        # Trouver l'armature
        for obj in bpy.context.selected_objects:
            if obj.type == 'ARMATURE':
                self.armature = obj
                obj.name = "EXO_Avatar_Armature"
                print(f"[SUCCESS] Armature trouvée : {obj.name}")
                break
        
        if not self.armature:
            raise RuntimeError("[ERROR] Aucune armature trouvée dans l'avatar")
    
    def inject_mocap(self):
        """
        INJECTION MOCAP : Transfert animation .glb externe vers avatar
        """
        print("[INJECTION MOCAP] Début du transfert d'animation...")
        
        # Chemin animation
        anim_path = self.animations_dir / "mission_anim.glb"
        if not anim_path.exists():
            raise FileNotFoundError(f"[ERROR] Animation introuvable : {anim_path}")
        
        print(f"[INJECTION MOCAP] Chargement animation : {anim_path.name}")
        
        # Sauvegarder la sélection actuelle
        old_selection = list(bpy.context.selected_objects)
        old_active = bpy.context.active_object
        
        # Importer l'animation (sans ajouter à la scène visible)
        # On importe dans une collection temporaire
        temp_collection = bpy.data.collections.new("TEMP_ANIM")
        bpy.context.scene.collection.children.link(temp_collection)
        
        # Importer le GLB
        bpy.ops.import_scene.gltf(filepath=str(anim_path))
        
        # Trouver l'armature importée (celle avec l'animation)
        anim_armature = None
        for obj in bpy.context.selected_objects:
            if obj.type == 'ARMATURE':
                anim_armature = obj
                break
        
        if not anim_armature:
            # Nettoyer
            bpy.data.collections.remove(temp_collection)
            raise RuntimeError("[ERROR] Aucune armature trouvée dans l'animation")
        
        print(f"[INJECTION MOCAP] Armature animation trouvée : {anim_armature.name}")
        
        # RETARGETING : Copier les actions de l'armature animée vers l'avatar
        if anim_armature.animation_data and anim_armature.animation_data.action:
            source_action = anim_armature.animation_data.action
            print(f"[INJECTION MOCAP] Action source : {source_action.name}")
            
            # Créer une nouvelle action pour l'avatar
            target_action = bpy.data.actions.new(name=f"EXO_Mocap_{source_action.name}")
            
            # Copier les F-Curves (keyframes)
            for fcurve in source_action.fcurves:
                # Créer le chemin de bone correspondant
                bone_path = f'pose.bones["{fcurve.data_path.split('"')[1]}"]'
                if 'pose.bones' in fcurve.data_path:
                    bone_path = fcurve.data_path
                
                # Créer nouvelle F-Curve
                new_fcurve = target_action.fcurves.new(
                    data_path=bone_path,
                    index=fcurve.array_index
                )
                
                # Copier les keyframes
                for keyframe in fcurve.keyframe_points:
                    new_fcurve.keyframe_points.insert(
                        keyframe.co[0],
                        keyframe.co[1]
                    )
            
            # Assigner l'action à l'armature de l'avatar
            if not self.armature.animation_data:
                self.armature.animation_data_create()
            self.armature.animation_data.action = target_action
            
            print(f"[SUCCESS] Animation injectée : {len(target_action.fcurves)} F-Curves")
        
        # Nettoyer : Supprimer l'armature temporaire et sa collection
        bpy.data.objects.remove(anim_armature, do_unlink=True)
        bpy.data.collections.remove(temp_collection)
        
        # Restaurer la sélection
        bpy.context.view_layer.objects.active = old_active
        for obj in old_selection:
            obj.select_set(True)
        
        print("[SUCCESS] Injection MoCap terminée")
    
    def import_props(self):
        """
        ARSENAL SYSTEM : Import dynamique des Props depuis 02_ASSETS/Props/
        Basé sur prop_id dans mission.json
        
        SÉCURITÉ LINGUISTIQUE : Vérifie la nomenclature anglaise
        - Cherche {prop_id}.glb dans 02_ASSETS/Props/
        - Respecte la nomenclature anglaise (lowercase, underscore)
        """
        print("[ARSENAL SYSTEM] Import des Props...")
        
        if not self.mission_data:
            print("[WARNING] Mission data non chargée, pas de Props à importer")
            return
        
        # Extraire la liste des prop_id depuis JSON
        prop_ids = self.mission_data.get("prop_id", [])
        if not prop_ids:
            print("[INFO] Aucun prop_id dans mission.json")
            return
        
        if not isinstance(prop_ids, list):
            prop_ids = [prop_ids]
        
        print(f"[ARSENAL SYSTEM] {len(prop_ids)} Prop(s) à importer")
        
        imported_props = []
        for prop_id in prop_ids:
            # SÉCURITÉ LINGUISTIQUE : Normaliser prop_id (nomenclature anglaise)
            # Convertir en lowercase et remplacer espaces par underscore
            normalized_prop_id = str(prop_id).lower().replace(" ", "_").replace("-", "_")
            
            # Chercher le fichier .glb correspondant (nomenclature anglaise)
            prop_path = self.props_dir / f"{normalized_prop_id}.glb"
            
            # Fallback : Essayer avec le prop_id original si normalisé introuvable
            if not prop_path.exists():
                prop_path_original = self.props_dir / f"{prop_id}.glb"
                if prop_path_original.exists():
                    prop_path = prop_path_original
                    print(f"[INFO] Prop trouvé avec nom original : {prop_id}.glb")
                else:
                    print(f"[WARNING] Prop introuvable : {normalized_prop_id}.glb (normalisé) et {prop_id}.glb (original)")
                    print(f"[INFO] Cherché dans : {self.props_dir}")
                    continue
            
            print(f"[ARSENAL SYSTEM] Import Prop : {normalized_prop_id} ({prop_path.name})")
            bpy.ops.import_scene.gltf(filepath=str(prop_path))
            
            # Renommer les objets importés
            for obj in bpy.context.selected_objects:
                obj.name = f"PROP_{normalized_prop_id}_{obj.name}"
                imported_props.append(obj)
        
        print(f"[SUCCESS] {len(imported_props)} Prop(s) importé(s)")
        return imported_props
    
    def setup_camera(self):
        """
        DIRECTOR ENGINE : Configuration caméra selon camera_template
        Templates disponibles : POV, DRAMA, ACTION
        """
        print(f"[DIRECTOR ENGINE] Configuration caméra : {self.camera_template}")
        
        # Créer la caméra
        bpy.ops.object.camera_add()
        self.camera = bpy.context.active_object
        self.camera.name = "EXO_Camera"
        
        # Appliquer le template
        if self.camera_template.upper() == "POV":
            # Point of View : Proche, angle légèrement bas
            self.camera.location = (0, -5, 1.6)
            self.camera.rotation_euler = (1.4, 0, 0)
            self.camera.data.lens = 35
            print("[CAMERA] Template POV appliqué")
        
        elif self.camera_template.upper() == "DRAMA":
            # Drama : Angle plus bas, distance moyenne
            self.camera.location = (0, -8, 1.2)
            self.camera.rotation_euler = (1.5, 0, 0)
            self.camera.data.lens = 50
            print("[CAMERA] Template DRAMA appliqué")
        
        elif self.camera_template.upper() == "ACTION":
            # Action : Angle dynamique, distance variable
            self.camera.location = (2, -6, 2)
            self.camera.rotation_euler = (1.3, 0, 0.2)
            self.camera.data.lens = 28
            print("[CAMERA] Template ACTION appliqué")
        
        else:
            # Default : POV
            self.camera.location = (0, -5, 1.6)
            self.camera.rotation_euler = (1.4, 0, 0)
            self.camera.data.lens = 35
            print("[CAMERA] Template DEFAULT (POV) appliqué")
        
        # Définir comme caméra active
        bpy.context.scene.camera = self.camera
        print("[SUCCESS] Caméra configurée")
    
    def render_preview(self):
        """
        Mode Semi-Auto : Génère PREVIEW_RENDER.png
        """
        print("[PREVIEW] Génération PREVIEW_RENDER.png...")
        
        scene = bpy.context.scene
        
        # Rendre une seule frame (frame 1)
        scene.frame_set(1)
        
        # Chemin de sortie
        preview_path = self.OUTPUT_DIR / "PREVIEW_RENDER.png"
        
        # Configurer le rendu
        scene.render.filepath = str(preview_path)
        scene.render.image_settings.file_format = 'PNG'
        
        # Rendre
        bpy.ops.render.render(write_still=True)
        
        print(f"[SUCCESS] Preview généré : {preview_path}")
        return preview_path
    
    def render_final(self):
        """
        Rendu final vidéo (si pas en mode preview)
        """
        if self.preview_only:
            print("[INFO] Mode preview uniquement, pas de rendu final")
            return
        
        print("[RENDU FINAL] Début du rendu vidéo...")
        
        scene = bpy.context.scene
        
        # Définir la plage de frames
        scene.frame_start = 1
        scene.frame_end = 250  # Par défaut, ajustable selon animation
        
        # Chemin de sortie
        output_path = self.OUTPUT_DIR / "EXO_MISSION_FINAL.mp4"
        
        # Configurer FFmpeg
        scene.render.image_settings.file_format = 'FFMPEG'
        scene.render.ffmpeg.format = 'MPEG4'
        scene.render.ffmpeg.codec = 'H264'
        scene.render.ffmpeg.ffmpeg_preset = 'GOOD'
        scene.render.filepath = str(output_path)
        
        # Rendre
        bpy.ops.render.render(animation=True)
        
        print(f"[SUCCESS] Rendu final terminé : {output_path}")
        return output_path
    
    def forge_all(self):
        """
        Pipeline complet TERMINUS
        """
        print("=" * 80)
        print("[FORGE TERMINUS] Démarrage du pipeline complet")
        print("=" * 80)
        
        # 1. Charger mission.json
        self.load_mission_data()
        
        # 2. Configurer la scène
        self.setup_scene()
        
        # 3. Importer avatar
        self.import_avatar()
        
        # 4. Injecter MoCap
        self.inject_mocap()
        
        # 5. Importer Props (Arsenal System)
        self.import_props()
        
        # 6. Configurer caméra (Director Engine)
        self.setup_camera()
        
        # 7. Rendu Preview ou Final
        if self.preview_only:
            self.render_preview()
        else:
            self.render_preview()  # Toujours générer preview d'abord
            self.render_final()
        
        print("=" * 80)
        print("[SUCCESS] Pipeline TERMINUS terminé")
        print("=" * 80)


def main():
    """
    Point d'entrée principal
    """
    forge = EXOForgeV3()
    forge.forge_all()


if __name__ == "__main__":
    main()

