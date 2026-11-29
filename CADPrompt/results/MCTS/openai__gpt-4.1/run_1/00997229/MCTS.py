import cadquery as cq

# Dimensions (all units assumed to be in consistent system, e.g., inches or mm)
length = 0.848067
rect_width = 0.197368
circle1_diam = 0.157782  # Smaller circle
circle2_diam = 0.196626  # Larger circle
hole_diam = 0.094737
thickness = 0.06  # Reasonable wrench thickness

# Calculate X positions for the two end circles
left_x = -length/2 + circle1_diam/2
right_x = length/2 - circle2_diam/2

# Build main profile: left end circle, rectangle, right end circle
# Use .add() to combine wire profiles, then use .close() + .consolidateWires() if needed
profile = (
    cq.Workplane("XY")
    .moveTo(left_x, 0)
    .circle(circle1_diam/2)
    .moveTo(0, 0)
    .rect(length, rect_width)
    .moveTo(right_x, 0)
    .circle(circle2_diam/2)
)
# Fix: Use .combine() to merge multiple wires, or use .union(keepTop=True), but for 2D, .combine() is preferred
profile = profile.combine()

# Extrude the combined 2D profile
result = profile.extrude(thickness)

# Positions for holes (centered in each end circle)
hole1_center = (left_x, 0)
hole2_center = (right_x, 0)

# Drill holes through each end
result = (
    result.faces("<Z").workplane()
    .pushPoints([hole1_center, hole2_center])
    .hole(hole_diam)
)

# Export as STL
result.val().exportStl("MCTS.stl")