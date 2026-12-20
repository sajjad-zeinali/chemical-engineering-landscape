---
id: FLD-PS-07
title: Process Monitoring, Soft Sensing and Fault Diagnosis
domain: DOM-PS
domain_name: Process Systems, Design and Control
taxonomy_version: "1.0"
status: COMPLETE
last_reviewed: 2026-12-12
source_count: 14
claim_count: 19
subfields_covered: 4
coverage_notes: "All four indicative subfields are evidenced by two reviews of data-driven soft sensors, a kernel-method review, a deep-learning survey, an industrial-data-science review, a monitoring textbook, a comprehensive 2024 survey and three explainable-monitoring papers. Numerical results quoted from individual papers are reported as author-reported and not independently reproduced. No named commercial monitoring product with independently verified deployment statistics was retrieved; vendor-platform statements are labelled INDUSTRY_CLAIMED."
---

# FLD-PS-07 — Process Monitoring, Soft Sensing and Fault Diagnosis

## A. Overview and scope

Process Monitoring, Soft Sensing and Fault Diagnosis studies **data-driven plant surveillance**: inferring variables that are hard or slow to measure, detecting deviations from normal operation and attributing them to causes [CLM-PS00080][CLM-PS00085]. Its object is the *measurement → latent representation → decision* chain, not the control action that follows it (that belongs to FLD-PS-03). Four indicative subfields are recognised: soft sensors, fault detection/diagnosis, time-series models and explainable monitoring.

**Role within Chemical Engineering.** This field sits between instrumentation and control: it converts abundant cheap measurements (temperatures, flows, pressures) into estimates of quality variables that otherwise require slow laboratory analysis, and it signals abnormal behaviour before it violates a constraint [CLM-PS00080]. It consumes state-estimation theory from FLD-PS-03, digital-twin infrastructure from FLD-PS-02 and benchmark plants from FLD-PS-03; it informs process safety (FLD-PS-05) and increasingly machine-learning practice (FLD-PS-04).

**Explicitly out of scope:** control-law design and closed-loop stability (FLD-PS-03); process simulation model development (FLD-PS-02); optimisation scheduling (FLD-PS-04); safety-layer adequacy (FLD-PS-05); sensor hardware design (instrumentation).

**Why it matters:** a reliable soft sensor removes analysis delay; a timely diagnosis prevents a deviation becoming an incident. Both depend on handling nonstationary, nonlinear, autocorrelated plant data [CLM-PS00083].

## B. Scientific and engineering foundations

### B.1 Soft-sensor taxonomy and inference

Soft sensors are classified as model-driven (white-box), data-driven (black-box) and hybrid (gray-box) [CLM-PS00079]. A data-driven soft sensor infers a hard-to-measure quality variable $y$ from abundant easy-to-measure process variables $x$, using historical plant data stored in process information systems [CLM-PS00080]:

$$ \hat y = f(x;\theta),\qquad \theta^*=\arg\min_\theta \sum_{i=1}^{N}L\big(y_i,f(x_i;\theta)\big) $$

**Variables:** $x\in\mathbb{R}^{m}$ measured variables, $y$ target quality variable, $\hat y$ its estimate, $\theta$ model parameters, $L$ loss function, $N$ historical samples. **Assumptions:** training and deployment data share a distribution and lab measurements $y_i$ are trustworthy. **Significance:** the mapping is a regression problem whose accuracy is bounded by the information content of $x$ and the representativeness of the training set; new theories, advanced techniques and information infrastructure have raised soft-sensor performance [CLM-PS00081]. When processes acquire new characteristics, traditional modelling methods perform poorly [CLM-PS00082]; kernel methods were reviewed specifically for nonlinear, nonstationary, ill-conditioned, autocorrelated and cross-correlated data [CLM-PS00083]. Maintaining a sensor when plant conditions drift outside the training region is **open** (QST-PS-26).

### B.2 Latent-variable monitoring

Multivariate statistical process monitoring detects faults by tracking deviations from normal operating regions in a reduced latent-variable space [CLM-PS00085]. Principal component analysis decomposes the data matrix:

$$ X = T P^{\mathsf T} + E,\qquad T^2 = t^{\mathsf T}\Lambda^{-1}t,\qquad \text{SPE} = \|e\|^2 $$

**Variables:** $X$ (N×m) centred/scaled data, $T$ score matrix, $P$ loading matrix, $E$ residual matrix, $t$ score vector of a new sample, $\Lambda$ covariance of retained scores, $e$ residual vector, SPE squared prediction error. **Assumptions:** approximately linear correlations, stationary normal operation, and enough training data to estimate control limits. **Significance:** $T^2$ detects variation *within* the modelled subspace, SPE detects variation *outside* it; jointly they flag a fault before any single variable exceeds its limit. PCA, Fisher discriminant analysis, PLS and canonical variate analysis were demonstrated on the Tennessee Eastman simulator [CLM-PS00084]; a 2024 survey covers PCA, PLS, neural networks, data treatment, benchmarks and real industrial implementations [CLM-PS00086]. The latent-space detection mechanism is an **established explanation**, not an open question; diagnosing incipient and multiple simultaneous faults under changing modes is open (QST-PS-28).

### B.3 State estimation for inferential sensing

Kalman filtering and moving-horizon estimation provide model-based state estimation that underpins inferential sensing [CLM-PS00091]:

$$ \hat x_{k|k} = \hat x_{k|k-1} + K_k\big(y_k - C\hat x_{k|k-1}\big),\qquad K_k = P_{k|k-1}C^{\mathsf T}\big(CP_{k|k-1}C^{\mathsf T}+R\big)^{-1} $$

**Variables:** $\hat x$ state estimate, $y_k$ measurement vector, $C$ measurement matrix, $K_k$ Kalman gain, $P$ estimation-error covariance, $R$ measurement-noise covariance. **Assumptions:** linear dynamics, Gaussian noise with known covariances; under these the filter minimises estimation-error covariance. **Significance:** it is the *model-driven/gray-box* counterpart to black-box soft sensors, fusing a dynamic model with noisy measurements; the statistical-learning alternative yields correlations rather than causation, so the engineer must judge whether a detected pattern can predict failure [CLM-PS00019] (in FLD-PS-02).

### B.4 Deep monitoring and anomaly scores

Deep learning for data-driven soft sensors addresses the degradation of traditional models as processes acquire new characteristics [CLM-PS00082]. An auto-encoder learns an identity map through a bottleneck and flags large reconstruction error:

$$ z = g(x),\qquad \hat x = h(z),\qquad s(x)=\|x-\hat x\|,\qquad \text{fault if } s(x) > s_{\text{th}} $$

**Variables:** $x$ input window, $z$ latent representation, $g,h$ encoder/decoder, $\hat x$ reconstruction, $s$ anomaly score, $s_{\text{th}}$ threshold. **Assumptions:** normal data lie on a low-dimensional manifold learned during training; enough normal data exist and faults are rare. **Significance:** nonlinear and high-dimensional time series are handled without hand-crafted features, but validation is hard when labelled fault data are scarce (QST-PS-29). An adversarial auto-encoder combined with SHAP was reported to diagnose single and multiple faults exactly on two chemical process systems — **author-reported, not independently reproduced** [CLM-PS00088].

### B.5 Explainable monitoring

Interpretable machine learning addresses the opacity of black-box models in process industries [CLM-PS00087]. Additive feature attribution assigns a contribution $\phi_i$ to each input:

$$ f(x) \approx \phi_0 + \sum_{i=1}^{m}\phi_i $$

**Variables:** $f(x)$ model prediction, $\phi_0$ baseline prediction, $\phi_i$ SHAP attribution (contribution) of feature $i$ for this input $x$, $m$ number of inputs. **Assumptions:** local additivity and a defined background distribution; attributions explain the model, not causation. **Significance:** allocating credit for a detected deviation among inputs lets operators verify predictions and increases trust [CLM-PS00090]. Complementary alarm-based explanations were proposed for deep-neural-network monitoring results [CLM-PS00089]. Which explanation methods produce attributions operators can verify and trust in multi-mode processes is **open** (QST-PS-30).

## C. Subfields and research topics

| Subfield ID | Name | Status |
|---|---|---|
| SUB-PS-07-01 | Soft sensors | Strongly evidenced (CLM-PS00079, 00080, 00081, 00082, 00083) |
| SUB-PS-07-02 | Fault detection/diagnosis | Strongly evidenced (CLM-PS00084, 00085, 00086, 00088, 00092) |
| SUB-PS-07-03 | Time-series models | Evidenced via deep-learning survey and kernel review (CLM-PS00082, 00083) |
| SUB-PS-07-04 | Explainable monitoring | Strongly evidenced (CLM-PS00087, 00088, 00089, 00090) |

**Research topics (registered TOP IDs):** TOP-PS-20 Data-driven soft sensors and inferential measurement (QST-PS-26/27); TOP-PS-21 Fault detection, isolation and diagnosis (QST-PS-28); TOP-PS-22 Deep learning for process monitoring (QST-PS-29); TOP-PS-23 Explainable monitoring and operator trust (QST-PS-30). These are *objects of study*; PCA, PLS, kernel regression and SHAP (section D) are **methods**, while a digital-twin platform or DCS historian (section E) is a **technology**.

**Established vs emerging:** statistical monitoring and soft sensors are established [CLM-PS00079][CLM-PS00084]; kernel and deep-learning approaches are active recent directions [CLM-PS00083][CLM-PS00082]; explainable monitoring is emerging [CLM-PS00087]. Input selection and kernel/deep methods for nonlinear, nonstationary data are partly addressed (QST-PS-27) [CLM-PS00017][CLM-PS00016] (evidence).

**Open question vs known limitation:** open — sensor drift maintenance (QST-PS-26), multi-fault diagnosis (QST-PS-28), scarce-label validation (QST-PS-29), verifiable attributions (QST-PS-30); known limitation — statistical learning gives correlation, not causation [CLM-PS00019], and ML without process knowledge gives obvious or misleading correlations [CLM-PS00024] (in FLD-PS-02).

## D. Research methods

| Method (vocab ID) | Investigates | Limitation |
|---|---|---|
| Soft-sensor regression (MTH-059; white/black/gray taxonomy [CLM-PS00079]) | Infer quality variables [CLM-PS00080] | Drift outside training region (QST-PS-26) |
| PCA / PLS monitoring (MTH-008 / MTH-009) | Latent-space deviation detection [CLM-PS00084][CLM-PS00085] | Linear/stationary assumptions |
| Kernel methods (MTH-060) | Nonlinear, nonstationary inference [CLM-PS00083] | Ill-conditioned/autocorrelated data |
| Deep learning (CNN/Transformer MTH-011, LSTM MTH-012) | High-dimensional time series [CLM-PS00082][CLM-PS00088] | Labelled-fault scarcity (QST-PS-29) |
| Tree ensembles (XGBoost/RF MTH-015) and surrogate models (MTH-017) | Nonlinear mapping and emulation | Interpretability and extrapolation |
| SHAP explanations (MTH-016) | Feature attribution [CLM-PS00088][CLM-PS00090] | Explains model, not causality; trust unverified |
| State estimation (Kalman/MHE, shared with FLD-PS-03) | Inferential sensing [CLM-PS00091] | Linear/Gaussian assumptions |
| Tennessee Eastman benchmark testing | Method comparison [CLM-PS00092] | Simulation, not plant proof |

## E. Technologies and engineering systems

Enabling systems are process information/historian databases, distributed control systems that supply measurements, and model-based estimation engines; a process digital twin structures product, process and resource models continuously aligned with the plant [CLM-PS00017] (in FLD-PS-02). Vendor documentation states the gPROMS platform provides equation-oriented simulation, parameter estimation, extended-Kalman-filter state estimation and data-driven models [CLM-PS00016] (in FLD-PS-02) — **INDUSTRY_CLAIMED**, not independently benchmarked here. TEC-014 (digital-twin platform) is the relevant registered technology.

```text
plant sensors -> historian/DCS -> pre-treatment -> [PCA/PLS | kernel | deep model]
     -> soft-sensor estimate y-hat                CLM-PS00080, CLM-PS00083
     -> anomaly score / T^2 / SPE -> fault decision   CLM-PS00085, CLM-PS00088
     -> SHAP / alarm explanation -> operator         CLM-PS00089, CLM-PS00090
     <- digital-twin platform (TEC-014)              CLM-PS00017 [cross-field]
```
*Schematic synthesis of SRC-PS0014, SRC-PS0028, SRC-PS0030, SRC-PS0020; not a plant flowsheet.*

## F. Industrial applications

**Established commercial/practice:** data-driven monitoring is documented in a textbook for industrial systems [CLM-PS00084] and a survey that includes real industrial implementations [CLM-PS00086]; soft sensors are reviewed specifically for the process industry [CLM-PS00081]. No named commercial product with verified deployment statistics was retrieved — `no citable data in the consulted sources`.

**Pilot/demonstration:** auto-encoder/SHAP diagnosis on two chemical process systems [CLM-PS00088] and alarm-based explanations [CLM-PS00089] — research demonstrations, not plant deployments.

**Laboratory/benchmark:** the Tennessee Eastman plant-wide problem with 20 documented disturbances is widely used to test fault detection and diagnosis [CLM-PS00092]; the benchmark contains two exothermic reactions, 12 manipulated variables and 41 measurements [CLM-PS00033] (in FLD-PS-03).

**Barriers documented:** drift and changing operating modes [CLM-PS00082], nonlinear/nonstationary data [CLM-PS00083], scarce labelled faults (QST-PS-29), opacity of black-box models [CLM-PS00087], and the correlation-not-causation limit [CLM-PS00019]. No maturity level assigned by intuition.

## G. Current research and open problems

- Soft-sensor maintenance under drift outside the training region (QST-PS-26) [CLM-PS00082].
- Reliable input selection and kernel/deep methods for nonlinear, nonstationary data (QST-PS-27, partly addressed) [CLM-PS00083].
- Incipient and multiple simultaneous faults under changing modes (QST-PS-28) [CLM-PS00084][CLM-PS00088].
- Training/validating deep models with scarce labels (QST-PS-29) [CLM-PS00082][CLM-PS00088].
- Verifiable, trustworthy attributions in multi-mode processes (QST-PS-30) [CLM-PS00087][CLM-PS00089][CLM-PS00090].
- **Known limitations, not open debates:** statistical learning yields correlation rather than causation [CLM-PS00019]; ML without process knowledge gives misleading correlations [CLM-PS00024]; TE benchmark results are simulation evidence [CLM-PS00092].

## H. Recent developments and future directions

**Foundations (any date):** Kalman filtering (1960) established optimal linear state estimation [CLM-PS00091]; the soft-sensor taxonomy (2009) and industrial monitoring textbook (2001) fixed the field's core [CLM-PS00079][CLM-PS00084].

**Last 5–10 years:** kernel-method reviews targeted nonstationary industrial data [CLM-PS00083]; a 2021 soft-sensor review documented performance gains from new theory and infrastructure [CLM-PS00081]; deep-learning surveys addressed model degradation under new process characteristics [CLM-PS00082]; a 2024 survey consolidated PCA/PLS through neural networks with real implementations [CLM-PS00086]; explainability emerged as a distinct subfield [CLM-PS00087].

**Latest advances (current direction):** 2023 papers combined adversarial auto-encoders with SHAP [CLM-PS00088] and proposed alarm-based explanations [CLM-PS00089]; the interpretability review was published in 2023 [CLM-PS00087]. **Speculation (explicitly labelled):** broader plant adoption of explainable deep monitoring and digital-twin-integrated soft sensors is plausible but not evidenced here; these are directions, not demonstrated outcomes.

## I. Learning and literature pathway

**Foundational research:** Kalman (1960), linear filtering and prediction [SRC-PS0023]; Chiang, Russell & Braatz (2001), *Fault Detection and Diagnosis in Industrial Systems* [SRC-PS0028].
**High-quality reviews:** Kadlec, Gabrys & Strandt (2009), data-driven soft sensors [SRC-PS0014]; Jiang et al. (2021), soft sensors for monitoring/control/optimisation [SRC-PS0015]; Sun & Ge (2021), deep learning for soft sensors [SRC-PS0016]; Liu & Xie (2020), kernel methods [SRC-PS0017]; Melo et al. (2024), data-driven monitoring survey [SRC-PS0032]; Carter et al. (2023), interpretable ML review [SRC-PS0029].
**Recent original research:** Jang et al. (2023), explainable AI fault diagnosis [SRC-PS0030]; Bhakte et al. (2023), alarm-based explanations [SRC-PS0031]; Downs & Vogel (1993), Tennessee Eastman benchmark [SRC-PS0038].
**Industrial-data-science context:** Mowbray et al. (2022) review [SRC-PS0018]; Rawlings & Mayne (2009) for state estimation [SRC-PS0003].
**Introductory path:** soft-sensor taxonomy (CLM-PS00079) → latent monitoring (CLM-PS00085) → benchmark testing (CLM-PS00092).
**Advanced path:** kernel/deep inference (CLM-PS00083/82) → attribution and trust (CLM-PS00088/90) → drift and multi-mode questions (QST-PS-26/28). All records are in `the collection's source records`.

## Cross-references and evidence

| Related ID | Relation type | Reason |
|---|---|---|
| FLD-PS-03 | related_to | State estimation and control share filtering theory |
| FLD-PS-02 | related_to | Digital twins and parameter estimation provide infrastructure |
| FLD-PS-04 | related_to | Machine-learning and optimisation practice overlap |
| FLD-PS-05 | related_to | Early fault detection supports process safety |
| MTH-008, MTH-009 | uses_method | PCA and PLS monitoring |
| MTH-011, MTH-012, MTH-016 | uses_method | Deep time-series models and SHAP attribution |
| MTH-059, MTH-060 | uses_method | Soft-sensor regression and kernel methods |
| TEC-014 | employs_technology | Digital-twin platform integration |

**Claim IDs used:** CLM-PS00016, CLM-PS00017, CLM-PS00019, CLM-PS00024, CLM-PS00033, CLM-PS00079, CLM-PS00080, CLM-PS00081, CLM-PS00082, CLM-PS00083, CLM-PS00084, CLM-PS00085, CLM-PS00086, CLM-PS00087, CLM-PS00088, CLM-PS00089, CLM-PS00090, CLM-PS00091, CLM-PS00092.

*Note: claim_count in front matter counts the 14 claims whose `target_id` is FLD-PS-07. CLM-PS00016, 00017, 00019, 00024 and 00033 are cross-field markers from FLD-PS-02/03/04; vendor statements are labelled INDUSTRY_CLAIMED and author-reported diagnosis results are not independently reproduced. Equations are presented with variables, assumptions and significance; the qualitative mechanisms are claimed from the cited sources, while named commercial deployments and deployment statistics are recorded as `no citable data in the consulted sources`.*
