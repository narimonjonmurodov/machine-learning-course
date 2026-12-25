---
title: "3️⃣0️⃣ Generative Adversarial Networks"
description: "GAN architecture, training tricks, and practice on Fashion‑MNIST."
slug: "30-gans"
sidebar_position: 31
---

# 3️⃣0️⃣ Generative Adversarial Networks

**Theory (Slides 344‑377)**

- **GAN** – two-player minimax game: a **Generator** $G$ learns to produce fake data, and a **Discriminator** $D$ learns to tell real from fake.
- **Value function**: $\min_G \max_D V(D,G) = \mathbb{E}_{x\sim p_{data}}[\log D(x)] + \mathbb{E}_{z\sim p_z}[\log(1 - D(G(z)))]$.
- **Training dynamics**: mode collapse, vanishing gradients, balancing $D$ and $G$.
- **Common architectures**: DCGAN (convolutional), WGAN (wasserstein loss), DCGAN‑RL.
- **Applications**: image synthesis, style transfer, data augmentation.

**What to do next**

1. Load `MLCourse/GAN_on_Fashion_MNIST.ipynb` (or use `tf.keras.datasets.fashion_mnist`).
2. Build a DCGAN generator: `Conv2DTranspose` layers that upsample from a 100‑dim latent vector to $28\times28\times1$.
3. Build a DCGAN discriminator: `Conv2D` layers with stride 2, LeakyReLU, no batch norm in the output.
4. Compile with binary‑crossentropy; train for 50‑100 epochs, plotting `D` loss and `G` loss each epoch.
5. Generate sample images after training.

**Notebooks that reinforce this section**

- `MLCourse/GAN_on_Fashion_MNIST.ipynb` – 23 cells with a complete DCGAN workflow.
- `MLourse/VariationalAutoEncoders.ipynb` – latent‑space comparison.

**Data files used**

- Fashion‑MNIST (built‑in) or the notebook’s custom dataset.

---
## 🛠 Quick Exercise

Build a DCGAN with a 100‑dim latent space, train for 30 epochs on Fashion‑MNIST, and generate 9 sample images. Plot the generator and discriminator loss curves.

---
## 📋 Quick Quiz

**Q1:** In a GAN, the value function $\min_G \max_D V(D,G)$ represents:  
A) The discriminator's accuracy only  
B) The generator's loss only  
C) A two‑player minimax game where G tries to fool D and D tries to distinguish real from fake  
D) The classification accuracy of the discriminator

<details><summary>Click to reveal the answer</summary><strong>Answer: C</strong></details>

**Q2:** Mode collapse in GANs means:  
A) The generator produces diverse images  
B) The generator maps multiple latent codes to the same output  
C) The discriminator becomes too accurate  
D) The training diverges

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- GANs train a generator and discriminator simultaneously in a minimax game.
- Mode collapse occurs when the generator produces limited varieties of samples.
- DCGAN (convolutional) and WGAN (Wasserstein loss) are popular architectures to stabilize training.
- Applications include image synthesis, style transfer, and data augmentation.