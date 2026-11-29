import cadquery as cq

# Step 1: Define dimensions
length = 1.5
width = 1.2
height = 0.15
large_hole_diameter = 0.675
small_hole_diameter = 0.1968
small_hole_edge_offset = 0.033

# Step 2: Create base plate (rectangular prism), origin at base center
base = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Step 5: Calculate small hole X-offset (from center to hole center)
small_hole_offset = (length / 2) - small_hole_edge_offset

# Step 3 & 4 & 6 & 7: On top face, cut all three holes
result = (
    base.faces(">Z").workplane(centerOption="CenterOfMass")
    .center(0, 0).hole(large_hole_diameter)
    .pushPoints([(-small_hole_offset, 0), (small_hole_offset, 0)])
    .hole(small_hole_diameter)
)

# Export the result as STL
result.val().exportStl("Const.stl")