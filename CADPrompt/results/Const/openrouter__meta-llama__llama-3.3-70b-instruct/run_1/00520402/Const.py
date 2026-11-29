import cadquery as cq

# Step 1: Create a hollow cylinder with specified dimensions
height = 0.75
outer_diameter = 0.078575
inner_diameter = 0.058318
result = (cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
    .faces("<Z").circle(inner_diameter / 2).extrude(height, combine=True))

# Export the result as an STL file
result.val().exportStl("Const.stl")