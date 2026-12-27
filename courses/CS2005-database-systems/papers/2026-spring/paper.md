# 2026-spring

National University of Computer and Emerging Sciences  
Peshawar Campus  

CLO3: Analyze flow-based models (e.g., Normalizing Flows) by comparing their ability to provide exact likelihoods with other generative approaches, highlighting their distinct modeling capabilities.

**Q3:** You are asked to choose a generative model for three different use cases. For each, recommend the most suitable model (VAE, GAN, or Diffusion) and justify your choice based on the properties of each model.

a) Use Case 1: You need to generate high-quality, photorealistic 512 × 512 portrait images for a social media app. Training time is not a constraint but inference must be fast.  
[2 marks]

b) Use Case 2: You need to generate new drug molecule structures. The latent space must be smooth and interpretable so chemists can navigate it (e.g., interpolate between molecules).  
[2 marks]

c) Use Case 3: You have a small dataset of 500 images and need a generative model that trains stably and reliably without mode collapse.  
[2 marks]

**Q4:** The Transformer uses Multi-Head Attention rather than a single attention mechanism. In the original paper, 8 attention heads are used, each operating in a 64-dimensional subspace.

a) Explain what multiple heads allow the model to do that a single head cannot.  
[3 marks]

b) How the outputs of 8 heads are combined into a final output.  
[3 marks]

c) Compute the total number of parameters in the Q, K, and V projection matrices for 8 heads with $d_{model} = 512$ and $d_k = 64$.  
[2 marks]

**Q5:** Variational Autoencoders (VAEs) use a loss function consisting of two important components:  
$$
\mathcal{L}_{VAE} = \text{Reconstruction Loss} + D_{KL}(q(z \mid x) \parallel p(z))
$$  
Explain the purpose of each component of the VAE loss function. Also discuss how these two components influence the learning process and the quality of generated samples.  
[8 marks]

CLO4: Evaluate advanced Generative Adversarial Networks (GANs)—including DCGAN, cGAN, CycleGAN, and StyleGAN—by examining adversarial training dynamics and assessing model performance in generating high-fidelity data.

**Q6:** You are asked to build a generative model for medical images. The model must satisfy the following:  
- Generate realistic images.  
- Allow latent-space interpolation.  
- Provide some interpretability.  
- Avoid unstable training as much as possible.  
Would you choose a VAE, GAN, or hybrid approach? Justify your answer.  
[5 marks]

**Q7:** The Transformer decoder has three sub-layers: (1) Masked Self-Attention, (2) Cross-Attention, (3) FFNN. The Cross-Attention layer connects the encoder and decoder.

a) In Cross-Attention, where do the Q, K, and V come from? Why is it designed this way?  
[5 marks]

b) Explain intuitively what Cross-Attention achieves at each decoder step.  
[3 marks]

**Q8:** A cybersecurity company wants to detect AI-generated fake profile pictures on social media. They decide to use basic GAN architecture during experimentation. The Generator creates fake face images, while the Discriminator identifies whether the image is real or fake.

a) Explain how the Generator and Discriminator interact during GAN training.  
[3 marks]

b) What happens if the Discriminator becomes too strong?  
[2 marks]

c) Why is random noise used as input to the Generator?  
[2 marks]

Spring 2026  
Department of Computer Science
