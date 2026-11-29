import cadquery as cq

# Step 1: Create the base square
base = cq.Workplane("XY").box(1.5, 1.5, 0.0255, centered=(True, True, False))

# Step 2: Create the inner rectangle cutout
cutout = cq.Workplane("XY").box(0.12, 0.24, 0.0255, centered=(True, True, False))

# Step 3: Subtract the cutout from the base
result = base.cut(cutout)

# Step 4: Export to STL
result.val().exportStl("CoT_RS.stl")