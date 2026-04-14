#  Plateforme d’automatisation intelligente (Projet 50)

##  Description

Ce projet consiste à développer une plateforme d’automatisation des processus métiers intégrant de l’intelligence artificielle locale.

Le système permet :

* Automatiser des tâches répétitives
* Connecter différentes sources de données
* Générer des synthèses intelligentes via IA
* Visualiser les résultats via une interface web

---

## Architecture

n8n → PostgreSQL → Ollama (LLM local) → Streamlit

---

## Technologies utilisées

* n8n (automatisation des workflows)
* PostgreSQL (stockage)
* Ollama + Mistral (IA locale)
* Streamlit (interface web)
* Docker (déploiement)

---

##  Structure du projet

```bash
automation-ai-platform/
│
├── workflows/
├── app/
├── docker/
├── README.md
├── requirements.txt
├── .env.example
```

---

##  Installation

### 1. Docker

```bash
sudo apt install docker.io -y
```

### 2. n8n

```bash
docker run -it --rm -p 5678:5678 -v ~/.n8n:/home/node/.n8n n8nio/n8n
```

---

### 3. PostgreSQL

```bash
sudo apt install postgresql -y
```

---

### 4. Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama run mistral
```

---

### 5. Streamlit

```bash
python3 -m venv myenv
source myenv/bin/activate
pip install -r requirements.txt
streamlit run app/app.py
```

---

##  Cas d’usage

* Automatisation RH
* Génération de rapports
* Analyse de données
* Assistance intelligente

---

## État du projet

 Prototype en cours de développement

---

##  Auteur

Projet réalisé dans le cadre d’un apprentissage en automatisation et IA.

---

##  Contact

* Email : rharikasainarakotondranaivo@gmail.com

