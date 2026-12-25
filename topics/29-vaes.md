---
title: "2️⃣9️⃣ Variational Auto‑Encoders"
description: "VAE architecture, reparameterisation trick, and practice on Gaussian toy data."
slug: "29-vaes"
sidebar_position: 30
---

# 2️⃣9️⃣ Variational Auto‑Encoders

**Theory (Slides 337‑344)**

- **VAE** – latent variable model that approximates the true posterior with a recognitive family (usually Gaussian).
- **Evidence lower bound (ELBO)**:
  \[
  \mathcal{L} = \mathbb{E}_{q(z|x)}[\log p(x|z)] - \mathrm{KL}(q(z|x) \| p(z))
  \]
- **Reparameterisation trick**: sample \(z = \mu + \sigma \odot \epsilon\), \(\epsilon \sim \mathcal{N}(0,I)\), so gradients can flow through \(\mu,\sigma\).
- **Decoder** – reconstructs the input from the latent sample; for continuous data often a Gaussian likelihood with mean \(\mu_{dec}\) and fixed variance.
- **Training**: maximise ELBO via stochastic gradient ascent (or descent on \(-\mathcal{L}\)).

**What to do next**

1. Initialise a 2‑dimensional latent space and a simple encoder network (e.g., `nn.Linear(784, 64)` → `ReLU` → `Linear(64, 2*2)` for \(\mu,\sigma\)).
2. Define a decoder `Linear(2, 64) → ReLU → Linear(64, 784)` that outputs parameters of a Bernoulli or Gaussian for MNIST pixels.
3. Sample \(\epsilon \sim \mathcal{N}(0,I)\), compute \(z = \mu + \sigma\epsilon\), pass through decoder, and compute the ELBO loss.
4. Train on `MLourse/TensorFlow.ipynb`’s synthetic data or the MNIST images (if you have them).
5. Visualise latent space: grid of \(z\) values → decoded images.

**Notebooks that reinforce this section**

- `MLourse/VariationalAutoEncoders.ipynb` – 42 cells walking through a VAE on MNIST.
- `MLourse/TensorFlow.ipynb` – later sections build on VAE latent sampling.

**Data files used**

- MNIST images (if you want to train on real data) or the synthetic dataset from `TensorFlow.ipynb`.

---
## 🛠 Quick Exercise

Build a VAE with encoder `Linear(784, 64)-ReLU-Linear(64, 4)` (output μ,σ) and decoder `Linear(4, 64)-ReLU-Linear(64, 784)`. Train on 500 MNIST batches for 3 epochs and report the ELBO.

---
## 📋 Quick Quiz

**Q1:** The ELBO consists of two terms: the reconstruction term and the **KL divergence** term:  
A) True  
B) False

<details><summary>Click to reveal the answer</summary><strong>Answer: A</strong></details>

**Q2:** The reparameterisation trick samples \(z = \mu + \sigma \odot \epsilon\) where \(\epsilon \sim \mathcal{N}(0,I)\): this allows gradients to flow through \(\mu\) and \(\sigma\) because:  
A) \(\epsilon\) is a constant  
B) \(\epsilon\) is independent of \(\mu, \sigma\)  
C) The KL term is removed  
D) The decoder becomes linear

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- The ELBO has two parts: expected log-likelihood (reconstruction) and KL regularisation.
- The KL term forces the approximate posterior \(q(z|x)\) to stay close to the prior \(p(z) = \mathcal{N}(0,I)\).
- The reparameterisation trick makes the sampling operation differentiable.
- Visualising the 2‑D latent space reveals whether the VAE has learned a smooth interpolation surface.