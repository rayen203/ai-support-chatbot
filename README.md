# AI Customer Support Chatbot  
**Support client intelligent, local & gratuit**  
*Projet réalisé par Rayen Bensalem*

---

## Démo en direct

![Démo du chatbot](demo_live.gif)

---

## Objectif

Créer un **chatbot de support client IA** pour un **site e-commerce** (ex: GreenWear), capable de :

- Répondre **instantanément** aux questions courantes  
- **Se souvenir du contexte**  
- Adopter le **ton de la marque**  
- Fonctionner **100 % localement** → **zéro coût**

---

## Fonctionnalités clés

| Fonctionnalité | Description |
|----------------|-------------|
| **RAG (Retrieval-Augmented Generation)** | Réponses basées sur une base de connaissances (FAQ) |
| **Mémoire contextuelle** | Historique de conversation conservé |
| **Ton personnalisé** | Chaleureux, professionnel, avec emojis |
| **Interface moderne** | Chat fluide avec Streamlit |
| **Zéro coût** | Aucun abonnement, API payante ou cloud |

---

## Stack Technique – 100 % GRATUIT & LOCAL

| Composant | Technologie |
|---------|-------------|
| **LLM** | `Ollama` + `Llama 3.2 3B` |
| **Framework IA** | `LangChain` |
| **Vector DB** | `Chroma` (locale) |
| **UI** | `Streamlit` |
| **Gestion dépendances** | `uv` + `pyproject.toml` |

---

## Architecture
[Utilisateur]
↓
Streamlit UI (app.py)
↓
rag_chain.py → LangChain + RAG
↓
Chroma Vector DB ← data/faq/*.txt
↓
Llama 3.2 (via Ollama)
↓
Réponse finale


---

## Exemple de conversation
Utilisateur : Les t-shirts sont-ils unisexes ?
Chatbot     : Oui, coupe confortable pour tous les genres
Utilisateur : Livrez-vous en Belgique ?
Chatbot     : Oui ! Livraison en 4 à 6 jours ouvrés, frais : 8 €.
Tu veux un code promo -10 % ?


---

## Pour le client : Pourquoi c’est puissant ?

| Avantage | Bénéfice |
|--------|--------|
| **Réduction des tickets support** | Moins de charge humaine |
| **Disponible 24/7** | Jamais en pause |
| **Mise à jour instantanée** | Modifier un `.txt` = mise à jour |
| **Zéro coût récurrent** | Pas d’API, pas de serveur |
| **Personnalisable** | Ton, FAQ, marque, couleurs |

---

## Installation (5 min)

```bash
# 1. Cloner le projet
git clone https://github.com/rayenbensalem/ai-support-chatbot.git
cd ai-support-chatbot

# 2. Télécharger le modèle IA
ollama pull llama3.2:3b

# 3. Lancer le chatbot
uv run streamlit run app.py

---


##License
Open-source – Libre de modification, redistribution et utilisation commerciale.