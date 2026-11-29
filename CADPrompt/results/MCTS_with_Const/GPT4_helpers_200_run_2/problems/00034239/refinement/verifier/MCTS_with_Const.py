import cadquery as cq

# Dimensions
length = 1.5
width = 1.2
height = 0.15
large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033

# Create base solid, centered on XY
result = cq.Workplane('XY').box(length, width, height)

# Calculate Z min and max to ensure through holes
z_min = -height / 2
z_max = height / 2

# --- Large central hole (through hole) ---
# Place at center (0,0)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(0, 0).hole(large_hole_dia, height)

# --- Small left and right holes (through holes) ---
x_left = -length/2 + edge_offset + small_hole_dia/2
x_right = length/2 - edge_offset - small_hole_dia/2
y_pos = 0

# Drill both small holes in one operation for accuracy
result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([
    (x_left, y_pos),
    (x_right, y_pos)
]).hole(small_hole_dia, height)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
