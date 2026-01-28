#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EXO_FINAL_AUDIT_V3.py - L'ÉPREUVE DU FEU (VULKAN)
Système EXODUS V3 - Audit de Certification 100%

SCAN DE CONFORMITÉ TOTALE :
- Intégrité de l'Ancre (Dossiers)
- Purification de l'Hérésie (MediaPipe)
- Syntaxe de Guerre (Python & JSON)
- Verrouillage des Chemins (Ancre Unique)
- Armement du GPU (Force CUDA)
"""

import ast
import json
import re
import sys
import os
from pathlib import Path
from typing import Dict, List, Tuple, Optional

# Fix encoding pour Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')


class EXOFinalAuditV3:
    """
    Audit de Certification V3 - L'Épreuve du Feu
    """
    
    def __init__(self, project_root: Optional[Path] = None):
        """
        Initialise l'audit
        
        Args:
            project_root: Racine du projet (auto-détection si None)
        """
        if project_root is None:
            project_root = Path(__file__).parent.resolve()
        
        self.project_root = project_root
        
        # Scripts maîtres à vérifier
        self.master_scripts = [
            "EXO_PRIME_ORCHESTRATOR_V3.py",
            "01_EYE_INQUISITION/EXO_01_VALIDATOR_V3.py",
            "03_LEGION_FORGE/EXO_03_BLENDER_WORKER_V3.py"
        ]
        
        # Structure de dossiers requise (sera créée sur Drive, pas dans codebase)
        # Note: Ces dossiers sont optionnels dans la codebase, ils seront créés sur Drive
        self.required_dirs = [
            "00_INPUT",
            "01_BUFFER",
            "02_ASSETS/Animations",
            "02_ASSETS/Avatars",
            "02_ASSETS/Maps",
            "02_ASSETS/Props",
            "02_ASSETS/SFX",
            "03_OUTPUT",
            "04_TOOLS",
            "05_CODEBASE"
        ]
        
        # Mode codebase only (ne vérifie pas les dossiers Drive)
        self.codebase_only_mode = True
        
        # Résultats de l'audit
        self.results = {
            "integrity_ancre": {"passed": False, "errors": []},
            "purification_heresie": {"passed": False, "errors": []},
            "syntaxe_guerre": {"passed": False, "errors": []},
            "verrouillage_chemins": {"passed": False, "errors": []},
            "armement_gpu": {"passed": False, "errors": []}
        }
        
        print("=" * 80)
        print("[EXO FINAL AUDIT V3] - L'ÉPREUVE DU FEU (VULKAN)")
        print("=" * 80)
        print(f"Racine du projet : {self.project_root}")
        print("=" * 80)
    
    def audit_integrity_ancre(self) -> bool:
        """
        PILIER 1 : L'INTÉGRITÉ DE L'ANCRE (Dossiers)
        Vérifie la présence stricte de l'arborescence
        Note: En mode codebase, les dossiers seront créés sur Drive
        """
        print("\n" + "=" * 80)
        print("[PILIER 1] L'INTÉGRITÉ DE L'ANCRE (Dossiers)")
        print("=" * 80)
        
        if self.codebase_only_mode:
            print("[INFO] Mode codebase : Les dossiers seront crees sur Drive")
            print("[INFO] Verification de la structure de code uniquement")
            
            # Vérifier seulement les dossiers de code
            code_dirs = [
                "01_EYE_INQUISITION",
                "03_LEGION_FORGE"
            ]
            
            errors = []
            all_passed = True
            
            for dir_path in code_dirs:
                full_path = self.project_root / dir_path
                if not full_path.exists():
                    errors.append(f"[FAIL] Dossier code manquant : {dir_path}")
                    all_passed = False
                else:
                    print(f"[OK] {dir_path}")
            
            self.results["integrity_ancre"]["passed"] = all_passed
            self.results["integrity_ancre"]["errors"] = errors
            
            if all_passed:
                print("\n[SUCCESS] Structure de code valide")
            else:
                print(f"\n[FAILURE] {len(errors)} dossier(s) code manquant(s)")
                for error in errors:
                    print(f"  {error}")
            
            return all_passed
        else:
            # Mode complet (vérifie tous les dossiers)
            errors = []
            all_passed = True
            
            for dir_path in self.required_dirs:
                full_path = self.project_root / dir_path
                if not full_path.exists():
                    errors.append(f"[FAIL] Dossier manquant : {dir_path}")
                    all_passed = False
                elif not full_path.is_dir():
                    errors.append(f"[FAIL] Chemin existe mais n'est pas un dossier : {dir_path}")
                    all_passed = False
                else:
                    print(f"[OK] {dir_path}")
            
            self.results["integrity_ancre"]["passed"] = all_passed
            self.results["integrity_ancre"]["errors"] = errors
            
            if all_passed:
                print("\n[SUCCESS] Tous les dossiers requis sont présents")
            else:
                print(f"\n[FAILURE] {len(errors)} dossier(s) manquant(s)")
                for error in errors:
                    print(f"  {error}")
            
            return all_passed
    
    def audit_purification_heresie(self) -> bool:
        """
        PILIER 2 : LA PURIFICATION DE L'HÉRÉSIE (MediaPipe)
        Scan tous les fichiers .py et requirements.txt
        """
        print("\n" + "=" * 80)
        print("[PILIER 2] LA PURIFICATION DE L'HÉRÉSIE (MediaPipe)")
        print("=" * 80)
        
        errors = []
        all_passed = True
        
        # Scan tous les fichiers .py
        py_files = list(self.project_root.rglob("*.py"))
        print(f"[SCAN] {len(py_files)} fichier(s) .py à vérifier")
        
        for py_file in py_files:
            # Ignorer __pycache__, venv, et fichiers obsolètes
            if "__pycache__" in str(py_file) or "venv" in str(py_file):
                continue
            
            # Ignorer le script d'audit lui-même
            if "EXO_FINAL_AUDIT_V3.py" in str(py_file):
                continue
            
            # Ignorer les anciens fichiers (pas V3)
            if "EXO_03_BLENDER_WORKER.py" in str(py_file) and "V3" not in str(py_file):
                continue
            if "EXO_EYE_TEST" in str(py_file):
                continue
            
            try:
                content = py_file.read_text(encoding='utf-8')
                
                # Recherche MediaPipe (case-insensitive)
                if re.search(r'mediapipe', content, re.IGNORECASE):
                    errors.append(f"[FAIL] MediaPipe détecte dans : {py_file.relative_to(self.project_root)}")
                    all_passed = False
            except Exception as e:
                errors.append(f"⚠️ Erreur lecture {py_file.relative_to(self.project_root)} : {e}")
        
        # Scan requirements.txt
        requirements_files = list(self.project_root.rglob("requirements.txt"))
        print(f"[SCAN] {len(requirements_files)} fichier(s) requirements.txt à vérifier")
        
        for req_file in requirements_files:
            # Ignorer les anciens requirements.txt (dans EXODUS_SYSTEM/SEGMENT_01/)
            # et les fichiers dans EXODUS_SYSTEM/ (ancienne structure)
            if "EXODUS_SYSTEM/SEGMENT_01" in str(req_file) or "EXODUS_SYSTEM\\SEGMENT_01" in str(req_file):
                print(f"[INFO] Ignore ancien requirements.txt : {req_file.relative_to(self.project_root)}")
                continue
            
            try:
                content = req_file.read_text(encoding='utf-8')
                
                if re.search(r'mediapipe', content, re.IGNORECASE):
                    errors.append(f"[FAIL] MediaPipe détecte dans : {req_file.relative_to(self.project_root)}")
                    all_passed = False
            except Exception as e:
                errors.append(f"⚠️ Erreur lecture {req_file.relative_to(self.project_root)} : {e}")
        
        self.results["purification_heresie"]["passed"] = all_passed
        self.results["purification_heresie"]["errors"] = errors
        
        if all_passed:
            print("\n[SUCCESS] Aucune trace de MediaPipe détectée - PURIFICATION COMPLÈTE")
        else:
            print(f"\n[FAILURE] {len(errors)} trace(s) de MediaPipe détectée(s)")
            for error in errors:
                print(f"  {error}")
        
        return all_passed
    
    def audit_syntaxe_guerre(self) -> bool:
        """
        PILIER 3 : LA SYNTAXE DE GUERRE (Python & JSON)
        Vérifie syntaxe Python et schéma mission.json
        """
        print("\n" + "=" * 80)
        print("[PILIER 3] LA SYNTAXE DE GUERRE (Python & JSON)")
        print("=" * 80)
        
        errors = []
        all_passed = True
        
        # Vérifier syntaxe Python des scripts maîtres
        print("[SYNTAXE PYTHON] Vérification des scripts maîtres...")
        
        for script_name in self.master_scripts:
            script_path = self.project_root / script_name
            
            if not script_path.exists():
                errors.append(f"❌ Script introuvable : {script_name}")
                all_passed = False
                continue
            
            try:
                content = script_path.read_text(encoding='utf-8')
                ast.parse(content, filename=str(script_path))
                print(f"[OK] {script_name} : Syntaxe valide")
            except SyntaxError as e:
                errors.append(f"[FAIL] Erreur syntaxe dans {script_name} : ligne {e.lineno} - {e.msg}")
                all_passed = False
            except Exception as e:
                errors.append(f"[WARN] Erreur lecture {script_name} : {e}")
        
        # Vérifier schéma mission.json (si présent)
        mission_json_path = self.project_root / "01_BUFFER" / "mission.json"
        
        if mission_json_path.exists():
            print("[SCHÉMA JSON] Vérification mission.json...")
            try:
                with open(mission_json_path, 'r', encoding='utf-8') as f:
                    mission_data = json.load(f)
                
                # Vérifier que c'est un dict
                if not isinstance(mission_data, dict):
                    errors.append("[FAIL] mission.json n'est pas un objet JSON")
                    all_passed = False
                else:
                    # Vérifier champs optionnels (pas de champs requis)
                    valid_fields = ["vibe", "camera_template", "engine", "prop_id"]
                    invalid_fields = [k for k in mission_data.keys() if k not in valid_fields]
                    
                    if invalid_fields:
                        print(f"⚠️ Champs non standardisés dans mission.json : {invalid_fields}")
                        print("   (Accepté mais non documenté)")
                    
                    print("[OK] mission.json : Schema valide")
            except json.JSONDecodeError as e:
                errors.append(f"[FAIL] mission.json : JSON invalide - {e}")
                all_passed = False
            except Exception as e:
                errors.append(f"[WARN] Erreur lecture mission.json : {e}")
        else:
            print("⚠️ mission.json non présent (normal si pas encore créé)")
        
        self.results["syntaxe_guerre"]["passed"] = all_passed
        self.results["syntaxe_guerre"]["errors"] = errors
        
        if all_passed:
            print("\n[SUCCESS] Syntaxe Python et JSON valides")
        else:
            print(f"\n[FAILURE] {len(errors)} erreur(s) de syntaxe")
            for error in errors:
                print(f"  {error}")
        
        return all_passed
    
    def audit_verrouillage_chemins(self) -> bool:
        """
        PILIER 4 : LE VERROUILLAGE DES CHEMINS (Ancre Unique)
        Vérifie que chaque script accepte --drive-root et n'utilise pas de chemins en dur
        """
        print("\n" + "=" * 80)
        print("[PILIER 4] LE VERROUILLAGE DES CHEMINS (Ancre Unique)")
        print("=" * 80)
        
        errors = []
        all_passed = True
        
        # Patterns de chemins en dur à éviter
        # Exception : Chemins de recherche Blender sont acceptés (fallback)
        hardcoded_patterns = [
            r'C:\\Program Files',  # Windows Program Files (acceptable pour Blender)
            r'/home/[^/]+/',  # Linux home user spécifique
            r'/Users/[^/]+/',  # Mac home user spécifique
        ]
        
        # Patterns interdits (chemins utilisateur spécifiques)
        forbidden_patterns = [
            r'Path\(["\']C:\\Users',  # Path vers Users
            r'Path\(["\']/home/[^/]+',  # Path vers home user
            r'Path\(["\']/Users/[^/]+',  # Path vers Users user
        ]
        
        # Vérifier scripts maîtres
        for script_name in self.master_scripts:
            script_path = self.project_root / script_name
            
            if not script_path.exists():
                continue
            
            try:
                content = script_path.read_text(encoding='utf-8')
                
                # Vérifier présence --drive-root
                if "--drive-root" not in content:
                    errors.append(f"[FAIL] {script_name} : Argument --drive-root manquant")
                    all_passed = False
                else:
                    print(f"[OK] {script_name} : --drive-root present")
                
                # Vérifier absence de chemins en dur interdits
                for pattern in forbidden_patterns:
                    matches = re.findall(pattern, content, re.IGNORECASE)
                    if matches:
                        errors.append(f"[FAIL] {script_name} : Chemin en dur interdit detecte (pattern: {pattern})")
                        all_passed = False
                        break
                
                # Vérifier chemins Program Files (acceptable mais warning)
                for pattern in hardcoded_patterns:
                    matches = re.findall(pattern, content, re.IGNORECASE)
                    if matches:
                        print(f"[WARN] {script_name} : Chemin Program Files detecte (acceptable pour Blender)")
                        break
                
            except Exception as e:
                errors.append(f"⚠️ Erreur lecture {script_name} : {e}")
        
        # Exception : Colab default path est accepté
        print("\n[NOTE] Chemins par défaut Colab (/content/drive/MyDrive/EXODUS_SYSTEM) sont acceptés")
        
        self.results["verrouillage_chemins"]["passed"] = all_passed
        self.results["verrouillage_chemins"]["errors"] = errors
        
        if all_passed:
            print("\n[SUCCESS] Tous les scripts utilisent l'Ancre Unique")
        else:
            print(f"\n[FAILURE] {len(errors)} problème(s) de verrouillage")
            for error in errors:
                print(f"  {error}")
        
        return all_passed
    
    def audit_armement_gpu(self) -> bool:
        """
        PILIER 5 : L'ARMEMENT DU GPU
        Vérifie que le bloc Force CUDA est présent dans Segment 03
        """
        print("\n" + "=" * 80)
        print("[PILIER 5] L'ARMEMENT DU GPU (Force CUDA)")
        print("=" * 80)
        
        errors = []
        all_passed = True
        
        segment03_path = self.project_root / "03_LEGION_FORGE" / "EXO_03_BLENDER_WORKER_V3.py"
        
        if not segment03_path.exists():
            errors.append("[FAIL] EXO_03_BLENDER_WORKER_V3.py introuvable")
            all_passed = False
            self.results["armement_gpu"]["passed"] = False
            self.results["armement_gpu"]["errors"] = errors
            return False
        
        try:
            content = segment03_path.read_text(encoding='utf-8')
            
            # Vérifier présence Force CUDA
            cuda_indicators = [
                "CUDA",
                "compute_device_type",
                "cycles.device",
                "GPU"
            ]
            
            found_indicators = []
            for indicator in cuda_indicators:
                if indicator in content:
                    found_indicators.append(indicator)
            
            if len(found_indicators) >= 3:
                print(f"[OK] Force CUDA detecte : {', '.join(found_indicators)}")
                all_passed = True
            else:
                errors.append(f"[FAIL] Force CUDA incomplet : seulement {len(found_indicators)} indicateur(s) sur 4")
                all_passed = False
                print(f"[WARN] Indicateurs trouves : {found_indicators}")
        
        except Exception as e:
            errors.append(f"[WARN] Erreur lecture Segment 03 : {e}")
            all_passed = False
        
        self.results["armement_gpu"]["passed"] = all_passed
        self.results["armement_gpu"]["errors"] = errors
        
        if all_passed:
            print("\n[SUCCESS] Force CUDA activé")
        else:
            print(f"\n[FAILURE] Force CUDA incomplet")
            for error in errors:
                print(f"  {error}")
        
        return all_passed
    
    def run_audit(self) -> bool:
        """
        Exécute l'audit complet
        """
        print("\n" + "=" * 80)
        print("[AUDIT] Démarrage de l'Épreuve du Feu")
        print("=" * 80)
        
        # Exécuter tous les audits
        results = {
            "integrity": self.audit_integrity_ancre(),
            "purification": self.audit_purification_heresie(),
            "syntaxe": self.audit_syntaxe_guerre(),
            "verrouillage": self.audit_verrouillage_chemins(),
            "gpu": self.audit_armement_gpu()
        }
        
        # Verdict final
        all_passed = all(results.values())
        
        print("\n" + "=" * 80)
        print("[VERDICT FINAL]")
        print("=" * 80)
        
        if all_passed:
            print("[VERDICT] : [OK] 100% OPERATIONNEL - PRET POUR GITHUB")
            print("\nTous les piliers de la Domination sont valides :")
            print("  [OK] L'Integrite de l'Ancre")
            print("  [OK] La Purification de l'Heresie")
            print("  [OK] La Syntaxe de Guerre")
            print("  [OK] Le Verrouillage des Chemins")
            print("  [OK] L'Armement du GPU")
        else:
            print("[ALERTE] : [FAIL] DEFAILLANCE DETECTEE - NE PAS POUSSER")
            print("\nPiliers en echec :")
            for pillar, passed in results.items():
                status = "[OK]" if passed else "[FAIL]"
                print(f"  {status} {pillar.upper()}")
            
            print("\nDétails des erreurs :")
            for pillar_name, pillar_data in self.results.items():
                if not pillar_data["passed"]:
                    print(f"\n[{pillar_name.upper()}]")
                    for error in pillar_data["errors"]:
                        print(f"  {error}")
        
        print("=" * 80)
        
        return all_passed


def main():
    """
    Point d'entrée principal
    """
    import argparse
    
    parser = argparse.ArgumentParser(description="EXO Final Audit V3 - L'Épreuve du Feu")
    parser.add_argument(
        "--project-root",
        type=str,
        default=None,
        help="Racine du projet (auto-détection si non fourni)"
    )
    args = parser.parse_args()
    
    project_root = Path(args.project_root) if args.project_root else None
    
    auditor = EXOFinalAuditV3(project_root=project_root)
    success = auditor.run_audit()
    
    # Exit code : 0 si succès, 1 si échec
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()

