---
layout: default
title: "Computational electromagnetics"
thumbnail: "assets/figures/bunny_efie.png"
excerpt: "An introduction to computational electromagnetics."  
---
<h1>{{ page.title }}</h1>

<p>
Electric ($\mathbf{E}$) and magnetic ($\mathbf{B}$) fields are governed by Maxwell's equations (1861):
</p>

$$
\begin{aligned}
    \nabla \cdot \mathbf{E} &= \frac{\rho}{\varepsilon_{0}}  \\
    \nabla \cdot \mathbf{B} &= 0 \\
    \nabla \times \mathbf{E} &= - \frac{\partial \mathbf{B}}{\partial t} \\
    \nabla \times \mathbf{B} &= \mu_{0} \left( \mathbf{J} + \varepsilon_{0}  \frac{\partial \mathbf{E}}{\partial t} \right)
\end{aligned}
$$

<p>
Here, $\rho$ is the charge density and $\mathbf{J}$ the current density.
</p>

<p>
These equations can only be solved analytically (in closed form) for certain geometries (for example a sphere). For general geometries and situations, we typically solve the equations numerically. This is the idea behind computational electromagnetics.
</p>

<h2> Step 1: Discretize the geometry</h2>
Approximate the geometry with small elements (triangles, rectangles, etc.) forming a mesh.
<figure style="width: 100%; margin: 0; text-align: center;">
    <iframe
        src="{{ '/assets/htmls/wireframe_sphere.html' | relative_url }}"
        width="100%"
        height="450"
        style="border: none;">
    </iframe>
    <figcaption style="font-size: 0.9em; color: #666;">
        <strong>Figure 1:</strong> A surface mesh of a sphere.
    </figcaption>
</figure>



<h2> Step 2: Expand the field in basis functions</h2>
<p> 
Approximate the unknown field as a combination of basis functions ($\mathbf{u}_{i}$) defined on the mesh
</p>

$$
\mathbf{u}_{h} (\mathbf{x}) = \sum_{i=1}^{N} c_{i} \mathbf{u}_{i} (\mathbf{x}).
$$

<p> 
The coefficients $c_{i}$ determine how much each function contributes to the approximation.
</p>

<figure style="width: 100%; margin: 0; text-align: center;">
    <img
        src="{{ '/assets/figures/hat_functions.svg' | relative_url }}"
        style="width: 100%; max-width: 800px; height: auto;">
    <figcaption style="font-size: 0.9em; color: #666;">
        Simple basis functions in 1D.
    </figcaption>
</figure>

{% include basis-widget.html %}



<h2> Step 3: Obtain the matrix system</h2>
<p> 
Applying the numerical method to our approximation for the unknown field gives us the matrix system
</p>
\\[
\mathbf{A} \cdot \mathbf{c}=\mathbf{b},
\\]
<p> 
Here, $\mathbf{A}$ is the system matrix, $\mathbf{c}$ the vector of unknown coefficients and $\mathbf{b}$ the excitation.
</p>

<h2> Step 4: Obtain the field</h2>
<p> 
Solving this system gives the unknown coefficients $\mathbf{c}$, from which the electromagnetic field $\mathbf{u}_{h}$ can be reconstructed.
</p>

<p> 
To validate our method, we compare with an analytical solution, where one is available. Below we compare the numerical solution for the electric current density $\mathbf{J}$ on the sphere to the analytical solution (Mie series).
</p>



<div style="width: 140%; margin-left: -10%; display: flex; gap: 10px;">

  <figure style="flex: 1; min-width: 0; margin: 0; text-align: center;">
      <iframe
          src="{{ '/assets/htmls/efie.html' | relative_url }}"
          style="width: 100%; height: 400px; border: none;">
      </iframe>
      <figcaption style="font-size: 0.9em; color: #666;">
          <strong>(a)</strong> Numerical solution (EFIE).
      </figcaption>
  </figure>

  <figure style="flex: 1; min-width: 0; margin: 0; text-align: center;">
      <iframe
          src="{{ '/assets/htmls/mie.html' | relative_url }}"
          style="width: 100%; height: 400px; border: none;">
      </iframe>
      <figcaption style="font-size: 0.9em; color: #666;">
          <strong>(b)</strong> Analytical solution (Mie series).
      </figcaption>
  </figure>

</div>

<p style="margin-top: 1.5em;"> 
Once the method has been validated, we can simulate on any geometry:
</p>

<div style="width: 140%; margin-left: -10%; display: flex; gap: 10px;">

<figure style="flex: 1; min-width: 0; margin: 0; text-align: center;">
    <iframe
        src="{{ '/assets/htmls/wireframe_bunny.html' | relative_url }}"
        width="100%"
        height="450"
        style="border: none;">
    </iframe>
</figure>

<figure style="flex: 1; min-width: 0; margin: 0; text-align: center;">
    <iframe
        src="{{ '/assets/htmls/bunny_efie.html' | relative_url }}"
        style="width: 100%; height: 400px; border: none;">
    </iframe>
</figure>

</div>

<div style="width: 140%; margin-left: -10%; display: flex; gap: 10px;">

<figure style="flex: 1; min-width: 0; margin: 0; text-align: center;">
    <iframe
        src="{{ '/assets/htmls/wireframe_thunderbird.html' | relative_url }}"
        width="100%"
        height="450"
        style="border: none;">
    </iframe>
</figure>

<figure style="flex: 1; min-width: 0; margin: 0; text-align: center;">
    <iframe
        src="{{ '/assets/htmls/thunderbird.html' | relative_url }}"
        style="width: 100%; height: 400px; border: none;">
    </iframe>
</figure>

</div>