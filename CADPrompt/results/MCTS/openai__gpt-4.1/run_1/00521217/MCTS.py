import cadquery as cq

# Step 1: Sketch a circle with a diameter of 0.059646 units on the XY plane
base_cylinder = (
    cq.Workplane("XY")
    .circle(0.059646 / 2)
    .extrude(0.750036)
)

# Step 2: On the bottom face, sketch a circle with diameter 0.029823 units and extrude downward
smaller_cylinder = (
    base_cylinder
    .faces("<Z")  # Select the bottom face
    .workplane(centerOption="CenterOfMass")
    .circle(0.029823 / 2)
    .extrude(-3.75018)  # Extrude downward
)

# Export as STL
smaller_cylinder.val().exportStl("MCTS.stl")