import cadquery as cq

# Dimensions
length = 0.0625     # shorter side
width = 0.75       # longer side
height = 0.0034    # plate thickness

# Create first plate (floor): rectangle on XY plane, extruded up
plate1 = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Create second plate (wall): rectangle on XZ plane, with its long edge aligned and flush to the first plate's long edge
# The second plate must stand perpendicular, so we position it accordingly:
# - Sketch on XZ, so the rectangle is length (X) x width (Z)
# - Place its bottom edge flush with the top of the first plate (i.e., z = height)
# - Align along Y so its long edge (width) matches plate1's edge from y = -width/2 to y = width/2
plate2 = (
    cq.Workplane("XZ")
    .rect(length, width)
    .extrude(height)
    .translate((0, 0, height))  # raise so bottom sits on top of first plate
)

# Combine the two plates
result = plate1.union(plate2)

# Export as STL
result.val().exportStl("MCTS.stl")