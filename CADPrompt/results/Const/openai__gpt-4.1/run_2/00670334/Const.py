import cadquery as cq

# Parameters
length = 0.75      # X dimension
width = 0.4        # Y dimension
extrude_height = 0.2375  # Z dimension
hole_diameter = 0.11875

# Step 1 & 2: Create the base rectangle and extrude
rect_solid = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(extrude_height)
)

# Step 3 & 4: Locate center of top face and cut a circular hole
# The top face is at +Z after extrusion
result = (
    rect_solid
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)

# Export the result as STL
result.val().exportStl("Const.stl")