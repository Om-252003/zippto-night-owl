
<div align="center">

# 🌙 Zippto Night Owl

### Late-Night Delivery Profitability Analysis

**Data Analytics | A/B Testing | Demand Forecasting | Generative AI**

An end-to-end analytics project evaluating whether midnight to 4 AM delivery operations create sustainable business value across four Indian cities.

Built with Python, Pandas, SciPy, Streamlit, Plotly and Google Gemini.

</div>

---

## 🚀 Explore the Live Applications

<table>
<tr>
<td align="center" width="50%">

### 📊 Analytics Dashboard

**Explore the business behind the numbers**

Interactive financial KPIs, city-level profitability, operational performance, experiment results and demand forecasts.

<br>

### [OPEN DASHBOARD](https://omsai-zippto-dashboard.streamlit.app/)

</td>
<td align="center" width="50%">

### 🤖 Gemini AI Chatbot

**Ask questions about the analysis**

A Gemini-powered assistant that explains project findings using a structured knowledge base built from validated analytical results.

<br>

### [OPEN AI CHATBOT](https://omsai-zippto-chatbot.streamlit.app/)

</td>
</tr>
</table>

> Both applications are hosted on Streamlit Community Cloud. If an application has been inactive, it may take a few moments to start.

## 📌 Project Overview

Launching a new delivery service creates an important business question: does increasing order volume also increase profitability?

Zippto introduced midnight to 4 AM delivery operations across Bengaluru, Mumbai, Gurugram and Hyderabad. Alongside the launch, a randomized experiment tested whether offering free delivery would encourage customers to order more frequently.

This project evaluates the launch using eight weeks of post-launch performance data, supported by historical orders, financial cost information and experiment assignments.

The analysis focuses on four questions:

1. Is there enough customer demand to justify operating overnight?
2. Are night orders profitable after accounting for operating costs?
3. Does free delivery improve customer behavior and financial performance?
4. What operational changes should management consider next?

The final output includes business analysis, statistical testing, customer segmentation, demand forecasting, an interactive dashboard, an AI chatbot and a CFO decision memo.

## 📊 Key Findings

| Business Metric | Result |
|---|---:|
| Post-launch delivered orders | 173,726 |
| Night orders | 29,343 |
| Night share of orders | 16.89% |
| Night contribution margin per order | **-₹24.36** |
| Day contribution margin per order | +₹94.88 |
| Total night contribution margin | **-₹7.15 lakh** |
| Night variable contribution before allocated fixed costs | +₹13.46 lakh |
| Allocated fixed night-operation costs | ₹20.61 lakh |
| Free-delivery experiment order lift | +14.85% |
| Change in variable contribution per assigned user | -₹12.73 |
| Forecast night orders for the next four weeks | 14,280 |

**Central finding:** Night delivery attracts meaningful demand, but its current operating structure does not generate enough contribution to cover allocated overnight fixed costs.

The analysis therefore supports selective operational improvements rather than immediate expansion across every location.

## 🏙️ City-Level Profitability

| City | Night Orders | Contribution Margin per Order | Total Contribution Margin |
|---|---:|---:|---:|
| Bengaluru | 10,070 | -₹4.69 | -₹47,252.86 |
| Mumbai | 8,973 | -₹12.34 | -₹110,717.87 |
| Gurugram | 5,239 | -₹53.49 | -₹280,221.90 |
| Hyderabad | 5,061 | -₹54.67 | -₹276,700.42 |

Gurugram records the largest total night-operation loss, while Hyderabad has the highest loss per night order.

Bengaluru is comparatively close to breaking even and offers a reasonable starting point for testing more efficient overnight operations.

## 🧪 Free-Delivery Experiment

A randomized experiment assigned 42,000 customers to control and free-delivery groups.

The treatment increased night orders per assigned user by approximately **14.85%**. A Welch's t-test found statistically significant evidence of increased order frequency.

However, variable contribution per assigned user decreased from ₹38.44 in the control group to ₹25.71 in the treatment group.

**Business interpretation:** The promotion increased order volume, but the additional activity did not compensate for its financial cost. A blanket free-delivery rollout is not supported by these results.

Statistical significance in order growth should not be confused with economic profitability.

## 📈 Demand Forecasting

Weekly night-order demand was forecast using a recent four-week moving average.

| Forecast Metric | Result |
|---|---:|
| Forecast horizon | 4 weeks |
| Expected orders per week | 3,570 |
| Total forecast orders | 14,280 |
| Validation MAPE | 2.23% |

The moving-average approach was selected after comparing simple baseline forecasting methods on a limited holdout period.

The validation covers only two held-out weeks. The forecast should therefore be treated as a short-term planning estimate, not a guarantee of future accuracy.

## 🤖 Generative AI Integration

The project includes a Gemini-powered chatbot that helps users explore the analytical findings through natural-language questions.

**Implementation approach:**

- Prepared a structured JSON knowledge base from validated project results.
- Connected the knowledge base to Google's Gemini API.
- Used instructions to encourage answers grounded in the supplied evidence.
- Built the user interface using Streamlit.
- Deployed the application with the API key stored outside the source code.

The chatbot uses knowledge-base grounding rather than a vector-database retrieval pipeline. Its answers should be checked against the underlying analysis when making business decisions.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data processing | Pandas, NumPy |
| Statistical analysis | SciPy |
| Forecasting | Moving average, baseline comparison |
| Visualization | Plotly |
| Interactive applications | Streamlit |
| Generative AI | Google Gemini API |
| Data storage | CSV, JSON, Parquet |
| Development | Google Colab, VS Code |
| Version control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

## 🗂️ Repository Structure

```text
Zippto-Night-Owl/
│
├── Notebooks/
│   ├── 01_data_profiling.ipynb
│   ├── 02_business_questions.ipynb
│   ├── 03_bonus_analysis.ipynb
│   ├── 04_chatbot.ipynb
│   └── 05_dashboard.ipynb
│
├── chatbot/
│   ├── app.py
│   └── knowledge_base.json
│
├── dashboard/
│   └── app.py
│
├── processed/
│   ├── cleaned_orders.parquet
│   ├── financial_orders.parquet
│   └── experiment_users.parquet
│
├── Report/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 🔍 Analytical Workflow

**1. Data preparation**

Profiled source datasets, standardized city names, reconciled application and legacy-system timestamps, removed duplicate order records, and handled refunds separately from delivered orders.

**2. Financial analysis**

Calculated order-level contribution margins using revenue, variable costs and allocated overnight operating costs. Compared day and night economics and investigated differences between cities.

**3. Experiment evaluation**

Compared randomized treatment and control groups using orders per assigned user, variable contribution per assigned user, statistical significance tests and confidence intervals.

**4. Customer segmentation**

Grouped customers into Day Only, Night Only and Night + Day segments to explore purchasing patterns and customer engagement.

**5. Demand forecasting**

Compared simple forecasting baselines and projected four additional weeks of night-order demand.

**6. Business applications**

Developed an interactive Streamlit dashboard and a Gemini-powered analytical chatbot.

**7. Decision reporting**

Consolidated the findings into a business report and a one-page CFO decision memo.

## 💻 Run Locally

Clone the repository:

```bash
git clone https://github.com/Om-252003/zippto-night-owl.git
cd zippto-night-owl
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the analytics dashboard:

```bash
streamlit run dashboard/app.py
```

To run the chatbot, configure the `GEMINI_API_KEY` environment variable or Streamlit secrets, then execute:

```bash
streamlit run chatbot/app.py
```

The chatbot requires a valid Gemini API key. Never commit API keys or credentials to the repository.

## 💡 Business Recommendation

Continue night delivery selectively while testing whether staffing, store coverage and operating hours can be adjusted without significantly affecting service quality.

Prioritize the largest loss-making locations, avoid blanket free-delivery promotions, and measure profitability alongside demand before expanding operations.

The objective is not simply to generate more orders. It is to develop an overnight delivery model that can serve customers sustainably.

## ⚠️ Limitations

- The financial findings depend on the cost assumptions and allocation methodology used in the project.
- The forecast uses a limited historical window and a short validation period.
- Customer segmentation identifies associations, not causal effects.
- Different delivery-time promises make direct comparisons of night and day on-time percentages potentially misleading.
- The chatbot summarizes validated results but does not replace independent verification of financial decisions.

## 👨‍💻 Author

**Omsai Alladwar**

Data Analytics | Python | SQL | Machine Learning | Generative AI

Developed as part of the AccioJob Data Analyst (Gen AI) Build Challenge.

---

<div align="center">

**From raw delivery data to business decisions.**

[📊 Live Dashboard](https://omsai-zippto-dashboard.streamlit.app/) · [🤖 AI Chatbot](https://omsai-zippto-chatbot.streamlit.app/)

</div>
