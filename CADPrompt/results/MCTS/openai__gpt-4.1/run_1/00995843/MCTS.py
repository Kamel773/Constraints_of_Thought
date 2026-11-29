import cadquery as cq

# Step 1: Sketch the base circle on the XY plane
diameter_base = 0.567213
height_base = 0.5625
diameter_top = 0.266022
height_top = 0.1875

# Create the base cylinder
result = (
    cq.Workplane("XY")
    .circle(diameter_base / 2)
    .extrude(height_base)
)

# On the top face, sketch and extrude the smaller cylinder
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(diameter_top / 2)
    .extrude(height_top)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")