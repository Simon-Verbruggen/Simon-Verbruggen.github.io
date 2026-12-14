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

<figure style="width: 92%; margin: 0 auto; text-align: center;">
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

<h2>Different methods</h2>


<style>
.app-section {
  margin: 2.5rem 0;
}
 
.app-box {
  background: #dce8f5;
  border: 3px solid #2266cc;
  border-radius: 28px;
  padding: 1rem 2rem;
}
.app-box h3 {
  color: #1a7a1a;
  margin: 0 0 0.5rem 0;
}
.app-box p {
  margin: 0;
}
 
.app-figures {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  align-items: center;
  gap: 1.5rem;
  margin-top: 1.5rem;
}
.app-figures figure {
  flex: 1 1 0;
  min-width: 200px;
  max-width: 320px;
  margin: 0;
}
.app-figures img {
  display: block;
  width: 100%;
  height: 220px;
  object-fit: contain;
}
.app-figures figcaption {
  text-align: center;
  margin-top: 0.5rem;
  font-weight: 600;
  color: #2266cc;
}
 
.methods-table-wrap {
  overflow-x: auto;
  margin-top: 1.5rem;
}
.methods-table {
  width: 100%;
  border-collapse: collapse;
  background: #fff;
  border-radius: 12px;
  overflow: hidden;
}
.methods-table th {
  background: #2266cc;
  color: #fff;
  text-align: left;
  padding: 0.6rem 0.9rem;
  vertical-align: top;
}
.methods-table td {
  padding: 0.6rem 0.9rem;
  border-top: 1px solid #b8d0ec;
  vertical-align: top;
}
.methods-table td:first-child {
  font-weight: 700;
  color: #1a7a1a;
}
</style>

Several methods exist in computational electromagnetics. 
They all start from the same problem, such as the 2D domain below, but each discretizes it differently, which gives each its own strengths and weaknesses.

<figure style="width: 35%; margin: 0 auto; text-align: center;">
    <img src="{{ '/assets/figures/overview_methods/plain_domain/standalone.svg' | relative_url }}"
        style="width: 100%; max-width: 800px; height: auto;">
    <figcaption style="font-size: 0.9em; color: #666;">
        A domain in 2D
    </figcaption>
</figure>


<section class="app-section">
<div class="app-box">

<h3>Discretizing the domain:</h3>
<div class="app-figures">
<figure>
<img    src="{{ '/assets/figures/overview_methods/FDTD/standalone.svg' | relative_url }}">
<figcaption>FDTD</figcaption>
</figure>
<figure>
<img    src="{{ '/assets/figures/overview_methods/FEM/standalone.svg' | relative_url }}">
<figcaption>FEM</figcaption>
</figure>
<figure>
<img    src="{{ '/assets/figures/overview_methods/BEM/standalone.svg' | relative_url }}">
<figcaption>BEM</figcaption>
</figure>
</div>

<div class="methods-table-wrap">
<table class="methods-table">
<thead>
<tr><th>Methods</th><th>Finite-Difference Time-Domain (FDTD)</th><th>Finite element method (FEM)</th><th>Boundary Element Method (BEM)</th></tr>
</thead>
<tbody>
<tr><td>Formulation</td><td>Time</td><td>Frequency</td><td>Frequency/time</td></tr>
<tr><td>Strength</td><td>Simple</td><td>Sparse matrices</td><td>Radiating behaviour<br>Efficiency</td></tr>
<tr><td>Weaknesses</td><td>Complex geometries<br>Efficiency</td><td>Efficiency</td><td>Inhomogeneous media</td></tr>
</tbody>
</table>
</div>

</div>
</section>


<h2>Why the boundary element method?</h2>

<style>
.app-box .compare {
    display: grid;
    grid-template-columns: 1fr 1fr;   /* left = BEM, right = FEM */
    column-gap: 2em;
    row-gap: 1.5em;
    align-items: start;               /* start | center | end, within each row */
}
.app-box .compare .head {
    font-weight: bold;
    text-align: center;
    border-bottom: 2px solid #ccc;
    padding-bottom: 0.3em;
}
.app-box .compare figure {
    margin: 0 auto;
    width: 70%;
    text-align: center;
}
.app-box .compare figure img {
    width: 100%;
    height: auto;
}
.app-box .compare figcaption {
    font-size: 0.9em;
    color: #666;
}
/* stack on narrow screens */
@media (max-width: 600px) {
    .app-box .compare { grid-template-columns: 1fr; }
}
</style>

<div class="app-box">
<div class="compare">

<!-- HEADER ROW -->
<div class="head">BEM</div>
<div class="head">FEM/FDTD</div>

<!-- ROW 1: discretization -->
<div>
    <h3>
        Number of unknowns
    </h3>
</div>
<div>
</div>

<div>
    <p>
    Discretization of the boundary of the domain. <br>
    → fewer unknowns → faster solution
    </p>
</div>
<div>
    <p>
    Discretization of the whole volume of the domain.
    </p>
</div>

<div>
    <figure>
        <img src="{{ '/assets/figures/overview_methods/BEM/standalone.svg' | relative_url }}">
        <figcaption>Discretization of boundary of the domain</figcaption>
    </figure>
</div>
<div>
    <figure>
        <img src="{{ '/assets/figures/overview_methods/FEM/standalone.svg' | relative_url }}">
        <figcaption>Discretization of volume of the domain</figcaption>
    </figure>
</div>

<!-- ROW 2: radiation condition -->
<div>
    <h3>
        Scattering problems
    </h3>
</div>
<div>
</div>

<div>
    <p>
        The radiation condition is satisfied exactly.  <br>
        → more accurate solution
    </p>
</div>

<div>
    <p>
        The domain needs an artificial boundary, and the radiation condition is only approximated.
    </p>
</div>

<div>
    <figure>
        <img src="{{ '/assets/figures/radiation_condition/BEM/standalone.svg' | relative_url }}" style="max-height: 180px;">
        <figcaption>Radiation condition is satisfied exactly.</figcaption>
    </figure>
</div>
<div>
    <figure>
        <img src="{{ '/assets/figures/radiation_condition/FEM/standalone.svg' | relative_url }}" style="max-height: 180px;">
        <figcaption>Domain needs to have artificial boundary.</figcaption>
    </figure>
</div>

<!-- ROW 3: complexity -->
<div>
    <h3>
        Computational complexity (with $N$ the number of unknowns)
    </h3>
</div>
<div>
</div>

<div>
    <p>Quasilinear computational complexity</p>
    \[
        O(N \ log \ N),
    \]
    <p>
    → attractive for large problems
    </p>
</div>
<div>
   Typically 
   \[
        O(N^2).
    \]
</div>

</div>
</div>




