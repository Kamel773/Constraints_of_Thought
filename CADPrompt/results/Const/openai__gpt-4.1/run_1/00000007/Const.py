import cadquery as cq

# Step 1: Define a circle to serve as the profile for extrusion
circle_radius = 0.75

# Step 2: Extrude the circular profile to form a solid cylinder
extrusion_height = 0.20923
solid = (
    cq.Workplane("XY")
    .circle(circle_radius)
    .extrude(extrusion_height)
)

# Export the solid as STL
solid.val().exportStl("Const.stl")