import cadquery as cq

# Define base dimensions
length = 1.5
width = 1.02857
height = 0.17143

# Hole parameters
hole_diameter = 0.095635
inset_x = 0.263507  # Inset from lengthwise edges
inset_y = 0.219429  # Inset from widthwise edges

# Create base rectangular prism centered at (0,0,0)
base = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Calculate hole positions (relative to center)
hole_positions = [
    (-length / 2 + inset_x, -width / 2 + inset_y),   # front-left
    ( length / 2 - inset_x, -width / 2 + inset_y),   # front-right
    (-length / 2 + inset_x,  width / 2 - inset_y),   # back-left
    ( length / 2 - inset_x,  width / 2 - inset_y),   # back-right
]

# Drill holes through the plate from the top face
result = (
    base.faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("Const.stl")