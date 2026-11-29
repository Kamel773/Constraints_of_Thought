import cadquery as cq

# Step 1: Draw the base circle for the cylinder at the origin
outer_diameter = 1.5
height = 0.381001
hole_diameter = 0.060198

# Create the base workplane at the origin
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
)

# Step 2: Extrude the base circle upwards to create the cylinder
result = result.extrude(height)

# Step 3: Draw the smaller concentric circle at the center on the top face of the cylinder
# Select the top face to position the hole
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(hole_diameter / 2)
)

# Step 4: Cut the inner circle as a through-hole along the cylinder's axis
result = result.extrude(-height)

# Export to STL
result.val().exportStl("Const.stl")