import cadquery as cq

# Parameters
large_radius = 0.489821
small_radius = 0.319623
offset = 0.260308
extrude_height = 0.006808

# Centers of the circles
center1 = (-offset / 2, 0)
center2 = ( offset / 2, 0)

# Step 1: Sketch two overlapping large circles and create a solid by closing and extruding
base = (
    cq.Workplane("XY")
    .moveTo(*center1)
    .circle(large_radius)
    .moveTo(*center2)
    .circle(large_radius)
    .consolidateWires()  # Optional in newer CadQuery, can prevent errors
    .combine()           # Ensures a single face if possible
    .extrude(extrude_height)
)

# Step 2: Sketch two smaller circles at the same centers and extrude for cutout
cutout = (
    cq.Workplane("XY")
    .moveTo(*center1)
    .circle(small_radius)
    .moveTo(*center2)
    .circle(small_radius)
    .consolidateWires()
    .combine()
    .extrude(extrude_height)
)

# Step 3: Cut the smaller extruded solid from the larger one
result = base.cut(cutout)

# Export as STL
result.val().exportStl("MCTS.stl")