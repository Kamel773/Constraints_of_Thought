import cadquery as cq

# Parameters
diameter = 0.95
cylinder_height = 0.475
rect_width = 0.76
rect_length = 0.7
rect_extrude_height = 0.2375

# Step 1 & 2: Create the base cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(diameter / 2)
    .extrude(cylinder_height)
)

# Step 3: Select the top face of the cylinder
cylinder_top = cylinder.faces("+Z")

# Step 4: Draw a centered rectangle on the top face
rect_profile = (
    cylinder_top
    .workplane(centerOption="CenterOfBoundBox")
    .rect(rect_width, rect_length, centered=True)
)

# Step 5: Extrude the rectangle vertically to create the protruding feature
result = rect_profile.extrude(rect_extrude_height)

# Final solid: union of base cylinder and rectangular protrusion
final_solid = cylinder.union(result)

# Export as STL
final_solid.val().exportStl("Const.stl")