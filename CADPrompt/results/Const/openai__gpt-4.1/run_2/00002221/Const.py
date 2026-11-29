import cadquery as cq

# Dimensions
L = 0.75     # length of long edge
W = 0.0625   # width (short edge)
H = 0.0034   # thickness (height)

# Step 1: Create the first rectangle (floor)
floor = (
    cq.Workplane("XY")
    .rect(L, W)
    .extrude(H)
)

# Step 2: Create the second rectangle (wall)
# Start on XY, then rotate to make it perpendicular to the floor
wall = (
    cq.Workplane("XY")
    .rect(L, W)
    .extrude(H)
    # Step 3: Rotate 90 degrees around the X axis to stand it up
    .rotate((0,0,0), (1,0,0), 90)
    # Step 4 & 5: Move so its long edge is coincident with the floor's long edge, and its bottom face touches the side face of the floor
    # The wall's bottom face is now in the YZ plane at Z=0, so shift it up by W/2 to match the floor's side face
    # The floor's origin is at the center, so its upper long edge is at Y = +W/2
    .translate((0, W/2, H/2))
)

# Combine the two solids
total = floor.union(wall)

# Export to STL
total.val().exportStl("Const.stl")