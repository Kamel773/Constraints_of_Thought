import cadquery as cq

# Step 1: Define a rectangle in the XY plane, centered at the origin
length = 0.66788
width = 0.75
base_profile = cq.Workplane('XY').center(0, 0).rect(length, width)

# Step 2: Extrude the rectangle perpendicular to the XY plane to create a 3D solid
extrusion_height = 0.32847
solid = base_profile.extrude(extrusion_height)

# Export the solid to an STL file
solid.val().exportStl("Const.stl")