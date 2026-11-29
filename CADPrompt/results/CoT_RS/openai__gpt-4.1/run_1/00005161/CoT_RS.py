import cadquery as cq

# Dimensions
base_diameter = 0.38527
base_height = 0.256849
second_diameter = 0.256849
second_height = 0.493151

# Create the first cylinder
result = (
    cq.Workplane("XY")
    .circle(base_diameter / 2)
    .extrude(base_height)
)

# Add the second cylinder on top, centered on the base
result = (
    result
    .faces("<Z")  # Select bottom face (Z min)
    .workplane()
    .circle(second_diameter / 2)
    .extrude(second_height)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
