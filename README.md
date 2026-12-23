<p align="center"><img src="assets/banner.svg" alt="Aakash Shahani, software and ML engineer in Tampa, Florida, beside a dotted world map at night." width="100%"></p>

<p align="center">I build trading systems, machine learning models and data pipelines, and test each one on real data: the matching engine on a full Nasdaq trading day, the 3D renderer against the paper it reimplements, the market-data recorder against Coinbase's own numbers. Every project below runs live in your browser.</p>

<p align="center">
  <a href="https://aakashshahani.github.io"><img src="https://img.shields.io/badge/Portfolio-000000?style=for-the-badge&logo=googleearth&logoColor=5fe3c8" alt="Portfolio"></a>
  <a href="https://linkedin.com/in/aakash-shahani"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:aakashshahani76@gmail.com"><img src="https://img.shields.io/badge/Email-000000?style=for-the-badge&logo=gmail" alt="Email"></a>
</p>

## Built from scratch

<table>
<tr>
<td width="50%" valign="top">
<a href="https://tickforge-exchange.vercel.app"><img src="assets/tickforge.webp" alt="tickforge: Coinbase's bitcoin order book drawn live as a heatmap" width="100%"></a>
</td>
<td width="50%" valign="top">

### [tickforge](https://github.com/aakashshahani/tickforge)
An exchange and matching engine in C++, tested on real market data.

- **12 to 14 million orders a second** on one core, ~110 ns median, in C++20
- A full Nasdaq trading day, **368 million messages in 132 s**, without losing an order
- Live 2026 bitcoin, ether and solana order books, recorded on two feeds with failover
- Backtests that model your place in the queue, spoofing surveillance, and a backup that takes over **~10 ms** after a crash

[![Bitcoin on Coinbase right now](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.coinbase.com%2Fv2%2Fprices%2FBTC-USD%2Fspot&query=%24.data.amount&prefix=%24&label=BTC-USD%20on%20Coinbase&color=0b7285&style=flat-square&cacheSeconds=300)](https://tickforge-exchange.vercel.app/live)

**[Open the live terminal](https://tickforge-exchange.vercel.app/live)** or [trade against the bots](https://tickforge-exchange.vercel.app/play)

</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://splatforge3d.vercel.app"><img src="assets/splatforge.webp" alt="splatforge: flying through a 3D scene reconstructed from photos" width="100%"></a>
</td>
<td width="50%" valign="top">

### [splatforge](https://github.com/aakashshahani/splatforge)
3D Gaussian Splatting implemented from scratch: it reconstructs a 3D scene from photos, which you can fly through in the browser.

- Hand-written **CUDA** forward and backward kernels, checked against a PyTorch reference
- **Beats the original paper** on PSNR and SSIM on all 4 benchmark scenes, trained on a 4 GB laptop GPU
- A **WebGPU** viewer that streams 1.9 million splats into the browser
- Search the scene with words: "bookshelf" lights up the bookshelf (CLIP + Segment Anything)

**[Fly through the scenes](https://splatforge3d.vercel.app)**

</td>
</tr>
</table>

## More projects

| Project | What it does | Built with | Try it |
|---|---|---|---|
| [highwater](https://github.com/aakashshahani/highwater) | A hurricane storm-surge model for Tampa Bay that runs on your own GPU. Tuned on one storm, then run once on eight others. In the final five, Tampa Bay peaks were off by 0.11 to 0.20 m on average, against 0.54 to 0.99 m for predicting no surge | WebGPU, TypeScript, Python | [run a storm](https://highwater-brown.vercel.app) |
| [jobhunt](https://github.com/aakashshahani/jobhunt) | An MCP server that lets Claude run a job search: 4,770 postings from 31 sources in 91 s, red flags dropped with quoted evidence, and one-page resumes built only from fact-checked bullets (a rewording that adds a number is rejected before it compiles) | Python, MCP, SQLite, LaTeX | [try the guard](https://aakashshahani.github.io/work/jobhunt) |
| [ScholarLens](https://github.com/aakashshahani/ScholarLens) | Agentic RAG platform that finds contradictions between research papers; a retrieval pre-filter picks the claim pairs worth judging, 50 LLM calls per scan by default (10 papers have about 4,500 pairs) | FastAPI, Next.js, pgvector, Claude API | [live](https://scholarlens-research.vercel.app) |
| [UrbanFlow](https://github.com/aakashshahani/urbanflow) | Data lakehouse for NYC taxi trips, run locally and once on AWS, where partitioning cut bytes scanned by 97% | Airflow, dbt, Apache Iceberg, Athena, Trino, Terraform | [see the map](https://urbanflow-nyc.vercel.app) |
| [PokerSim](https://github.com/aakashshahani/pokersim) | Testing AI agents under hidden information: tool-calling LLM agents play poker and a sealed-bid auction, scored with confidence intervals and an Elo ladder | Python, LangGraph, FastAPI, Pyodide | [play it](https://pokersim-ai.vercel.app) |
| [TradePulse](https://github.com/aakashshahani/tradepulse) | Live Coinbase trades into one-minute candles; a replay after a crash cannot duplicate one, and a mid-stream kill test lost no minutes | Kafka, Spark Structured Streaming, PostgreSQL, Grafana | [watch it live](https://tradepulse-live.vercel.app) |
| [FraudGuard](https://github.com/aakashshahani/fraudguard) | Fraud model on 590K IEEE-CIS transactions under a leakage-free protocol, PR-AUC about 15 times the base rate, served in 2.3 ms | XGBoost, SHAP, FastAPI, Docker | [see the trade-off](https://fraudguard-ml.vercel.app) |
| [NewsRec](https://github.com/aakashshahani/newsrec) | Cold-start news recommender whose two-tower retriever beats ID-based baselines by 0.139 AUC, served from FAISS at 1.1 ms p99 | PyTorch, FAISS, FastAPI | [try it](https://newsrec.vercel.app) |
| [protein-binding-esm-lora](https://github.com/aakashshahani/protein-binding-esm-lora) | ESM-2 fine-tuned with LoRA to predict small-molecule binding sites, within 0.034 MCC of the published method; found 46% train-test leakage in the standard benchmark | PyTorch, ESM-2, LoRA | [see it in 3D](https://protein-binding-sites.vercel.app) |

## Now

- **AI/ML Engineer at USF's Bellini College of AI, Cybersecurity & Computing.** Benchmarking frontier LLMs as annotators of negotiation strategy, reaching macro-F1 0.79 on 1,030 human-labeled turns, ahead of every trained baseline. Paper under review at *Computers in Human Behavior*.
- **Before that:** software engineering intern at Premium Toys, building a Python service that posts about 15,000 multi-currency transactions a month into the accounting system (still running), and machine learning research intern at USF.
- **B.S. Computer Science**, University of South Florida.
- **Open to** software, quant and trading systems, ML and data engineering roles.

## Toolbox

<p>
  <img src="https://img.shields.io/badge/Python-000000?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/C%2B%2B-000000?style=for-the-badge&logo=cplusplus" alt="C++">
  <img src="https://img.shields.io/badge/CUDA-000000?style=for-the-badge&logo=nvidia" alt="CUDA">
  <img src="https://img.shields.io/badge/TypeScript-000000?style=for-the-badge&logo=typescript" alt="TypeScript">
  <img src="https://img.shields.io/badge/SQL-000000?style=for-the-badge" alt="SQL">
  <img src="https://img.shields.io/badge/WGSL-000000?style=for-the-badge" alt="WGSL">
</p>
<p>
  <img src="https://img.shields.io/badge/PyTorch-000000?style=for-the-badge&logo=pytorch" alt="PyTorch">
  <img src="https://img.shields.io/badge/Hugging%20Face-000000?style=for-the-badge&logo=huggingface" alt="Hugging Face">
  <img src="https://img.shields.io/badge/LoRA-000000?style=for-the-badge" alt="LoRA">
  <img src="https://img.shields.io/badge/scikit--learn-000000?style=for-the-badge&logo=scikitlearn" alt="scikit-learn">
  <img src="https://img.shields.io/badge/XGBoost-000000?style=for-the-badge" alt="XGBoost">
  <img src="https://img.shields.io/badge/LightGBM-000000?style=for-the-badge" alt="LightGBM">
  <img src="https://img.shields.io/badge/SHAP-000000?style=for-the-badge" alt="SHAP">
  <img src="https://img.shields.io/badge/CLIP-000000?style=for-the-badge" alt="CLIP">
  <img src="https://img.shields.io/badge/Segment%20Anything-000000?style=for-the-badge" alt="Segment Anything">
  <img src="https://img.shields.io/badge/FAISS-000000?style=for-the-badge" alt="FAISS">
</p>
<p>
  <img src="https://img.shields.io/badge/Apache%20Kafka-000000?style=for-the-badge&logo=apachekafka" alt="Apache Kafka">
  <img src="https://img.shields.io/badge/Apache%20Spark-000000?style=for-the-badge&logo=apachespark" alt="Apache Spark">
  <img src="https://img.shields.io/badge/Apache%20Airflow-000000?style=for-the-badge&logo=apacheairflow" alt="Apache Airflow">
  <img src="https://img.shields.io/badge/dbt-000000?style=for-the-badge&logo=dbt" alt="dbt">
  <img src="https://img.shields.io/badge/Apache%20Iceberg-000000?style=for-the-badge" alt="Apache Iceberg">
  <img src="https://img.shields.io/badge/Trino-000000?style=for-the-badge&logo=trino" alt="Trino">
  <img src="https://img.shields.io/badge/PostgreSQL-000000?style=for-the-badge&logo=postgresql" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/FastAPI-000000?style=for-the-badge&logo=fastapi" alt="FastAPI">
  <img src="https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs" alt="Next.js">
  <img src="https://img.shields.io/badge/WebGPU-000000?style=for-the-badge" alt="WebGPU">
  <img src="https://img.shields.io/badge/WebAssembly-000000?style=for-the-badge&logo=webassembly" alt="WebAssembly">
</p>
<p>
  <img src="https://img.shields.io/badge/AWS-000000?style=for-the-badge" alt="AWS">
  <img src="https://img.shields.io/badge/Terraform-000000?style=for-the-badge&logo=terraform" alt="Terraform">
  <img src="https://img.shields.io/badge/Docker-000000?style=for-the-badge&logo=docker" alt="Docker">
  <img src="https://img.shields.io/badge/GitHub%20Actions-000000?style=for-the-badge&logo=githubactions" alt="GitHub Actions">
  <img src="https://img.shields.io/badge/Prometheus-000000?style=for-the-badge&logo=prometheus" alt="Prometheus">
  <img src="https://img.shields.io/badge/Grafana-000000?style=for-the-badge&logo=grafana" alt="Grafana">
</p>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/aakashshahani/aakashshahani/output/github-snake-dark.svg">
  <img alt="A snake eating my GitHub contribution graph" src="https://raw.githubusercontent.com/aakashshahani/aakashshahani/output/github-snake.svg">
</picture>
