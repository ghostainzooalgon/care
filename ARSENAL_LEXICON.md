# ⚔️ ARSENAL_LEXICON.md - INVENTAIRE DES PROPS

> **ARSENAL SYSTEM**  
> Inventaire complet des Props disponibles pour import dynamique

---

## 📋 FORMAT DES PROPS

### Structure Fichier

Chaque Prop doit être un fichier `.glb` (glTF Binary) placé dans `02_ASSETS/Props/`.

**Format** : `{prop_id}.glb`

**Exemple** : `sword.glb`, `shield.glb`, `helmet.glb`

---

## 🗡️ PROPS DISPONIBLES

### Armes

| Prop ID | Nom Anglais | Description | Fichier |
|---------|-------------|-------------|---------|
| `sword` | Sword | Épée standard | `sword.glb` |
| `shield` | Shield | Bouclier rond | `shield.glb` |
| `axe` | Axe | Hache de combat | `axe.glb` |
| `bow` | Bow | Arc et flèches | `bow.glb` |
| `staff` | Staff | Bâton magique | `staff.glb` |

### Armure

| Prop ID | Nom Anglais | Description | Fichier |
|---------|-------------|-------------|---------|
| `helmet` | Helmet | Casque | `helmet.glb` |
| `armor` | Armor | Armure complète | `armor.glb` |
| `cape` | Cape | Cape héroïque | `cape.glb` |
| `boots` | Boots | Bottes | `boots.glb` |

### Objets

| Prop ID | Nom Anglais | Description | Fichier |
|---------|-------------|-------------|---------|
| `potion` | Potion | Potion de soin | `potion.glb` |
| `gem` | Gem | Gemme magique | `gem.glb` |
| `book` | Book | Livre ancien | `book.glb` |
| `key` | Key | Clé mystérieuse | `key.glb` |

### Environnement

| Prop ID | Nom Anglais | Description | Fichier |
|---------|-------------|-------------|---------|
| `chest` | Chest | Coffre au trésor | `chest.glb` |
| `torch` | Torch | Torche | `torch.glb` |
| `flag` | Flag | Drapeau | `flag.glb` |

---

## 📝 UTILISATION

### Dans mission.json

```json
{
  "prop_id": ["sword", "shield", "helmet"]
}
```

### Ordre d'Import

Les Props sont importés dans l'ordre de la liste `prop_id`. L'ordre peut affecter :
- La position dans la scène
- Les collisions potentielles
- Le rendu final

### Recommandations

1. **Armes d'abord** : Importer les armes avant l'armure
2. **Armure ensuite** : Importer l'armure après les armes
3. **Objets en dernier** : Importer les objets en dernier

**Exemple ordre recommandé** :
```json
{
  "prop_id": ["sword", "shield", "helmet", "armor", "potion"]
}
```

---

## 🔧 AJOUTER UN NOUVEAU PROP

### Étapes

1. **Créer le fichier** : `{prop_id}.glb`
2. **Placer dans** : `02_ASSETS/Props/{prop_id}.glb`
3. **Ajouter à l'inventaire** : Mettre à jour ce fichier
4. **Utiliser dans mission.json** : Ajouter `prop_id` à la liste

### Format Nom

- **Lowercase** : Utiliser des minuscules
- **Underscore** : Utiliser `_` pour les espaces
- **Exemple** : `magic_sword.glb` → `prop_id: "magic_sword"`

---

## 📊 STATISTIQUES

### Total Props Disponibles

- **Armes** : 5
- **Armure** : 4
- **Objets** : 4
- **Environnement** : 3
- **TOTAL** : 16 Props

---

## ⚠️ NOTES IMPORTANTES

### Compatibilité

- Tous les Props doivent être au format `.glb` (glTF Binary)
- Les Props doivent être compatibles avec Blender 4.0+
- Les Props doivent avoir une échelle raisonnable (pas trop grand/petit)

### Performance

- Limiter le nombre de Props par mission (recommandé : < 10)
- Les Props complexes peuvent ralentir le rendu
- Optimiser les Props pour le rendu (réduire polygones si nécessaire)

---

**La Voie Royale est mon guide, les 300k sont mon objectif.**

*Arsenal Lexicon généré automatiquement - Système EXODUS V3*

