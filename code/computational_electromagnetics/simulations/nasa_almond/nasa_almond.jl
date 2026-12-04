using BEAST, CompScienceMeshes
using LinearAlgebra
using Makeitso
using PlotlyJS
const CSM = CompScienceMeshes
using DrWatson

save_path_htmls = projectdir("assets/htmls/")

# nasaalmond shape
@target geo (;h) -> begin
      (; Γ = CSM.meshnasaalmond(h))      
end

@target wire_frame (geo, ;h) -> begin
    (;Γ) = geo
    plt = PlotlyJS.plot(wireframe(Γ), Layout(scene = attr(xaxis = attr(visible=false), yaxis = attr(visible=false), zaxis = attr(visible=false))))
    PlotlyJS.savefig(plt, save_path_htmls * "wireframe_nasa_almond.html")
end

@target solution_efie (geo ;κ, h, order) -> begin
    (;Γ) = geo

    # define the basis functions
    X = BEAST.gwpdiv(Γ; order=order)
    @show numfunctions(X)

    # define operator and excitation
    t = Maxwell3D.singlelayer(wavenumber=κ)
    E = Maxwell3D.planewave(direction=ẑ, polarization=x̂, wavenumber=κ)
    e = (n × E) × n

    # Quadrature suitable for curved elements (cf. BEAST's examples/efie_geop2.jl)
    qt = BEAST.DoubleNumSauterQstrat(4,5,6,6,6,6)
    qe = BEAST.SingleNumQStrat(12)

    # assemble the matrix system
    A = assemble(t, X, X; quadstrat=qt)
    b = assemble(e, X; quadstrat=qe)

    # solve the matrix system
    solver = BEAST.lu(A)
    u, ch = solve(solver, b)
    u = BEAST.FEMFunction(u, X)
    return (;u)
end

@target plot_solution (solution_efie, wire_frame;κ, h, order_facecurrents) -> begin
    (;u) = solution_efie

    fcr, geo = facecurrents(u.coeffs, u.space; order=order_facecurrents)
    @show length(geo)
    plt = PlotlyJS.plot(
        patch(geo, norm.(fcr), caxis=(0,2)),
        Layout(template="plotly_white",
            scene=attr(aspectmode="data")))
    PlotlyJS.savefig(plt, save_path_htmls * "nasa_almond.html")
end

κ, η = pi/2, 1.0
h = 0.2
order_elements = 3
order_facecurrents = 5
order = 0

df = make(plot_solution; κ=κ, h=h, order=order, order_facecurrents=order_facecurrents)