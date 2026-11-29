import cadquery as cq

# Step 1: Create the base rectangle and extrude
length = 0.75
width = 0.5
height = 0.375

base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Define semi-circular cutout parameters
diameter = 0.5357
radius = diameter / 2

# Step 3: Position the semi-circle on one long side (let's use the front face, Y = -width/2)
# The center of the semi-circle will be at (0, -width/2, height/2)
# We'll sketch on the YZ plane at X = -length/2 (front face), or X = +length/2 (back face).
# But since the semi-circle must align its flat edge with the rectangle face, we sketch on the side.
# Let's place it on the +Y face (so Y = +width/2)

cutout = (
    base.faces("+Y").workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)  # Centered in X, at Y = +width/2
    .moveTo(0, -radius)  # Flat edge of semi-circle aligns with rectangle's surface
    .radiusArc((radius, 0), radius)
    .radiusArc((0, radius), radius)
    .close()
    .cutBlind(-height)
)

# Export to STL
cutout.val().exportStl("CoT.stl")