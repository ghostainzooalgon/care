#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EXO_PRIME_ORCHESTRATOR_V3.py - Orchestrateur Suprême V3 - CALGAR TERMINUS
Système EXODUS V3 - Mode Semi-Auto de Luxe

PROTOCOLE CALGAR TERMINUS :
- Segment 01 : Validation des munitions (mission_anim.glb + mission.json)
- Segment 03 : Forge TERMINUS avec PREVIEW_RENDER.png
- Mode Semi-Auto : Arrêt avant rendu final, demande validation Empereur
"""

import subprocess
import sys
import argparse
from pathlib import Path
from typing import Optional
import platform


class EXOPrimeOrchestratorV3:
    """
    Orchestrateur Suprême V3 - CALGAR TERMINUS
    Mode Semi-Auto de Luxe avec validation Empereur
    """
    
    def __init__(self, drive_root: Optional[str] = None):
        """
        Initialise l'Orchestrateur V3
        
        DOCTRINE DE L'ANCRE UNIQUE :
        - Tous les chemins basés sur drive_root
        """
        # DÉTERMINATION DE LA RACINE
        if drive_root is None:
            default_colab_root = Path("/content/drive/MyDrive/EXODUS_SYSTEM")
            if default_colab_root.exists():
                drive_root = str(default_colab_root)
                print(f"[INFO] Drive Root détecté automatiquement (Colab) : {drive_root}")
            else:
                drive_root = str(Path(__file__).parent.resolve())
                print(f"[WARNING] Colab non détecté, utilisation du chemin local : {drive_root}")
        else:
            print(f"[INFO] Drive Root fourni via argument : {drive_root}")
        
        self.drive_root = Path(drive_root)
        
        # Chemins des segments
        self.segment01_dir = Path(__file__).parent / "01_EYE_INQUISITION"
        self.segment03_dir = Path(__file__).parent / "03_LEGION_FORGE"
        
        # Scripts V3
        self.validator = self.segment01_dir / "EXO_01_VALIDATOR_V3.py"
        self.forge = self.segment03_dir / "EXO_03_BLENDER_WORKER_V3.py"
        
        # Chemins Drive
        self.ASSETS_DIR = self.drive_root / "02_ASSETS"
        self.DATA_DIR = self.drive_root / "01_BUFFER"
        self.OUTPUT_DIR = self.drive_root / "03_OUTPUT"
        
        # Preview path
        self.preview_path = self.OUTPUT_DIR / "PREVIEW_RENDER.png"
        
        print("=" * 80)
        print("[EXO ORCHESTRATOR V3] - CALGAR TERMINUS")
        print("=" * 80)
        print(f"  RACINE (ANCRE)     : {self.drive_root}")
        print(f"  Validator          : {self.validator.name}")
        print(f"  Forge              : {self.forge.name}")
        print("=" * 80)
    
    def _find_blender(self) -> Optional[Path]:
        """
        Trouve l'exécutable Blender
        """
        # Windows
        if platform.system() == "Windows":
            common_paths = [
                Path("C:/Program Files/Blender Foundation/Blender 4.0/blender.exe"),
                Path("C:/Program Files/Blender Foundation/Blender 3.6/blender.exe"),
            ]
            for path in common_paths:
                if path.exists():
                    return path
            
            try:
                result = subprocess.run(["where", "blender"], capture_output=True, text=True)
                if result.returncode == 0:
                    blender_path = Path(result.stdout.strip().split('\n')[0])
                    if blender_path.exists():
                        return blender_path
            except:
                pass
        
        # Linux/Colab
        else:
            try:
                result = subprocess.run(["which", "blender"], capture_output=True, text=True)
                if result.returncode == 0:
                    blender_path = Path(result.stdout.strip())
                    if blender_path.exists():
                        return blender_path
            except:
                pass
        
        return None
    
    def execute_segment01(self) -> bool:
        """
        SEGMENT 01 : Validation des munitions
        """
        print("=" * 80)
        print("[SEGMENT 01] Validation des munitions")
        print("=" * 80)
        
        if not self.validator.exists():
            print(f"[ERROR] Validator introuvable : {self.validator}")
            return False
        
        try:
            cmd = [
                sys.executable,
                str(self.validator),
                "--drive-root", str(self.drive_root)
            ]
            
            print(f"[INFO] Exécution : {' '.join(cmd)}")
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=60
            )
            
            if result.returncode != 0:
                print(f"[ERROR] Segment 01 échoué : {result.stderr[:200]}")
                return False
            
            print("[SUCCESS] Segment 01 terminé - Munitions validées")
            return True
            
        except Exception as e:
            print(f"[ERROR] Erreur Segment 01 : {e}")
            return False
    
    def execute_segment03_preview(self) -> bool:
        """
        SEGMENT 03 : Forge TERMINUS en mode Preview
        Génère PREVIEW_RENDER.png
        """
        print("=" * 80)
        print("[SEGMENT 03] Forge TERMINUS - Mode Preview")
        print("=" * 80)
        
        if not self.forge.exists():
            print(f"[ERROR] Forge introuvable : {self.forge}")
            return False
        
        blender_exe = self._find_blender()
        if not blender_exe:
            print("[ERROR] Blender non trouvé")
            return False
        
        try:
            cmd = [
                str(blender_exe),
                "--background",
                "--python", str(self.forge),
                "--",
                "--drive-root", str(self.drive_root),
                "--preview-only"
            ]
            
            print(f"[INFO] Exécution Blender : {blender_exe.name}...")
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=600  # 10 minutes max pour preview
            )
            
            if result.returncode != 0:
                print(f"[ERROR] Segment 03 échoué : {result.stderr[:500]}")
                return False
            
            # Vérifier que le preview a été généré
            if not self.preview_path.exists():
                print(f"[ERROR] Preview non généré : {self.preview_path}")
                return False
            
            print(f"[SUCCESS] Preview généré : {self.preview_path}")
            return True
            
        except Exception as e:
            print(f"[ERROR] Erreur Segment 03 : {e}")
            return False
    
    def execute_segment03_final(self) -> bool:
        """
        SEGMENT 03 : Forge TERMINUS - Rendu final
        """
        print("=" * 80)
        print("[SEGMENT 03] Forge TERMINUS - Rendu Final")
        print("=" * 80)
        
        blender_exe = self._find_blender()
        if not blender_exe:
            print("[ERROR] Blender non trouvé")
            return False
        
        try:
            cmd = [
                str(blender_exe),
                "--background",
                "--python", str(self.forge),
                "--",
                "--drive-root", str(self.drive_root)
            ]
            
            print(f"[INFO] Exécution Blender : {blender_exe.name}...")
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=3600  # 1 heure max pour rendu final
            )
            
            if result.returncode != 0:
                print(f"[ERROR] Segment 03 échoué : {result.stderr[:500]}")
                return False
            
            print("[SUCCESS] Rendu final terminé")
            return True
            
        except Exception as e:
            print(f"[ERROR] Erreur Segment 03 : {e}")
            return False
    
    def wait_validation(self) -> bool:
        """
        PROTOCOLE DU JUGE SOUVERAIN
        Attend la commande VALIDATE de l'Empereur
        """
        print("\n" + "=" * 80)
        print("[JUGE SOUVERAIN] Validation requise")
        print("=" * 80)
        print(f"[PREVIEW] Fichier généré : {self.preview_path}")
        print("\n[QUESTION] Valider le rendu final ?")
        print("  - Tapez 'VALIDATE' pour lancer le rendu final")
        print("  - Tapez 'ABORT' pour annuler")
        print("=" * 80)
        
        try:
            user_input = input("\nCommande Empereur : ").strip().upper()
            
            if user_input == "VALIDATE":
                print("[VALIDATION] Ordre reçu - Lancement rendu final")
                return True
            elif user_input == "ABORT":
                print("[ABORT] Mission annulée par l'Empereur")
                return False
            else:
                print(f"[WARNING] Commande invalide : {user_input}")
                print("[INFO] Utilisez 'VALIDATE' ou 'ABORT'")
                return False
                
        except (EOFError, KeyboardInterrupt):
            print("\n[ABORT] Interruption détectée - Mission annulée")
            return False
    
    def run(self):
        """
        Pipeline complet V3 - Mode Semi-Auto
        """
        print("=" * 80)
        print("EXO_PRIME_ORCHESTRATOR_V3 - CALGAR TERMINUS")
        print("Mode Semi-Auto de Luxe")
        print("=" * 80)
        
        # 1. Segment 01 : Validation
        if not self.execute_segment01():
            print("[FAILURE] Segment 01 échoué - Pipeline interrompu")
            return
        
        # 2. Segment 03 : Preview
        if not self.execute_segment03_preview():
            print("[FAILURE] Segment 03 Preview échoué - Pipeline interrompu")
            return
        
        # 3. Attendre validation Empereur
        if not self.wait_validation():
            print("[INFO] Mission annulée par l'Empereur")
            return
        
        # 4. Segment 03 : Rendu final
        if not self.execute_segment03_final():
            print("[FAILURE] Segment 03 Final échoué")
            return
        
        print("=" * 80)
        print("[SUCCESS] Pipeline TERMINUS terminé avec succès")
        print("=" * 80)


def main():
    """
    Point d'entrée principal
    """
    parser = argparse.ArgumentParser(description="EXO Orchestrator V3 - CALGAR TERMINUS")
    parser.add_argument(
        "--drive-root",
        type=str,
        default=None,
        help="Racine du système de fichiers (ancre unique)"
    )
    args = parser.parse_args()
    
    orchestrator = EXOPrimeOrchestratorV3(drive_root=args.drive_root)
    orchestrator.run()


if __name__ == "__main__":
    main()

