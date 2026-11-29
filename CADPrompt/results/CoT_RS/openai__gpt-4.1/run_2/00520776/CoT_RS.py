import cadquery as cq

# Define parameters
outer_diameter = 1.5
height = 0.381001
hole_diameter = 0.060198

# Step 1: Draw the outer circle and extrude to form the cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
)

# Step 2: Draw the inner circle at the center and cut through the cylinder to make the hole
result = (
    result
    .faces("<Z")    # Select the bottom face
    .workplane()     # Create a workplane on that face
    .circle(hole_diameter / 2)
    .cutBlind(height)
)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")
