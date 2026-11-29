import cadquery as cq

# Step 1: Define dimensions
length = 0.0625  # short edge
width = 0.75    # long edge
height = 0.0034 # thickness of each rectangle

# Step 2: Create the first rectangle ('floor'), extruded along Z
floor = (
    cq.Workplane("XY")
    .rect(length, width, centered=False)
    .extrude(height)
)

# Step 3: Create the second rectangle ('wall'), extruded along Y, but needs to be perpendicular to 'floor'
# We'll build it on the XZ plane, then rotate and position it
wall_raw = (
    cq.Workplane("XZ")
    .rect(length, width, centered=False)
    .extrude(height)
)

# Step 4: Position the 'wall' so that its long edge is flush and perpendicular to the 'floor'
# The 'floor' is on XY from (0, 0, 0) to (length, width, height)
# The 'wall' is created on XZ from (0, 0, 0) to (length, width, height), i.e., base at Z=0, extruded along Y
# We want the 'wall' to stand up from the 'floor's long edge at Y=width, Z=height

# To place the wall:
# 1. Move its bottom face to Z=height (top of floor)
# 2. Move its long edge (at Y=0) to Y=width (edge of floor)
# The wall needs to be translated by (0, width, height)

wall = wall_raw.translate((0, width, height))

# Step 5: Combine the two solids
assembly = floor.union(wall)

# Export to STL
assembly.val().exportStl("Const.stl")