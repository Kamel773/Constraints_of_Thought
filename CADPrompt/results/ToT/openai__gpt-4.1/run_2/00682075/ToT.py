import cadquery as cq

# Dimensions
lengths = [0.75, 0.75 - 0.25, 0.75 - 0.25*2]  # [0.75, 0.5, 0.25]
width = 0.5
step_height = 0.08333333  # 0.25 / 3 (for visual evenness, optional)
total_height = 0.25  # extrusion height

# Start at (0,0)
pts = []

# Base rectangle (bottom left, bottom right, top right, top left)
# Start at (0,0)
pts.append((0, 0))  # bottom left of base
pts.append((lengths[0], 0))  # bottom right of base
pts.append((lengths[0], width))  # top right of base

# Step 1 (right vertical up, then left to next step)
pts.append((lengths[1], width))  # right edge of 2nd step
pts.append((lengths[1], width - step_height))

# Step 2 (left to third step)
pts.append((lengths[2], width - step_height))  # right edge of 3rd step
pts.append((lengths[2], width - step_height*2))

# Go down to bottom of third step
pts.append((0, width - step_height*2))  # leftmost point

# Close bottom edge
pts.append((0, 0))

# Create workplane and wire
pedestal = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(total_height)
    .translate((0.375, -0.25, -0.020659))
)

# Export as STL
pedestal.val().exportStl("ToT.stl")