import Gmsh: gmsh
using CompScienceMeshes
using DrWatson

step_file = projectdir("code/computational_electromagnetics/simulations/thunderbird/Thunderbird2.step")


function gmsh_thunderbird(h; mesh_file = joinpath(@__DIR__, string(h)*"_Thunderbird2.msh"))
    gmsh.initialize()

    gmsh.option.setNumber("General.Terminal", 1)

    gmsh.model.add("Thunderbird2")

    # Convert STEP geometry to metres.
    # This option must be set BEFORE importing the STEP file.
    gmsh.option.setString("Geometry.OCCTargetUnit", "M")

    # ========================================================
    # Import STEP geometry
    # ========================================================

    imported = gmsh.model.occ.importShapes(
        step_file, true, "step"
    )

    gmsh.model.occ.synchronize()

    # Inspect geometry
    surfaces = gmsh.model.getEntities(2)
    volumes  = gmsh.model.getEntities(3)

    println("\nGeometry imported:")
    println("  Surfaces: ", length(surfaces))
    println("  Volumes:  ", length(volumes))

    # Bounding box
    bbox = gmsh.model.getBoundingBox(-1, -1)

    println("\nBounding box [m]:")
    println("  x: ", bbox[1], " to ", bbox[4])
    println("  y: ", bbox[2], " to ", bbox[5])
    println("  z: ", bbox[3], " to ", bbox[6])

    # ========================================================
    # Mesh settings
    # ========================================================

    gmsh.option.setNumber("Mesh.MeshSizeMin", h / 2)
    gmsh.option.setNumber("Mesh.MeshSizeMax", h)

    gmsh.option.setNumber("Mesh.MeshSizeFromPoints", 0)
    gmsh.option.setNumber("Mesh.MeshSizeFromCurvature", 20)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 1)

    # Frontal-Delaunay surface meshing
    gmsh.option.setNumber("Mesh.Algorithm", 6)

    # First-order triangles
    gmsh.option.setNumber("Mesh.RecombineAll", 0)
    gmsh.option.setNumber("Mesh.ElementOrder", 1)

    # MSH 2.2 for compatibility with older mesh readers
    gmsh.option.setNumber("Mesh.MshFileVersion", 2.2)

    # ========================================================
    # Generate surface mesh
    # ========================================================

    println("\nGenerating surface mesh...")

    gmsh.model.mesh.generate(2)

    # ========================================================
    # Mesh statistics
    # ========================================================

    nodes, _, _ = gmsh.model.mesh.getNodes()

    element_types, element_tags, _ =
        gmsh.model.mesh.getElements(2)

    number_of_elements = sum(length, element_tags)

    println("\nMesh generated:")
    println("  Nodes:    ", length(nodes))
    println("  Elements: ", number_of_elements)
    println("  Element types: ", element_types)

    # ========================================================
    # Save mesh
    # ========================================================

    gmsh.write(mesh_file)

    println("\nMesh saved to: ", mesh_file)

    gmsh.finalize()
    Γ = CompScienceMeshes.read_gmsh_mesh(mesh_file)
    return Γ
end
