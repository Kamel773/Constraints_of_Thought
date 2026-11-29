import cadquery as cq

# Step 1: Sketch base circle (diameter 0.681818 units)
base_diameter = 0.681818
base_height = 0.681818
upper_diameter = 1.5
upper_height = 0.252273

# Create the base cylinder
result = (
    cq.Workplane("XY")
    .circle(base_diameter / 2)
    .extrude(base_height)
)

# Step 3: Sketch larger circle (diameter 1.5 units) on top face of base cylinder
# Step 5: Centers are automatically aligned by default in CadQuery
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .circle(upper_diameter / 2)
    .extrude(upper_height)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")