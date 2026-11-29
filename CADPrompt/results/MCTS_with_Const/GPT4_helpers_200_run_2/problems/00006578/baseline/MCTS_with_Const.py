import cadquery as cq

# Dimensions
length = 1.5
width = 1.02857
height = 0.17143
hole_dia = 0.095635
inset_length = 0.263507
inset_width = 0.219429

# Create base prism
result = cq.Workplane('XY').box(length, width, height)

# Calculate hole positions (relative to center)
hole_x = (length / 2) - inset_length
hole_y = (width / 2) - inset_width
z_top = height / 2  # top face at +height/2

hole_positions = [
    ( hole_x,  hole_y),  # Top right
    (-hole_x,  hole_y),  # Top left
    (-hole_x, -hole_y),  # Bottom left
    ( hole_x, -hole_y)   # Bottom right
]

# Drill holes through the top face at the calculated positions
result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints(hole_positions).hole(hole_dia)

# Confirm dimensions (optional check, not outputting)
# bbox = result.val().BoundingBox()
# assert abs(bbox.xlen - length) < 1e-5 and abs(bbox.ylen - width) < 1e-5 and abs(bbox.zlen - height) < 1e-5

result.val().exportStl("MCTS_with_Const.stl")