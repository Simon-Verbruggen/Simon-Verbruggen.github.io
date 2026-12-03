---
layout: default
title: "Computational electromagnetics"
thumbnail: "assets/figures/bunny_efie.png"
excerpt: "Introduction on computational electromagnetics."  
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
These equations can only be solved analytically (as closed form) for very specific geometries, for example the sphere. For general geometries, we will solve the equations numerically. This is the idea behind computational electromagnetism.
</p>

<h2> Step 1: discretize the geometry</h2>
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
Represent the unknown field as a combination of basis functions ($$\mathbf{u}_{i}$$) defined on the mesh

$$
\mathbf{u}_{h} (\mathbf{x}) = \sum_{i=1}^{N} c_{i} \mathbf{u}_{i} (\mathbf{x}).
$$

The coefficients $$c_{i}$$ determine how much each function contributes to the solution.

<figure style="width: 100%; margin: 0; text-align: center;">
    <iframe
        src="{{ '/assets/figures/hat_functions.svg' | relative_url }}"
        width="100%"
        height="450"
        style="border: none;">
    </iframe>
    <figcaption style="font-size: 0.9em; color: #666;">
        <strong>Figure 1:</strong> A surface mesh of a sphere.
    </figcaption>
</figure>

{% include basis-widget.html %}



<h2> Step 3: obtain matrix system</h2>
The numerical method will then give us the system matrix system
\\[
\mathbf{A} \cdot \mathbf{c}=\mathbf{b},
\\]

<h2> Step 4: obtain the field</h2>
Solve the matrix system to obtain the unknown coefficients $\mathbf{c}$, from which the electromagnetic field $$\mathbf{u}_{h}$$ can be reconstructed.

The method can then be validated, below we compare the numerical solution for the electric current density $\mathbf{J}$ on the sphere to the analytical solution (Mie series).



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

After the method is validated, we can simulate on any geometry:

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