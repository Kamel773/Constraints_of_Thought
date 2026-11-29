import cadquery as cq

# Parameters
outer_diam = 1.5
reduction = 0.013033 * 2  # reduction from both sides
inner_diam = outer_diam - reduction  # 1.5 - 0.026066 = 1.473934
height = 0.26068

# Step 1: Sketch two concentric circles (outer and inner) on XY plane
doc = (
    cq.Workplane('XY')
    .circle(outer_diam / 2)
    .circle(inner_diam / 2)
)

# Step 2: Extrude the ring sketch to desired height
ring = doc.extrude(height)

# Step 3: Reorient the ring so its height is along the y-axis
# Rotate about x-axis by 90 degrees
ring = ring.rotate((0, 0, 0), (1, 0, 0), 90)

# Export as STL
ring.val().exportStl("MCTS.stl")