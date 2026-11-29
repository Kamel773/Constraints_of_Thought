import cadquery as cq

# Step 1: Define square base dimensions
length = 0.02812
width = 0.02812

# Step 2: Extrude the square profile
extrusion_height = 0.75

# Create the square and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(extrusion_height)
)

# Export the solid as STL
result.val().exportStl("Const.stl")