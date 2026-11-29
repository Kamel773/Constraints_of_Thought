import cadquery as cq

# Step 1: Define a square profile for the base shape with specified length and width
length = 0.02812
width = 0.02812

# Step 2: Extrude the square profile to create a 3D object with the specified height
extrusion_height = 0.75

# Start a new workplane at the origin
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(extrusion_height)
)

# Export the solid to an STL file
result.val().exportStl("Const.stl")