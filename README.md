# Aakash Shahani

Software and ML engineer in Tampa, Florida. I build trading systems, machine learning models and data pipelines. Each project below is tested on real data: the matching engine on a full Nasdaq trading day, the 3D renderer against the paper it reimplements, the market-data recorder against Coinbase's own numbers. Each README also lists the mistakes I found.

[Portfolio: all nine projects running live](https://aakashshahani.vercel.app) &nbsp;|&nbsp; [LinkedIn](https://linkedin.com/in/aakash-shahani) &nbsp;|&nbsp; [aakashshahani76@gmail.com](mailto:aakashshahani76@gmail.com)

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

- **[ScholarLens](https://github.com/aakashshahani/ScholarLens)** ([live](https://scholarlens-research.vercel.app)): Agentic RAG platform that finds contradictions between research papers at macro-F1 0.79, with over 90% of LLM calls cut by a retrieval pre-filter.
- **[UrbanFlow](https://github.com/aakashshahani/urbanflow)** ([see the map](https://urbanflow-nyc.vercel.app)): Data lakehouse on AWS (Airflow, Apache Iceberg on S3, a dbt star schema, Athena and Trino), where partitioning cut bytes scanned by 97%.
- **[PokerSim](https://github.com/aakashshahani/pokersim)** ([play it](https://pokersim-ai.vercel.app)): A platform for testing AI agents under hidden information. Tool-calling LLM agents play poker and a sealed-bid auction, scored with bb/100 confidence intervals and an Elo ladder, and the auction recovers known game theory. The live table runs in your browser: the Python engine compiled to WebAssembly.
- **[TradePulse](https://github.com/aakashshahani/tradepulse)** ([watch it live](https://tradepulse-live.vercel.app)): Live Coinbase trades through Kafka and Spark Structured Streaming into OHLC candles, exactly once, proven by a mid-stream crash test.
- **[FraudGuard](https://github.com/aakashshahani/fraudguard)** ([see the trade-off](https://fraudguard-ml.vercel.app)): Fraud model on 590K IEEE-CIS transactions under a leakage-free protocol, reaching PR-AUC about 15 times the base rate, served in 2.3 ms.
- **[NewsRec](https://github.com/aakashshahani/newsrec)** ([try it](https://newsrec.vercel.app)): Cold-start news recommender whose two-tower retriever beats ID-based baselines by 0.124 AUC, served from FAISS at 1.2 ms p99, and running live in your browser.
- **[protein-binding-esm-lora](https://github.com/aakashshahani/protein-binding-esm-lora)** ([see it in 3D](https://protein-binding-sites.vercel.app)): ESM-2 fine-tuned with LoRA to predict small-molecule binding sites on proteins, within 0.034 MCC of the published method; also found 46% train-test leakage in the standard benchmark.

## Now

- **AI/ML Engineer at USF's CSSAI Lab.** Benchmarking frontier LLMs as annotators of negotiation strategy, reaching macro-F1 0.79 on 1,030 human-labeled turns, ahead of every trained baseline. Paper under review at *Computers in Human Behavior*.
- **Before that:** software engineering intern at Premium Toys, building a Python service that posts about 15,000 multi-currency transactions a month into the accounting system (still running), and machine learning research intern at USF.
- **B.S. Computer Science**, University of South Florida.
- **Open to** software, quant and trading systems, ML and data engineering roles.

## Toolbox

- **Languages:** Python, C++, CUDA, TypeScript, SQL, WGSL
- **ML:** PyTorch, Hugging Face, LoRA, scikit-learn, XGBoost, LightGBM, SHAP, CLIP, Segment Anything, FAISS
- **Systems and data:** Kafka, Spark, Airflow, dbt, Apache Iceberg, Trino, PostgreSQL and pgvector, FastAPI, Next.js, WebGPU, WebAssembly
- **Infrastructure:** AWS, Terraform, Docker, GitHub Actions, Prometheus and Grafana

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/aakashshahani/aakashshahani/output/github-snake-dark.svg">
  <img alt="A snake eating my GitHub contribution graph" src="https://raw.githubusercontent.com/aakashshahani/aakashshahani/output/github-snake.svg">
</picture>
