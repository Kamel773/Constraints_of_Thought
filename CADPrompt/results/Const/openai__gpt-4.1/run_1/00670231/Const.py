import cadquery as cq

# Parameters
length = 0.9    # along X axis
width = 1.5     # along Y axis
height = 0.75   # extrusion (Z axis)
hole_diam = 0.45
hole_offset = 0.075  # offset from center towards left (along -X)

# Step 1: Create rectangle sketch
rect_sketch = cq.Workplane("XY").rect(length, width)

# Step 2: Extrude
base = rect_sketch.extrude(height)

# Step 3: Hole center position (relative to rectangle center at (0,0))
hole_center_x = -hole_offset  # left is negative X, so -0.075
hole_center_y = 0

# Step 4: Create hole (cut through the full height)
final_object = base.faces('>Z').workplane(centerOption="CenterOfMass").center(hole_center_x, hole_center_y).hole(hole_diam, height)

# Step 5: Export
final_object.val().exportStl("Const.stl")