import cadquery as cq

# Step 1: Define dimensions in meters
length = 0.61135  # X direction
width = 0.36026   # Y direction
height = 0.33843  # Z direction

# Step 2: Create the box centered at the origin
# In CadQuery, box(centered=True) centers the box at the origin
result = cq.Workplane("XY").box(length, width, height, centered=True)

# Step 3: Export the solid to STL
result.val().exportStl("Const.stl")