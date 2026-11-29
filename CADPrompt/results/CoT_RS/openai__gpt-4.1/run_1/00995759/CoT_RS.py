import cadquery as cq

# Step 1: Create the base rectangle sketch and extrude
length = 0.75     # X direction (longer side)
width = 0.5       # Y direction
height = 0.375    # Z direction

rect = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Define semi-circle parameters
semi_diameter = 0.5357
semi_radius = semi_diameter / 2.0

# Step 3: Sketch semi-circle on one of the longer side faces (let's pick the front face, Y = -width/2)

semi_circle_cut = (
    rect
    .faces("-Y")
    .workplane(centerOption="CenterOfBoundBox")
    .center(0, 0) # Workplane is already at the center of the face
    .moveTo(0, -height/2) # Move to the bottom edge of the face (Z = -height/2)
    .moveTo(0, semi_radius) # Move up by semi_radius to position the center of the semi-circle
    .threePointArc((semi_radius, 0), (0, -semi_radius)) # Semi-circle right half
    .threePointArc((-semi_radius, 0), (0, semi_radius)) # Semi-circle left half
    .close()
    .cutBlind(-semi_radius*2) # Negatively extrude inward with enough depth to fully cut through
)

# Step 4: Export as STL
semi_circle_cut.val().exportStl("CoT_RS.stl")
