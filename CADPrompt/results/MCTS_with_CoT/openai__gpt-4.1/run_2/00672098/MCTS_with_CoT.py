import cadquery as cq

length = 0.337772
width = 0.75
height = 0.021792
margin = 0.01816

# Step 1: Create base rectangle and extrude
base = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Prepare the cutout rectangle dimensions
cutout_length = length - 2 * margin
cutout_width = width - margin  # Margin at top only, not bottom

# Step 3: Position cutout rectangle: centered in X, offset in Y so that margin at top and both sides remain
cutout_center_y = (width/2) - (margin + cutout_width/2)

cutout = (cq.Workplane("XY")
    .center(0, cutout_center_y)
    .rect(cutout_length, cutout_width)
    .extrude(height + 0.001)
)

# Subtract cutout from base
result = base.cut(cutout)

result.val().exportStl("MCTS_with_CoT.stl")