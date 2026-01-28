#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EXO_01_VALIDATOR_V3.py - Segment 01 V3 : LE VALIDATEUR
Système EXODUS V3 - CALGAR TERMINUS
Validation des munitions avant forge

PROTOCOLE CALGAR TERMINUS :
- Vérifie la présence de mission_anim.glb (animation DeepMotion)
- Vérifie la présence de mission.json (décret sémantique Gemini)
- Arrêt net si fichier manquant (erreur rouge)
"""

import json
import sys
from pathlib import Path
from typing import Dict, Optional, Tuple


class EXOValidatorV3:
    """
    Validateur V3 - Segment 01 CALGAR TERMINUS
    Vérifie l'intégrité des munitions avant forge
    """
    
    def __init__(self, drive_root: Optional[str] = None):
        """
        Initialise le validateur
        
        DOCTRINE DE L'ANCRE UNIQUE :
        - Tous les chemins sont basés sur drive_root
        - ASSETS_DIR = drive_root / "02_ASSETS" (animations)
        - DATA_DIR = drive_root / "01_BUFFER" (mission.json)
        
        Args:
            drive_root: Racine du système de fichiers (ancre unique)
        """
        # DÉTERMINATION DE LA RACINE (L'ANCRE)
        if drive_root is None:
            # DÉFAUT COLAB : /content/drive/MyDrive/EXODUS_SYSTEM
            default_colab_root = Path("/content/drive/MyDrive/EXODUS_SYSTEM")
            if default_colab_root.exists():
                drive_root = str(default_colab_root)
                print(f"[INFO] Drive Root détecté automatiquement (Colab) : {drive_root}")
            else:
                # Fallback : détection depuis le script (environnement local)
                drive_root = str(Path(__file__).parent.parent.resolve())
                print(f"[WARNING] Colab non détecté, utilisation du chemin local : {drive_root}")
        else:
            print(f"[INFO] Drive Root fourni via argument : {drive_root}")
        
        # CONSTANTES DE CHEMINS (pathlib pour compatibilité Linux)
        self.drive_root = Path(drive_root)
        self.ASSETS_DIR = self.drive_root / "02_ASSETS"
        self.DATA_DIR = self.drive_root / "01_BUFFER"
        
        # Chemins spécifiques des munitions
        self.animation_path = self.ASSETS_DIR / "Animations" / "mission_anim.glb"
        self.mission_json_path = self.DATA_DIR / "mission.json"
        
        # Création des dossiers si nécessaire
        self.ASSETS_DIR.mkdir(parents=True, exist_ok=True)
        self.DATA_DIR.mkdir(parents=True, exist_ok=True)
        (self.ASSETS_DIR / "Animations").mkdir(parents=True, exist_ok=True)
        
        print("=" * 80)
        print("[EXO VALIDATOR V3] - CALGAR TERMINUS")
        print("=" * 80)
        print(f"  RACINE (ANCRE)     : {self.drive_root}")
        print(f"  ASSETS_DIR         : {self.ASSETS_DIR}")
        print(f"  DATA_DIR           : {self.DATA_DIR}")
        print(f"  Animation GLB      : {self.animation_path}")
        print(f"  Mission JSON       : {self.mission_json_path}")
        print("=" * 80)
    
    def validate_animation(self) -> Tuple[bool, str]:
        """
        Valide la présence et l'intégrité de mission_anim.glb
        
        Returns:
            (success, message)
        """
        print(f"[VALIDATION] Vérification animation : {self.animation_path.name}")
        
        if not self.animation_path.exists():
            error_msg = f"[❌ ERREUR ROUGE] Animation manquante : {self.animation_path}"
            print(error_msg)
            return False, error_msg
        
        # Vérifier que c'est bien un fichier .glb
        if self.animation_path.suffix.lower() != '.glb':
            error_msg = f"[❌ ERREUR ROUGE] Format invalide : {self.animation_path} (attendu .glb)"
            print(error_msg)
            return False, error_msg
        
        # Vérifier la taille (doit être > 0)
        file_size = self.animation_path.stat().st_size
        if file_size == 0:
            error_msg = f"[❌ ERREUR ROUGE] Fichier vide : {self.animation_path}"
            print(error_msg)
            return False, error_msg
        
        print(f"[✅ OK] Animation validée : {file_size / 1024:.2f} KB")
        return True, "Animation OK"
    
    def validate_mission_json(self) -> Tuple[bool, str, Optional[Dict]]:
        """
        Valide la présence et l'intégrité de mission.json
        
        Returns:
            (success, message, mission_data)
        """
        print(f"[VALIDATION] Vérification mission.json : {self.mission_json_path.name}")
        
        if not self.mission_json_path.exists():
            error_msg = f"[❌ ERREUR ROUGE] Mission JSON manquant : {self.mission_json_path}"
            print(error_msg)
            return False, error_msg, None
        
        # Vérifier que c'est bien un fichier .json
        if self.mission_json_path.suffix.lower() != '.json':
            error_msg = f"[❌ ERREUR ROUGE] Format invalide : {self.mission_json_path} (attendu .json)"
            print(error_msg)
            return False, error_msg, None
        
        # Vérifier la taille (doit être > 0)
        file_size = self.mission_json_path.stat().st_size
        if file_size == 0:
            error_msg = f"[❌ ERREUR ROUGE] Fichier vide : {self.mission_json_path}"
            print(error_msg)
            return False, error_msg, None
        
        # Parser le JSON pour vérifier la syntaxe
        try:
            with open(self.mission_json_path, 'r', encoding='utf-8') as f:
                mission_data = json.load(f)
            
            # Vérifier que c'est bien un dictionnaire
            if not isinstance(mission_data, dict):
                error_msg = f"[❌ ERREUR ROUGE] JSON invalide : {self.mission_json_path} (attendu objet)"
                print(error_msg)
                return False, error_msg, None
            
            print(f"[✅ OK] Mission JSON validé : {file_size / 1024:.2f} KB")
            return True, "Mission JSON OK", mission_data
            
        except json.JSONDecodeError as e:
            error_msg = f"[❌ ERREUR ROUGE] JSON invalide : {self.mission_json_path} - {str(e)}"
            print(error_msg)
            return False, error_msg, None
        except Exception as e:
            error_msg = f"[❌ ERREUR ROUGE] Erreur lecture : {self.mission_json_path} - {str(e)}"
            print(error_msg)
            return False, error_msg, None
    
    def validate_all(self) -> bool:
        """
        Valide toutes les munitions
        
        Returns:
            True si toutes les validations passent, False sinon
        """
        print("\n" + "=" * 80)
        print("[VALIDATION COMPLÈTE] - CALGAR TERMINUS")
        print("=" * 80)
        
        # Validation animation
        anim_ok, anim_msg = self.validate_animation()
        if not anim_ok:
            print("\n" + "=" * 80)
            print("[❌ ARRÊT NET] Pipeline interrompu - Animation manquante")
            print("=" * 80)
            return False
        
        # Validation mission JSON
        json_ok, json_msg, mission_data = self.validate_mission_json()
        if not json_ok:
            print("\n" + "=" * 80)
            print("[❌ ARRÊT NET] Pipeline interrompu - Mission JSON manquant")
            print("=" * 80)
            return False
        
        # Toutes les validations passées
        print("\n" + "=" * 80)
        print("[✅ VALIDATION COMPLÈTE] Toutes les munitions sont prêtes")
        print("=" * 80)
        print(f"  Animation : {self.animation_path.name} ✅")
        print(f"  Mission JSON : {self.mission_json_path.name} ✅")
        print("=" * 80)
        
        return True


def main():
    """
    Point d'entrée principal du validateur V3
    """
    import argparse
    
    parser = argparse.ArgumentParser(description="EXO Validator V3 - CALGAR TERMINUS")
    parser.add_argument(
        "--drive-root",
        type=str,
        default=None,
        help="Racine du système de fichiers (ancre unique). Défaut: auto-détection"
    )
    args = parser.parse_args()
    
    # Créer le validateur
    validator = EXOValidatorV3(drive_root=args.drive_root)
    
    # Valider toutes les munitions
    success = validator.validate_all()
    
    # Exit code : 0 si succès, 1 si échec
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()

