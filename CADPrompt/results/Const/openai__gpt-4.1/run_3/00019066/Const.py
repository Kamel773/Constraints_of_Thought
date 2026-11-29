import cadquery as cq

# Step 1: Define base rectangle dimensions
length = 0.345  # units
width = 0.0024  # units
extrude_thickness = 0.001  # Step 3: thin base plate

# Step 4: Rod dimensions
rod_width = 0.00375   # X direction (along width)
rod_depth = 0.0075    # Y direction (along length)
rod_height = 0.75     # Z direction (vertical, 3x length)

# Step 1-3: Create base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(length, width, centered=False)
    .extrude(extrude_thickness)
)

# Step 6-7: Position the rod at one corner (use corner at (0,0,extrude_thickness))
rod = (
    cq.Workplane("XY")
    .workplane(offset=extrude_thickness)
    .transformed(offset=(0,0,0))
    .rect(rod_depth, rod_width, centered=False)
    .extrude(rod_height)
)

# Step 8: Fuse the rod and base
model = base.union(rod)

# Export as STL
model.val().exportStl("Const.stl")