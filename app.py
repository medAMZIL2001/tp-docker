
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mohammed Amzil | AI & Data Engineer</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            scroll-behavior: smooth;
        }

        body {
            font-family: 'Segoe UI', Arial, sans-serif;
            background: #080e1c;
            color: #e2e8f0;
            line-height: 1.7;
        }

        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 20px 8%;
            background: #0f172a;
            border-bottom: 1px solid #1e293b;
            flex-wrap: wrap;
            gap: 15px;
        }

        .logo {
            color: #38bdf8;
            font-size: 24px;
            font-weight: bold;
        }

        nav a {
            color: #cbd5e1;
            text-decoration: none;
            margin-left: 20px;
        }

        nav a:hover {
            color: #38bdf8;
        }

        .hero {
            min-height: 85vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            padding: 60px 20px;
            background: radial-gradient(
                ellipse at top, #142b49, #080e1c 70%
            );
        }

        .avatar {
            width: 110px;
            height: 110px;
            border-radius: 50%;
            background: linear-gradient(135deg, #38bdf8, #6366f1);
            display: grid;
            place-items: center;
            font-size: 38px;
            font-weight: bold;
            color: white;
            margin-bottom: 25px;
            box-shadow: 0 0 40px #38bdf833;
        }

        .status {
            color: #4ade80;
            background: #4ade8012;
            border: 1px solid #4ade8040;
            padding: 6px 18px;
            border-radius: 30px;
            font-size: 13px;
            margin-bottom: 20px;
        }

        h1 {
            font-size: clamp(35px, 6vw, 65px);
            color: white;
            line-height: 1.2;
        }

        .hero h2 {
            color: #38bdf8;
            font-size: clamp(18px, 3vw, 28px);
            margin: 15px 0;
        }

        .hero p {
            max-width: 650px;
            color: #94a3b8;
            margin-bottom: 30px;
        }

        .buttons {
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
            justify-content: center;
        }

        .btn {
            display: inline-block;
            padding: 12px 25px;
            border-radius: 8px;
            text-decoration: none;
            font-weight: 600;
            transition: 0.3s;
        }

        .primary {
            background: #38bdf8;
            color: #080e1c;
        }

        .secondary {
            border: 1px solid #38bdf8;
            color: #38bdf8;
        }

        .btn:hover {
            transform: translateY(-3px);
            box-shadow: 0 5px 25px #38bdf830;
        }

        section {
            max-width: 1200px;
            margin: auto;
            padding: 70px 25px;
        }

        .section-label {
            color: #38bdf8;
            font-size: 13px;
            letter-spacing: 3px;
            text-transform: uppercase;
        }

        .section-title {
            color: white;
            font-size: 32px;
            margin: 8px 0 30px;
        }

        .grid {
            display: grid;
            grid-template-columns:
                repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
        }

        .card {
            background: #111c30;
            border: 1px solid #24334b;
            border-radius: 14px;
            padding: 25px;
            transition: 0.3s;
        }

        .card:hover {
            transform: translateY(-5px);
            border-color: #38bdf8;
        }

        .card h3 {
            color: #38bdf8;
            margin-bottom: 12px;
        }

        .card p {
            color: #94a3b8;
            font-size: 14px;
        }

        .tags {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin-top: 18px;
        }

        .tag {
            color: #7dd3fc;
            background: #38bdf812;
            border: 1px solid #38bdf825;
            padding: 5px 12px;
            border-radius: 6px;
            font-size: 12px;
        }

        .experience {
            border-left: 3px solid #38bdf8;
            padding: 25px;
            background: #111c30;
            border-radius: 0 12px 12px 0;
        }

        .experience h3 {
            color: white;
            font-size: 22px;
        }

        .experience h4 {
            color: #38bdf8;
            margin: 8px 0;
        }

        .experience p {
            color: #94a3b8;
        }

        .contact {
            text-align: center;
        }

        .contact p {
            color: #94a3b8;
            margin-bottom: 25px;
        }

        footer {
            text-align: center;
            padding: 25px;
            background: #0f172a;
            border-top: 1px solid #1e293b;
            color: #64748b;
            font-size: 14px;
        }

        @media (max-width: 600px) {
            nav {
                justify-content: center;
            }

            nav a {
                margin: 0 8px;
                font-size: 13px;
            }

            section {
                padding: 40px 20px;
            }
        }
    </style>
</head>

<body>

    <nav>
        <div class="logo">MA.dev</div>

        <div>
            <a href="#about">À propos</a>
            <a href="#skills">Compétences</a>
            <a href="#experience">Expérience</a>
            <a href="#projects">Projets</a>
            <a href="#contact">Contact</a>
        </div>
    </nav>

    <header class="hero">

        <div class="avatar">MA</div>

        <div class="status">
            ● Disponible pour un stage PFE - Février 2027
        </div>

        <h1>Mohammed Amzil</h1>

        <h2>AI Engineer & Data Engineer</h2>

        <p>
            Élève ingénieur en intelligence artificielle à l'ENIAD,
            passionné par le Machine Learning, les agents IA,
            les systèmes RAG et l'ingénierie des données.
        </p>

        <div class="buttons">
            <a class="btn primary" href="#projects">
                Découvrir mes projets
            </a>

            <a class="btn secondary"
               href="https://www.linkedin.com/in/mohammed-amzil-489a31177/"
               target="_blank" rel="noopener noreferrer">
                LinkedIn
            </a>
        </div>

    </header>

    <section id="about">

        <span class="section-label">01 / Présentation</span>

        <h2 class="section-title">À propos de moi</h2>

        <div class="card">
            <p>
                Étudiant en troisième année du cycle ingénieur
                à l'École Nationale de l'Intelligence Artificielle
                et du Digital (ENIAD), je m'intéresse à la conception
                de solutions intelligentes, à l'exploitation des
                données et au déploiement d'applications IA.
                Mon objectif est de développer des solutions
                performantes répondant à des problématiques réelles.
            </p>
        </div>

    </section>

    <section id="skills">

        <span class="section-label">02 / Technologies</span>

        <h2 class="section-title">Compétences techniques</h2>

        <div class="grid">

            <div class="card">
                <h3>Intelligence Artificielle</h3>

                <div class="tags">
                    <span class="tag">Machine Learning</span>
                    <span class="tag">Deep Learning</span>
                    <span class="tag">NLP</span>
                    <span class="tag">Computer Vision</span>
                    <span class="tag">Scikit-learn</span>
                    <span class="tag">Transformers</span>
                </div>
            </div>

            <div class="card">
                <h3>Generative AI</h3>

                <div class="tags">
                    <span class="tag">LLM</span>
                    <span class="tag">RAG</span>
                    <span class="tag">LangChain</span>
                    <span class="tag">LangGraph</span>
                    <span class="tag">AI Agents</span>
                    <span class="tag">ChromaDB</span>
                </div>
            </div>

            <div class="card">
                <h3>Data Engineering</h3>

                <div class="tags">
                    <span class="tag">Python</span>
                    <span class="tag">SQL</span>
                    <span class="tag">ETL</span>
                    <span class="tag">Hadoop</span>
                    <span class="tag">PostgreSQL</span>
                    <span class="tag">Power BI</span>
                </div>
            </div>

            <div class="card">
                <h3>DevOps & Développement</h3>

                <div class="tags">
                    <span class="tag">Docker</span>
                    <span class="tag">Git</span>
                    <span class="tag">GitHub Actions</span>
                    <span class="tag">CI/CD</span>
                    <span class="tag">FastAPI</span>
                    <span class="tag">React</span>
                    <span class="tag">Linux</span>
                </div>
            </div>

        </div>

    </section>

    <section id="experience">

        <span class="section-label">03 / Parcours professionnel</span>

        <h2 class="section-title">Expérience professionnelle</h2>

        <div class="experience">

            <h3>Stage en Intelligence Artificielle</h3>

            <h4>Projet GSM-R — ONCF / Huawei</h4>

            <p>
                Développement d'un système intelligent intégrant
                un assistant IA pour optimiser le réseau GSM-R,
                faciliter le handover et limiter les arrêts
                imprévus et les retards des TGV.
            </p>

            <div class="tags">
                <span class="tag">Python</span>
                <span class="tag">LangChain</span>
                <span class="tag">LangGraph</span>
                <span class="tag">FastAPI</span>
                <span class="tag">React</span>
                <span class="tag">SQLite</span>
            </div>

        </div>

    </section>

    <section id="projects">

        <span class="section-label">04 / Réalisations</span>

        <h2 class="section-title">Mes projets</h2>

        <div class="grid">

            <div class="card">

                <h3>SoukBid AI</h3>

                <p>
                    Projet personnel en développement :
                    plateforme intelligente d'analyse des
                    appels d'offres publics marocains.
                </p>

                <div class="tags">
                    <span class="tag">RAG</span>
                    <span class="tag">LLM</span>
                    <span class="tag">OCR</span>
                    <span class="tag">AI Agents</span>
                </div>

            </div>

            <div class="card">

                <h3>Intelligent Document Platform</h3>

                <p>
                    Plateforme de traitement intelligent des
                    documents : OCR, classification, extraction
                    d'entités et recherche sémantique.
                </p>

                <div class="tags">
                    <span class="tag">NLP</span>
                    <span class="tag">FastAPI</span>
                    <span class="tag">React</span>
                    <span class="tag">Elasticsearch</span>
                </div>

            </div>

            <div class="card">

                <h3>Business Intelligence</h3>

                <p>
                    Conception d'un entrepôt de données
                    décisionnel, intégration ETL et création
                    de tableaux de bord interactifs.
                </p>

                <div class="tags">
                    <span class="tag">Talend</span>
                    <span class="tag">SQL</span>
                    <span class="tag">Power BI</span>
                </div>

            </div>

            <div class="card">

                <h3>Bitcoin Trading Agent</h3>

                <p>
                    Développement d'un agent d'apprentissage
                    par renforcement appliqué aux séries
                    temporelles du Bitcoin.
                </p>

                <div class="tags">
                    <span class="tag">Python</span>
                    <span class="tag">RL</span>
                    <span class="tag">Time Series</span>
                </div>

            </div>

            <div class="card">

                <h3>Waste Classification</h3>

                <p>
                    Classification automatique des déchets
                    en cinq catégories à l'aide de modèles
                    de Machine Learning et Deep Learning.
                </p>

                <div class="tags">
                    <span class="tag">CNN</span>
                    <span class="tag">SVM</span>
                    <span class="tag">KNN</span>
                    <span class="tag">Streamlit</span>
                </div>

            </div>

            <div class="card">

                <h3>Docker Portfolio</h3>

                <p>
                    Portfolio web personnel développé avec
                    Flask et conteneurisé avec Docker dans
                    le cadre d'un travail pratique.
                </p>

                <div class="tags">
                    <span class="tag">Flask</span>
                    <span class="tag">HTML</span>
                    <span class="tag">CSS</span>
                    <span class="tag">Docker</span>
                </div>

            </div>

        </div>

    </section>

    <section id="contact" class="contact">

        <span class="section-label">05 / Contact</span>

        <h2 class="section-title">Travaillons ensemble</h2>

        <p>
            À la recherche d'un stage PFE en Intelligence
            Artificielle ou Data Engineering à partir
            de février 2027.
        </p>

        <div class="buttons">

            <a class="btn primary"
               href="mailto:medamzil47@gmail.com">
                Me contacter
            </a>

            <a class="btn secondary"
               href="https://www.linkedin.com/in/mohammed-amzil-489a31177/"
               target="_blank" rel="noopener noreferrer">
                Mon LinkedIn
            </a>

        </div>

    </section>

    <footer>
        © 2026 Mohammed Amzil |
        Développé avec Flask et Docker
    </footer>

</body>
</html>
"""


@app.route("/")
def portfolio():
    return render_template_string(HTML)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
